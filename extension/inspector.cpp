// SPDX-License-Identifier: GPL-3.0-or-later
// Channel strips like the inspector of Logic. When the mixer is docked on the left, it
// only shows the selected track and its output. Clicking on a send shows its destination
// instead of the output.
//
// Also open the dialog of new-track.lua with the (+) button below the tracks, which only
// inserts audio tracks.

#include <cstdio>
#include <cstring>

#include "logic.h"

#define DOCK_LEFT 1
#define NEW_TRACK "_RS9ee8565f2e9e91adf8138bac862092c91c681f91" // see reaper-kb.ini
// Center of the button below the last track and its radius, with uiscale=1.1
#define CENTER 38
#define RADIUS 14

static MediaTrack *source, *output; // tracks which are shown
static MediaTrack *clicked_source, *clicked_output; // send that was clicked
static MediaTrack *pressed_track;
static int pressed_send = -1;
static DWORD press_time;

static bool exists(MediaTrack *track)
{
	return track && ValidatePtr2(NULL, track, "MediaTrack*");
}

// Folder, bus or master. Tracks without main send play through a normal send, the
// loudest one if there are others.
static MediaTrack *output_of(MediaTrack *track)
{
	MediaTrack *best = NULL;
	double loudest = -1;

	if (GetMediaTrackInfo_Value(track, "B_MAINSEND") == 1) {
		MediaTrack *parent = GetParentTrack(track);
		return parent ? parent : GetMasterTrack(NULL);
	}
	for (int i = 0; i < GetTrackNumSends(track, 0); i++) {
		double volume = GetTrackSendInfo_Value(track, 0, i, "D_VOL");
		if (volume > loudest) {
			best = (MediaTrack *)(INT_PTR)GetTrackSendInfo_Value(
				track, 0, i, "P_DESTTRACK");
			loudest = volume;
		}
	}
	return best;
}

static void show(bool all)
{
	bool changed = false;

	PreventUIRefresh(1);
	for (int i = 0; i < CountTracks(NULL); i++) {
		MediaTrack *track = GetTrack(NULL, i);
		double value = all || track == source || track == output;
		if (GetMediaTrackInfo_Value(track, "B_SHOWINMIXER") != value) {
			SetMediaTrackInfo_Value(track, "B_SHOWINMIXER", value);
			changed = true;
		}
	}
	// bit 2 is set when the master is hidden in the mixer
	int flags = GetMasterTrackVisibility();
	bool master = all || !source || output == GetMasterTrack(NULL);
	int wanted = master ? flags & ~2 : flags | 2;
	if (wanted != flags) {
		SetMasterTrackVisibility(wanted);
		changed = true;
	}
	PreventUIRefresh(-1);
	if (changed)
		TrackList_AdjustWindows(false);
}

static LRESULT mixer_proc(HWND hwnd, UINT msg, WPARAM w, LPARAM l)
{
	char part[256] = "";
	POINT p;

	if (msg == WM_LBUTTONDOWN) {
		GetCursorPos(&p);
		pressed_track = GetThingFromPoint(p.x, p.y, part, sizeof(part));
		press_time = GetTickCount();
		pressed_send = -1;
		if (const char *send = strstr(part, "sendlist "))
			sscanf(send, "sendlist %*d send:%d", &pressed_send);
	}
	LRESULT ret = reaper_proc(hwnd, msg, w, l);
	// Wait for the button to be released: changing the mixer earlier would interrupt
	// the move of the level.
	if (msg == WM_LBUTTONUP && pressed_send >= 0 && exists(pressed_track)) {
		clicked_source = pressed_track;
		clicked_output = (MediaTrack *)(INT_PTR)GetTrackSendInfo_Value(
			pressed_track, 0, pressed_send, "P_DESTTRACK");
		pressed_send = -1;
		post_update();
	}
	return ret;
}

static void hook_mixer(HWND parent)
{
	char name[64];

	// one for the tracks and one for the master
	for (HWND h = GetWindow(parent, GW_CHILD); h; h = GetWindow(h, GW_HWNDNEXT)) {
		if (GetClassName(h, name, sizeof(name)) && !strcmp(name, "REAPERMCPDisplay")
			&& !is_hooked(h))
			hook_window(h, mixer_proc);
		hook_mixer(h);
	}
}

void inspector_update(bool changed)
{
	static MediaTrack *last_selected;
	static char project[4096];
	static int was_left = -1;
	int left = DockGetPosition(GetConfigWantsDock("mixer")) == DOCK_LEFT;
	bool refresh = !same_project(project) || left != was_left;

	was_left = left;
	if (GetToggleCommandState(40389) == 0)
		Main_OnCommand(40389, 0); // Mixer: Toggle show master track on right side
	if (!left) {
		if (refresh)
			show(true);
		return;
	}
	refresh |= changed;
	hook_mixer(GetMainHwnd());

	if (exists(clicked_source) && exists(clicked_output)) {
		source = clicked_source;
		output = clicked_output;
		refresh = true;
	}
	clicked_source = clicked_output = NULL;
	MediaTrack *selected = GetSelectedTrack(NULL, 0);
	if (selected != last_selected) {
		last_selected = selected;
		// keep the same strips when clicking on one of them
		if (selected && GetTickCount() - press_time >= 500) {
			source = selected;
			output = output_of(selected);
			refresh = true;
		}
	}
	if (!exists(source)) {
		source = selected ? selected : GetTrack(NULL, 0);
		output = source ? output_of(source) : NULL;
		refresh = true;
	} else if (output && output != GetMasterTrack(NULL) && !exists(output)) {
		output = output_of(source);
		refresh = true;
	}
	if (refresh)
		show(false);
}

// Bottom of the last visible track, from the top of the panel.
static int tracks_bottom()
{
	for (int i = CountTracks(NULL) - 1; i >= -1; i--) {
		MediaTrack *track = i < 0 ? GetMasterTrack(NULL) : GetTrack(NULL, i);
		double height = GetMediaTrackInfo_Value(track, "I_WNDH");
		if (height > 0)
			return GetMediaTrackInfo_Value(track, "I_TCPY") + height;
	}
	return 0;
}

static bool on_button(HWND hwnd, LPARAM l)
{
	RECT r;

	GetClientRect(hwnd, &r);
	int dx = GET_X_LPARAM(l) - r.right / 2;
	int dy = GET_Y_LPARAM(l) - tracks_bottom() - CENTER;
	return dx * dx + dy * dy <= RADIUS * RADIUS;
}

static LRESULT tracks_proc(HWND hwnd, UINT msg, WPARAM w, LPARAM l)
{
	static bool pressed;

	if ((msg == WM_LBUTTONDOWN || msg == WM_LBUTTONDBLCLK) && on_button(hwnd, l)) {
		pressed = true;
		return 0;
	}
	if (msg == WM_LBUTTONUP && pressed) {
		pressed = false;
		if (on_button(hwnd, l))
			PostMessage(GetMainHwnd(), WM_COMMAND, NamedCommandLookup(NEW_TRACK), 0);
		return 0;
	}
	return reaper_proc(hwnd, msg, w, l);
}

void add_button_update()
{
	HWND tracks = find_child(GetMainHwnd(), 0, "REAPERTCPDisplay");
	if (tracks && !is_hooked(tracks))
		hook_window(tracks, tracks_proc);
}
