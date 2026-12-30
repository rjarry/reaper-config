// SPDX-License-Identifier: GPL-3.0-or-later
// Boxes above the bar numbers of the ruler: one for each constant tempo in the first
// row, and for each time signature in the second. Their value stays visible when their
// start is scrolled out. Drag a box to move its start. Double-click or right-click on
// its value to edit it, elsewhere to insert a change. The loop region covers the
// numbers.
//
// Selecting a loop region turns repeat on. Clicking on the region or turning repeat off
// clears it.

#include <algorithm>
#include <cmath>
#include <cstdio>
#include <set>
#include <string>
#include <vector>

#include "logic.h"

#define ROW scaled(17) // height of the boxes in pixels
#define CLICK 4 // the mouse moves less than this during a click

struct box {
	double time;
	std::string text;
};

typedef std::vector<struct box> boxes;

// Height of the ruler, which REAPER scales, and rows above its bar numbers. Measured with
// rulerlayout=34820.
static const struct layout {
	int height;
	int rows;
} layouts[] = {
	{64, 2}, // constant tempo and signature
	{68, 2}, // with changes
	{76, 3}, // constant, with markers or regions
	{84, 3}, // with changes and markers or regions
	{124, 6}, // constant, with markers and regions
	{116, 5}, // with all of them
};

static HWND ruler;
static HFONT font;
static int lanes; // how many have markers or regions

static struct {
	bool active;
	bool moved;
	bool is_tempo;
	double from, to; // start of the box
	double pressed; // time under the mouse when the button was pressed
	int x;
} drag;

static int press_x = -1; // of a click in the part of REAPER
static bool swallow_up; // of a right click on the boxes

static std::string number(double bpm)
{
	char buf[32];

	snprintf(buf, sizeof(buf), "%.2f", bpm);
	std::string text = buf;
	text.erase(text.find_last_not_of('0') + 1);
	if (text.back() == '.')
		text.pop_back();
	return text;
}

static void add(boxes &list, double time, const std::string &text)
{
	if (time <= 0)
		list[0].text = text;
	else if (list.back().text != text)
		list.push_back({time, text});
}

static void read_boxes(boxes &tempos, boxes &signatures)
{
	int num, den, bar, count = CountTempoTimeSigMarkers(NULL);
	double time, beat, bpm, next;
	bool linear;

	TimeMap_GetTimeSigAtTime(NULL, 0, &num, &den, &bpm);
	tempos = {{0, number(bpm)}};
	signatures = {{0, std::to_string(num) + "/" + std::to_string(den)}};
	for (int i = 0; i < count; i++) {
		GetTempoTimeSigMarker(NULL, i, &time, &bar, &beat, &bpm, &num, &den, &linear);
		std::string text = number(bpm);
		double start = time;
		int top = num, bottom = den;
		if (linear && i < count - 1) {
			GetTempoTimeSigMarker(
				NULL, i + 1, &time, &bar, &beat, &next, &num, &den, &linear);
			if (number(next) != text)
				text += " > " + number(next);
		}
		add(tempos, start, text);
		if (top > 0)
			add(signatures, start, std::to_string(top) + "/" + std::to_string(bottom));
	}
}

static const struct layout &layout()
{
	int changes = CountTempoTimeSigMarkers(NULL) > 0;
	return layouts[changes + 2 * std::min(lanes, 2)];
}

static int numbers_top()
{
	int space = CountTempoTimeSigMarkers(NULL) > 0 ? 10 : 2;

	// each row is rounded by REAPER
	return layout().rows * scaled(16) + scaled(space);
}

static double view_start()
{
	double start, end;

	GetSet_ArrangeView2(NULL, false, 0, 0, &start, &end);
	return start;
}

static double time_at(int x)
{
	return view_start() + x / GetHZoomLevel();
}

static void fill(HDC dc, RECT r, int color, float alpha = 1)
{
	HBRUSH brush = CreateSolidBrushAlpha(color, alpha);
	FillRect(dc, &r, brush);
	DeleteObject(brush);
}

static void draw_row(HDC dc, boxes &list, const int (&colors)[2], int top, int width)
{
	double start = view_start(), zoom = GetHZoomLevel();

	// show where the box will go
	for (auto &box : list) {
		if (drag.active && box.time == drag.from)
			box.time = drag.to;
	}
	std::stable_sort(list.begin(), list.end(),
		[](const box &a, const box &b) { return a.time < b.time; });
	for (size_t i = 0; i < list.size(); i++) {
		double left = floor((list[i].time - start) * zoom + 0.5), right = width;
		if (i + 1 < list.size())
			right = std::min(right, floor((list[i + 1].time - start) * zoom + 0.5));
		left = std::max(0.0, left);
		if (right - left <= 1)
			continue;
		RECT r = {(int)left, top, (int)right - 1, top + ROW - 1};
		fill(dc, r, colors[i % 2]);
		r.left += scaled(5);
		DrawText(dc, list[i].text.c_str(), -1, &r, DT_LEFT | DT_VCENTER | DT_SINGLELINE);
	}
}

