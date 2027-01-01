// SPDX-License-Identifier: GPL-3.0-or-later
// Drag a note up or down with the right button to change the velocity of the selected
// notes. The one under the mouse is played until the button is released. Press Ctrl
// while dragging notes to copy them. Notes added with Alt have the velocity of the last
// selected one. Double-click on the handle that resizes the piano roll to close it. The
// first one that opens is zoomed in.

#include <algorithm>
#include <atomic>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <map>
#include <string>
#include <unistd.h>
#include <vector>

#include "logic.h"

#define VIEW 1001 // id of the window with the notes
#define RULER scaled(64) // its height, at the top of the same window
#define ROW 12 // default height of the notes in pixels
// in seconds: time before the first sound, a click is shorter, and between two sounds
#define DELAY 0.5
#define PERIOD 1.0

struct note {
	bool selected, muted;
	double start, end;
	int channel, pitch, velocity;
};

struct view {
	double tick, zoom;
	int top, height;
};

// Repeats a note until it is stopped. Used by the audio thread.
class Sound : public PCM_source {
public:
	Sound(const struct note &n) : note(n), velocity(n.velocity) { }
	PCM_source *Duplicate() override { return new Sound(note); }
	bool IsAvailable() override { return true; }
	const char *GetType() override { return "LOGIC_NOTE"; }
	bool SetFileName(const char *) override { return false; }
	int GetNumChannels() override { return 1; }
	double GetSampleRate() override { return 0; } // MIDI
	double GetLength() override { return 3600; }
	int PropertiesWindow(HWND) override { return -1; }
	void GetPeakInfo(PCM_source_peaktransfer_t *block) override { block->peaks_out = 0; }
	void SaveState(ProjectStateContext *) override { }
	int LoadState(const char *, ProjectStateContext *) override { return -1; }
	void Peaks_Clear(bool) override { }
	int PeaksBuild_Begin() override { return 0; }
	int PeaksBuild_Run() override { return 0; }
	void PeaksBuild_Finish() override { }

	void GetSamples(PCM_source_transfer_t *block) override
	{
		block->samples_out = 0;
		if (!block->midi_events)
			return;
		if (stopping) {
			if (played && !stopped)
				send(block->midi_events, 0x80, 0);
			stopped = true;
			return;
		}
		if (block->time_s < next)
			return;
		if (played)
			send(block->midi_events, 0x80, 0);
		send(block->midi_events, 0x90, velocity);
		played = true;
		next = block->time_s + PERIOD;
	}

	// REAPER does not release the note when a preview is stopped. Wait for the audio
	// thread to do it, but not for long: the audio device can be closed.
	void release()
	{
		stopping = true;
		for (int i = 0; i < 100 && played && !stopped; i++)
			usleep(1000);
	}

	struct note note;
	std::atomic<int> velocity;
	std::atomic<bool> played = false;

private:
	double next = DELAY;
	std::atomic<bool> stopping = false, stopped = false;

	void send(MIDI_eventlist *list, int status, int value)
	{
		MIDI_event_t event = {};
		event.size = 3;
		event.midi_message[0] = status | note.channel;
		event.midi_message[1] = note.pitch;
		event.midi_message[2] = value;
		list->AddItem(&event);
	}
};

static HWND notes_view;
static HCURSOR velocity_cursor, copy_cursor;

static struct {
	bool active, moved;
	MediaItem_Take *take;
	int note;
	int y, change;
	std::map<int, int> velocities;
	LPARAM press;
	Sound *sound;
	preview_register_t preview;
} drag;

// notes that are moved with the left button
static struct {
	bool active;
	MediaItem_Take *take;
	std::vector<struct note> notes;
} moved;

static MediaItem_Take *added_take; // where a note is being added
static int last_velocity = -1; // of the last selected note

static MediaItem_Take *current_take()
{
	HWND editor = MIDIEditor_GetActive();
	MediaItem_Take *take = editor ? MIDIEditor_GetTake(editor) : NULL;
	return take && ValidatePtr2(NULL, take, "MediaItem_Take*") ? take : NULL;
}

static bool get_note(MediaItem_Take *take, int i, struct note *n)
{
	return MIDI_GetNote(take, i, &n->selected, &n->muted, &n->start, &n->end, &n->channel,
		&n->pitch, &n->velocity);
}