static void draw(HDC dc)
{
	static const int tempo_colors[] = {RGB(61, 83, 106), RGB(51, 70, 90)};
	static const int signature_colors[] = {RGB(87, 75, 108), RGB(74, 63, 92)};
	int bottom = numbers_top();
	double first, last;
	boxes tempos, signatures;
	RECT r;

	GetClientRect(ruler, &r);
	fill(dc, {0, bottom - 2 * ROW, r.right, bottom}, RGB(42, 42, 42));
	HGDIOBJ old_font = SelectObject(dc, font);
	SetBkMode(dc, TRANSPARENT);
	SetTextColor(dc, RGB(230, 230, 230));
	read_boxes(tempos, signatures);
	draw_row(dc, tempos, tempo_colors, bottom - 2 * ROW, r.right);
	draw_row(dc, signatures, signature_colors, bottom - ROW, r.right);
	SelectObject(dc, old_font);

	GetSet_LoopTimeRange2(NULL, false, true, &first, &last, false);
	double start = view_start(), zoom = GetHZoomLevel();
	int left = std::max(0.0, (first - start) * zoom + 0.5);
	int right = std::min((double)r.right, (last - start) * zoom + 0.5);
	if (right > left)
		fill(dc, {left, bottom, right, r.bottom}, RGB(192, 153, 48), 0.69);
}

static bool over_boxes(int y)
{
	int bottom = numbers_top();
	return y >= bottom - 2 * ROW && y < bottom;
}

// Tempos change on the grid, signatures at the start of a bar.
static double snap(double time, bool is_tempo)
{
	int bar, beats;

	time = std::max(0.0, time);
	if (is_tempo)
		return SnapToGrid(NULL, time);
	double beat = TimeMap2_timeToBeats(NULL, time, &bar, &beats, NULL, NULL);
	if (beat >= beats / 2.0)
		bar++;
	return TimeMap2_beatsToTime(NULL, 0, &bar);
}

// Return the marker at this time or -1.
static int marker_at(double time, bool *has_signature = NULL)
{
	int bar, num, den, i = FindTempoTimeSigMarker(NULL, time + 1e-6);
	double start, beat, bpm;
	bool linear;

	if (!GetTempoTimeSigMarker(NULL, i, &start, &bar, &beat, &bpm, &num, &den, &linear)
		|| fabs(start - time) >= 1e-6)
		return -1;
	if (has_signature)
		*has_signature = num > 0;
	return i;
}

static void move_marker(double from, double to)
{
	int bar, num, den, i = marker_at(from);
	double start, beat, bpm;
	bool linear;

	if (i < 0)
		return;
	GetTempoTimeSigMarker(NULL, i, &start, &bar, &beat, &bpm, &num, &den, &linear);
	beat = TimeMap2_timeToBeats(NULL, to, &bar, NULL, NULL, NULL);
	Undo_BeginBlock2(NULL);
	SetTempoTimeSigMarker(
		NULL, i, -1, bar, beat, bpm, std::max(0, num), std::max(0, den), linear);
	UpdateTimeline();
	Undo_EndBlock2(NULL, "Move tempo/time signature marker", -1);
}

static struct box box_at(double time, bool is_tempo)
{
	boxes tempos, signatures;

	read_boxes(tempos, signatures);
	struct box found = {};
	for (auto &box : is_tempo ? tempos : signatures) {
		if (box.time <= time)
			found = box;
	}
	return found;
}

// Open the window of REAPER that changes the marker under the mouse, or inserts one.
static void edit(int x, int y)
{
	bool is_tempo = y < numbers_top() - ROW;
	double time = time_at(x), cursor = GetCursorPositionEx(NULL);
	struct box box = box_at(time, is_tempo);
	double left = std::max(0.0, (box.time - view_start()) * GetHZoomLevel());

	// about 7 pixels per digit
	bool on_text = x < left + scaled(5 + 7 * box.text.size());
	SetEditCurPos2(NULL, on_text ? box.time : snap(time, is_tempo), false, false);
	Main_OnCommand(40256, 0); // Tempo envelope: Insert tempo/time signature marker
	SetEditCurPos2(NULL, cursor, false, false);
}

static void press(int x, int y)
{
	bool is_tempo = y < numbers_top() - ROW, has_signature = false;
	double time = time_at(x);
	struct box box = box_at(time, is_tempo);

	if (box.time <= 0 || marker_at(box.time, &has_signature) < 0)
		return;
	drag = {true, false, !has_signature, box.time, box.time, time, x};
	SetCapture(ruler);
}

static void move(int x)
{
	if (!drag.moved && abs(x - drag.x) < CLICK)
		return;
	drag.moved = true;
	double to = snap(drag.from + time_at(x) - drag.pressed, drag.is_tempo);
	if (to != drag.to && (to == drag.from || (to > 0 && marker_at(to) < 0))) {
		drag.to = to;
		InvalidateRect(ruler, NULL, FALSE);
	}
}

static void clear_loop()
{
	double zero = 0;
	GetSet_LoopTimeRange2(NULL, true, true, &zero, &zero, false);
}

void loop_update()
{
	static char project[4096];
	static bool had_region, was_on;
	double first, last;

	GetSet_LoopTimeRange2(NULL, false, true, &first, &last, false);
	bool same = same_project(project);
	bool has_region = last > first, on = GetSetRepeat(-1) == 1;
	bool region_changed = same && has_region != had_region;
	bool turned_off = same && was_on && !on && has_region;

	// REAPER calls this again when repeat changes
	had_region = has_region && (region_changed || !turned_off);
	was_on = region_changed ? has_region : on;
	if (region_changed)
		GetSetRepeat(has_region);
	else if (turned_off)
		clear_loop();
}

static LRESULT ruler_proc(HWND hwnd, UINT msg, WPARAM w, LPARAM l)
{
	int x = GET_X_LPARAM(l), y = GET_Y_LPARAM(l);
	double first, last, time;
	PAINTSTRUCT ps;
	LRESULT ret;

	switch (msg) {
	case WM_PAINT:
		ret = reaper_proc(hwnd, msg, w, l);
		if (HDC dc = BeginPaint(hwnd, &ps)) {
			draw(dc);
			EndPaint(hwnd, &ps);
		}
		return ret;
	case WM_LBUTTONDOWN:
		if (over_boxes(y)) {
			press(x, y);
			return 0;
		}
		press_x = x;
		break;
	case WM_MOUSEMOVE:
		if (drag.active) {
			move(x);
			return 0;
		}
		break;
	case WM_LBUTTONUP:
		if (drag.active) {
			drag.active = false; // ReleaseCapture sends WM_CAPTURECHANGED
			ReleaseCapture();
			if (drag.to != drag.from)
				move_marker(drag.from, drag.to);
			InvalidateRect(hwnd, NULL, FALSE);
			return 0;
		}
		ret = reaper_proc(hwnd, msg, w, l);
		GetSet_LoopTimeRange2(NULL, false, true, &first, &last, false);
		time = time_at(x);
		if (press_x >= 0 && abs(x - press_x) < CLICK && time >= first && time <= last)
			clear_loop();
		press_x = -1;
		loop_update();
		return ret;
	case WM_CAPTURECHANGED:
		if (drag.active) {
			drag.active = false;
			InvalidateRect(hwnd, NULL, FALSE);
		}
		break;
	case WM_LBUTTONDBLCLK:
		if (over_boxes(y)) {
			edit(x, y);
			return 0;
		}
		break;
	case WM_RBUTTONDOWN:
		if (over_boxes(y)) {
			swallow_up = true;
			return 0;
		}
		break;
	case WM_RBUTTONUP:
		if (swallow_up) {
			swallow_up = false;
			if (over_boxes(y))
				edit(x, y);
			return 0;
		}
		break;
	case WM_DESTROY:
		ruler = NULL;
		drag.active = false;
		break;
	}
	return reaper_proc(hwnd, msg, w, l);
}

// Hide the lanes of the markers and of the regions when they are empty.
static void hide_empty_lanes()
{
	std::set<int> used;

	for (int i = 0; i < GetNumRegionsOrMarkers(NULL); i++) {
		ProjectMarker *marker = GetRegionOrMarker(NULL, i, "");
		used.insert(GetRegionOrMarkerInfo_Value(NULL, marker, "I_LANENUMBER"));
	}
	lanes = 0;
	int count = GetSetProjectInfo(NULL, "RULER_LANE_COUNT", 0, false);
	for (int lane = 0; lane < count; lane++) {
		std::string key = "RULER_LANE_HIDDEN:" + std::to_string(lane);
		int hidden = !used.count(lane);
		if (GetSetProjectInfo(NULL, key.c_str(), 0, false) != hidden)
			GetSetProjectInfo(NULL, key.c_str(), hidden, true);
		lanes += !hidden;
	}
}

void ruler_update(bool changed)
{
	if (!ruler) {
		ruler = find_child(GetMainHwnd(), 0, "REAPERTimeDisplay");
		if (!ruler)
			return;
		if (!font)
			font = CreateFont(scaled(11), 0, 0, 0, 500, 0, 0, 0, 0, 0, 0, 0, 0, "Inter");
		hook_window(ruler, ruler_proc);
		changed = true;
	}
	if (!changed)
		return;
	hide_empty_lanes();
	// only when the project changes: the window can be too small for this height
	if (GetSetProjectInfo(NULL, "RULER_HEIGHT", 0, false) != layout().height) {
		GetSetProjectInfo(NULL, "RULER_HEIGHT", layout().height, true);
		TrackList_AdjustWindows(false);
	}
	InvalidateRect(ruler, NULL, FALSE);
}

void ruler_stop()
{
	if (font)
		DeleteObject(font);
	font = NULL;
}