// Read the scroll position and zoom, which are only stored in the item.
static bool read_view(MediaItem_Take *take, struct view *view)
{
	char guid[64] = "";
	double row;
	int height, base = -1;

	char *state = GetSetObjectState(GetMediaItemTake_Item(take), "");
	if (!state)
		return false;
	GetSetMediaItemTakeInfo_String(take, "GUID", guid, false);
	const char *start = strstr(state, (std::string("GUID ") + guid).c_str());
	if (!start)
		start = state;
	const char *position = strstr(start, "\nCFGEDITVIEW ");
	const char *config = strstr(start, "\nCFGEDIT ");
	bool ok = position
		&& sscanf(position, "\nCFGEDITVIEW %lf %lf %lf %d", &view->tick, &view->zoom, &row,
			   &height)
			== 4;
	if (config) {
		// the 19th field is the time base, only the ones in beats are supported
		config += strlen("\nCFGEDIT ");
		for (int i = 0; i < 18 && config; i++) {
			config = strchr(config, ' ');
			if (config)
				config++;
		}
		if (config)
			base = atoi(config);
	}
	FreeHeapPtr(state);
	view->top = 127 - row;
	view->height = ok ? height : 0;
	return ok && view->zoom > 0 && height > 0 && (base == 0 || base == 2);
}

static int note_at(MediaItem_Take *take, int x, int y)
{
	struct view view;
	struct note n;
	int found = -1;

	y -= RULER;
	if (y < 0 || !read_view(take, &view))
		return -1;
	double tick = view.tick + x / view.zoom;
	MediaItem *item = GetMediaItemTake_Item(take);
	if (GetMediaItemInfo_Value(item, "B_LOOPSRC")) {
		// the same notes are shown for each repetition of the source
		double stop = GetMediaItemInfo_Value(item, "D_POSITION")
			+ GetMediaItemInfo_Value(item, "D_LENGTH");
		bool in_quarters;
		double quarters = GetMediaSourceLength(GetMediaItemTake_Source(take), &in_quarters);
		double length = MIDI_GetPPQPosFromProjQN(take, quarters)
			- MIDI_GetPPQPosFromProjQN(take, 0);
		if (length > 0) {
			double last = ceil(MIDI_GetPPQPosFromProjTime(take, stop) / length - 1e-6) - 1;
			tick -= length * std::max(0.0, std::min(last, floor(tick / length)));
		}
	}
	int pitch = view.top - y / view.height;
	for (int i = 0; get_note(take, i, &n); i++) {
		if (n.pitch == pitch && tick >= n.start && tick < n.end)
			found = i;
	}
	return found;
}

static void start_velocity(MediaItem_Take *take, int i, LPARAM press)
{
	struct note n;
	bool yes = true;
	POINT p;

	get_note(take, i, &n);
	if (!n.selected) {
		MIDI_SelectAll(take, false);
		MIDI_SetNote(take, i, &yes, NULL, NULL, NULL, NULL, NULL, NULL, &yes);
	}
	GetCursorPos(&p);
	drag.active = true;
	drag.moved = false;
	drag.take = take;
	drag.note = i;
	drag.y = p.y;
	drag.change = 0;
	drag.press = press;
	drag.velocities.clear();
	drag.sound = new Sound(n);
	for (int j = 0; get_note(take, j, &n); j++) {
		if (n.selected)
			drag.velocities[j] = n.velocity;
	}
	memset(&drag.preview, 0, sizeof(drag.preview));
	pthread_mutex_init(&drag.preview.mutex, NULL);
	drag.preview.src = drag.sound;
	drag.preview.m_out_chan = -1; // use preview_track
	drag.preview.preview_track = GetMediaItemTake_Track(take);
	drag.preview.volume = 1;
	PlayTrackPreview2Ex(NULL, &drag.preview, 0, 0);
	SetCapture(notes_view);
	SetCursor(velocity_cursor);
}

static void change_velocity()
{
	bool no_sort = true;
	char text[8];
	POINT p;

	GetCursorPos(&p);
	int change = drag.y - p.y;
	if (change != drag.change && ValidatePtr2(NULL, drag.take, "MediaItem_Take*")) {
		drag.change = change;
		drag.moved = true;
		for (auto &[i, velocity] : drag.velocities) {
			int value = std::clamp(velocity + change, 1, 127);
			MIDI_SetNote(
				drag.take, i, NULL, NULL, NULL, NULL, NULL, NULL, &value, &no_sort);
			if (i == drag.note)
				drag.sound->velocity = value;
		}
	}
	if (drag.moved) {
		snprintf(text, sizeof(text), "%d", drag.sound->velocity.load());
		TrackCtl_SetToolTip(text, p.x + 16, p.y - 24, true);
	}
}

// Return whether it was only a click.
static bool end_velocity()
{
	drag.active = false; // ReleaseCapture sends WM_CAPTURECHANGED
	if (GetCapture() == notes_view)
		ReleaseCapture();
	drag.sound->release();
	StopTrackPreview2(NULL, &drag.preview);
	pthread_mutex_destroy(&drag.preview.mutex);
	bool played = drag.sound->played;
	last_velocity = drag.sound->velocity;
	delete drag.sound;
	drag.sound = NULL;
	if (drag.moved) {
		TrackCtl_SetToolTip("", 0, 0, true);
		if (ValidatePtr2(NULL, drag.take, "MediaItem_Take*"))
			Undo_OnStateChange_Item(
				NULL, "Change note velocity", GetMediaItemTake_Item(drag.take));
	}
	return !drag.moved && !played;
}

static std::vector<struct note> selected_notes(MediaItem_Take *take)
{
	std::vector<struct note> notes;
	struct note n;

	for (int i = 0; get_note(take, i, &n); i++) {
		if (n.selected)
			notes.push_back(n);
	}
	return notes;
}

// Notes can be selected without a click. Keep the last one that was clicked if it is
// still selected.
static void update_last_velocity(MediaItem_Take *take)
{
	std::vector<struct note> notes = selected_notes(take);

	for (auto &n : notes) {
		if (n.velocity == last_velocity)
			return;
	}
	if (!notes.empty())
		last_velocity = notes.back().velocity;
}

static int count_notes(MediaItem_Take *take)
{
	int notes = 0;

	MIDI_CountEvts(take, &notes, NULL, NULL);
	return notes;
}

// REAPER gives new notes the velocity of the last one that was clicked with the left
// button, even if it was changed since. There is no function to set it: change the note
// once the button is released, doing it before prevents from extending it.
static LRESULT start_note(MediaItem_Take *take, HWND hwnd, UINT msg, WPARAM w, LPARAM l)
{
	int count = count_notes(take);

	Undo_BeginBlock2(NULL); // undo the note and its velocity together
	LRESULT ret = reaper_proc(hwnd, msg, w, l);
	if (count_notes(take) > count)
		added_take = take;
	else
		Undo_EndBlock2(NULL, "Edit notes", UNDO_STATE_ITEMS);
	return ret;
}

static void end_note(MediaItem_Take *take)
{
	struct note n;

	if (ValidatePtr2(NULL, take, "MediaItem_Take*")) {
		for (int i = 0; get_note(take, i, &n); i++) {
			// the other notes are deselected
			if (n.selected)
				MIDI_SetNote(take, i, NULL, NULL, NULL, NULL, NULL, NULL,
					&last_velocity, NULL);
		}
	}
	Undo_EndBlock2(NULL, "Insert note", UNDO_STATE_ITEMS);
}

static bool ctrl_pressed()
{
	return GetAsyncKeyState(VK_CONTROL) & 0x8000;
}

// REAPER only copies notes if Ctrl is pressed before the button. Put back the original
// ones after a move. They are left alone if they were resized. Return whether they are
// copied.
static bool copy_moved_notes()
{
	std::vector<struct note> notes = selected_notes(moved.take);
	bool no = false, no_sort = true;

	if (notes.empty() || notes.size() != moved.notes.size())
		return false;
	double ticks = notes[0].start - moved.notes[0].start;
	int pitches = notes[0].pitch - moved.notes[0].pitch;
	if (fabs(ticks) < 0.5 && !pitches)
		return false;
	for (size_t i = 0; i < notes.size(); i++) {
		const struct note &a = moved.notes[i], &b = notes[i];
		if (fabs(b.start - a.start - ticks) > 1 || fabs(b.end - a.end - ticks) > 1
			|| b.pitch - a.pitch != pitches)
			return false;
	}
	for (auto &n : moved.notes)
		MIDI_InsertNote(moved.take, no, n.muted, n.start, n.end, n.channel, n.pitch,
			n.velocity, &no_sort);
	MIDI_Sort(moved.take);
	return true;
}

static LRESULT notes_proc(HWND hwnd, UINT msg, WPARAM w, LPARAM l)
{
	int x = GET_X_LPARAM(l), y = GET_Y_LPARAM(l), note;
	MediaItem_Take *take;
	struct note n;
	bool ctrl;
	LRESULT ret;

	switch (msg) {
	case WM_RBUTTONDOWN:
		take = current_take();
		note = take ? note_at(take, x, y) : -1;
		if (note >= 0 && !drag.active && !GetCapture()) {
			start_velocity(take, note, l);
			return 0;
		}
		break;
	case WM_RBUTTONUP:
		if (drag.active) {
			if (end_velocity()) {
				// let REAPER show its menu
				reaper_proc(hwnd, WM_RBUTTONDOWN, w, drag.press);
				return reaper_proc(hwnd, WM_RBUTTONUP, w, l);
			}
			return 0;
		}
		break;
	case WM_LBUTTONDOWN:
		take = current_take();
		note = take ? note_at(take, x, y) : -1;
		ctrl = ctrl_pressed();
		if (take)
			update_last_velocity(take);
		if (note >= 0 && get_note(take, note, &n))
			last_velocity = n.velocity;
		if (take && note < 0 && y >= RULER && last_velocity > 0 && !added_take
			&& (GetAsyncKeyState(VK_MENU) & 0x8000)
			&& MIDIEditor_GetSetting_int(MIDIEditor_GetActive(), "default_note_vel")
				!= last_velocity)
			ret = start_note(take, hwnd, msg, w, l);
		else
			ret = reaper_proc(hwnd, msg, w, l);
		moved.active = note >= 0 && !ctrl;
		if (moved.active) {
			moved.take = take;
			moved.notes = selected_notes(take);
		}
		return ret;
	case WM_LBUTTONUP:
		if (moved.active && ctrl_pressed() && current_take() == moved.take) {
			moved.active = false;
			Undo_BeginBlock2(NULL); // undo the move and the copy together
			ret = reaper_proc(hwnd, msg, w, l);
			bool copied = copy_moved_notes();
			Undo_EndBlock2(NULL, copied ? "Copy notes" : "Edit notes", UNDO_STATE_ITEMS);
			return ret;
		}
		moved.active = false;
		if (added_take) {
			take = added_take;
			added_take = NULL; // REAPER releases the capture
			ret = reaper_proc(hwnd, msg, w, l);
			end_note(take);
			return ret;
		}
		break;
	case WM_MOUSEMOVE:
		if (drag.active) {
			change_velocity();
			return 0;
		}
		ret = reaper_proc(hwnd, msg, w, l);
		if (moved.active && copy_cursor && ctrl_pressed())
			SetCursor(copy_cursor);
		return ret;
	case WM_CAPTURECHANGED:
		if (drag.active)
			end_velocity();
		if (added_take) {
			end_note(added_take);
			added_take = NULL;
		}
		break;
	case WM_DESTROY:
		if (drag.active)
			end_velocity();
		if (added_take) {
			end_note(added_take);
			added_take = NULL;
		}
		moved.active = false;
		notes_view = NULL;
		break;
	}
	return reaper_proc(hwnd, msg, w, l);
}

// By default, a double-click on the handle at the top of the panel extends it below the
// mixer.
static LRESULT dock_proc(HWND hwnd, UINT msg, WPARAM w, LPARAM l)
{
	HWND editor = MIDIEditor_GetActive();
	RECT panel, window;

	if (msg == WM_LBUTTONDBLCLK && editor && GetParent(editor) == hwnd
		&& IsWindowVisible(editor)) {
		GetWindowRect(hwnd, &panel);
		GetWindowRect(editor, &window);
		if (GET_Y_LPARAM(l) < window.top - panel.top) {
			PostMessage(editor, WM_COMMAND, 2, 0); // File: Close window
			return 0;
		}
	}
	return reaper_proc(hwnd, msg, w, l);
}

void piano_roll_update()
{
	static bool zoomed;
	bool floating;
	HWND editor = MIDIEditor_GetActive();
	struct view view;

	if (!editor)
		return;
	if (!velocity_cursor) {
		std::string file = std::string(GetResourcePath()) + "/Cursors/midi_vel.cur";
		velocity_cursor = SWELL_LoadCursorFromFile(file.c_str());
		if (!velocity_cursor)
			velocity_cursor = SWELL_LoadCursor(IDC_SIZENS);
		// the one that REAPER uses when it copies notes
		file = std::string(GetExePath()) + "/Resources/dragdrop.cur";
		copy_cursor = SWELL_LoadCursorFromFile(file.c_str());
	}
	HWND window = find_child(editor, VIEW, NULL);
	if (window && !is_hooked(window)) {
		notes_view = window;
		hook_window(window, notes_proc);
	}
	HWND dock = GetParent(editor);
	if (DockIsChildOfDock(editor, &floating) >= 0 && dock && !is_hooked(dock))
		hook_window(dock, dock_proc);
	// Make room for the velocity numbers. There is no setting for the default zoom.
	MediaItem_Take *take = zoomed ? NULL : current_take();
	if (take && read_view(take, &view)) {
		zoomed = true;
		if (view.height == ROW)
			MIDIEditor_OnCommand(editor, 40111); // View: Zoom in vertically
	}
}

void piano_roll_stop()
{
	if (drag.active)
		end_velocity();
	if (added_take) {
		end_note(added_take);
		added_take = NULL;
	}
}
