-- Boxes above the bar numbers of the ruler: one for each constant tempo in the first
-- row, and for each time signature in the second. Their value stays visible when
-- their start is scrolled out. Drag a box to move its start. Double-click or right-click
-- on its value to edit it, elsewhere to insert a change. The loop region covers the
-- numbers.

local r = reaper
local ID = 1005 -- of the window of the ruler
local ROW = 18 -- height of the boxes in pixels
-- Height of the ruler and top of its bar numbers, measured with rulerlayout=34820
-- and uiscale=1.1
local LAYOUTS = {
	{ height = 64, numbers = 36 }, -- constant tempo and signature
	{ height = 68, numbers = 45 }, -- with changes
	{ height = 76, numbers = 53 }, -- constant, with markers or regions
	{ height = 84, numbers = 62 }, -- with changes and markers or regions
	{ height = 124, numbers = 104 }, -- constant, with markers and regions
	{ height = 116, numbers = 96 }, -- with all of them
}
local BACKGROUND, TEXT = 0xFF2A2A2A, 0xFFE6E6E6
-- two shades, for the boxes that follow each other
local TEMPO, SIGNATURE = { 0xFF33465A, 0xFF3D536A }, { 0xFF4A3F5C, 0xFF574B6C }
local LOOP = 0xB0C09930
local PRESS, DOUBLE, RIGHT = "WM_LBUTTONDOWN", "WM_LBUTTONDBLCLK", "WM_RBUTTONDOWN"
local MESSAGES = { PRESS, DOUBLE, RIGHT, "WM_RBUTTONUP" }

local gdi_font = r.JS_GDI_CreateFont(12, 500, 0, false, false, false, "Inter")
local font = r.JS_LICE_CreateFont()
r.JS_LICE_SetFontFromGDI(font, gdi_font, "")
r.JS_LICE_SetFontColor(font, TEXT)

local hwnd, bitmap, size, last_state, last_try
local last_message = {} -- time of the last one of each type
-- The mouse is over the boxes, which hide its clicks from REAPER. Used in loop.lua.
OVER_BOXES = nil
local drag -- box that is dragged: start, new start and time under the mouse when pressed

local function number(bpm)
	return (string.format("%.2f", bpm):gsub("%.?0+$", ""))
end

-- Return the boxes of the tempos and of the signatures: start time and text.
local function read()
	local num, den, bpm = r.TimeMap_GetTimeSigAtTime(0, 0)
	local tempos = { { time = 0, text = number(bpm) } }
	local signatures = { { time = 0, text = num .. "/" .. den } }
	local function add(boxes, time, text)
		if time <= 0 then
			boxes[1].text = text
		elseif boxes[#boxes].text ~= text then
			boxes[#boxes + 1] = { time = time, text = text }
		end
	end
	local count = r.CountTempoTimeSigMarkers(0)
	for i = 0, count - 1 do
		local _, time, _, _, tempo, top, bottom, linear = r.GetTempoTimeSigMarker(0, i)
		local text = number(tempo)
		if linear and i < count - 1 then
			local _, _, _, _, next_tempo = r.GetTempoTimeSigMarker(0, i + 1)
			if number(next_tempo) ~= text then
				text = text .. " > " .. number(next_tempo)
			end
		end
		add(tempos, time, text)
		if top > 0 then
			add(signatures, time, top .. "/" .. bottom)
		end
	end
	return tempos, signatures
end

local function draw_row(boxes, colors, top, start, zoom, width)
	for i, box in ipairs(boxes) do
		local left = math.floor((box.time - start) * zoom + 0.5)
		local right = boxes[i + 1] and math.floor((boxes[i + 1].time - start) * zoom + 0.5)
			or width
		left, right = math.max(0, left), math.min(width, right)
		if right - left > 1 then
			local color = colors[i % 2 + 1]
			r.JS_LICE_FillRect(
				bitmap, left, top, right - left - 1, ROW - 1, color, 1, "COPY"
			)
			r.JS_LICE_DrawText(
				bitmap, font, box.text, #box.text, left + 5, top + 2, right - 2, top + ROW
			)
		end
	end
end

local lanes, lanes_state = 0, nil -- how many lanes have markers or regions

-- Hide the lanes of the markers and of the regions when they are empty.
local function hide_empty_lanes()
	local changes = r.GetProjectStateChangeCount(0) .. " " .. r.CountProjectMarkers(0)
	local state = tostring(r.EnumProjects(-1)) .. " " .. changes
	if state == lanes_state then
		return
	end
	lanes_state, lanes = state, 0
	local used = {}
	for i = 0, r.GetNumRegionsOrMarkers(0) - 1 do
		local marker = r.GetRegionOrMarker(0, i, "")
		used[r.GetRegionOrMarkerInfo_Value(0, marker, "I_LANENUMBER")] = true
	end
	for lane = 0, r.GetSetProjectInfo(0, "RULER_LANE_COUNT", 0, false) - 1 do
		local key, hidden = "RULER_LANE_HIDDEN:" .. lane, used[lane] and 0 or 1
		if r.GetSetProjectInfo(0, key, 0, false) ~= hidden then
			r.GetSetProjectInfo(0, key, hidden, true)
		end
		lanes = lanes + 1 - hidden
	end
end

local function layout()
	local changes = r.CountTempoTimeSigMarkers(0) > 0 and 1 or 0
	return LAYOUTS[1 + changes + 2 * math.min(lanes, 2)]
end

-- Return the top of both rows and the bottom of the last one.
local function rows()
	local bottom = layout().numbers
	return bottom - 2 * ROW, bottom - ROW, bottom
end

-- Move the start of the box which is dragged, without changing the project.
local function preview(boxes)
	for _, box in ipairs(boxes) do
		if drag and box.time == drag.from then
			box.time = drag.to
		end
	end
	table.sort(boxes, function(a, b)
		return a.time < b.time
	end)
	return boxes
end

local function draw(width, height, start, zoom)
	local tempos, signatures = read()
	local first, second, bottom = rows()
	r.JS_LICE_FillRect(bitmap, 0, 0, width, 2 * ROW, BACKGROUND, 1, "COPY")
	draw_row(preview(tempos), TEMPO, 0, start, zoom, width)
	draw_row(preview(signatures), SIGNATURE, second - first, start, zoom, width)
	r.JS_LICE_FillRect(bitmap, 0, 2 * ROW, width, height - bottom, 0, 1, "COPY")
	local loop_start, loop_end = r.GetSet_LoopTimeRange(false, true, 0, 0, false)
	local left = math.max(0, math.floor((loop_start - start) * zoom + 0.5))
	local right = math.min(width, math.floor((loop_end - start) * zoom + 0.5))
	if right > left then
		r.JS_LICE_FillRect(
			bitmap, left, 2 * ROW, right - left, height - bottom, LOOP, 1, "COPY"
		)
	end
	r.JS_Window_InvalidateRect(hwnd, 0, 0, width, height, false)
end

-- Return the start and the text of the box at this time.
local function box_start(time, is_tempo)
	local tempos, signatures = read()
	local found
	for _, box in ipairs(is_tempo and tempos or signatures) do
		if box.time <= time then
			found = box
		end
	end
	return found.time, found.text
end

-- Tempos change on the grid, signatures at the start of a bar.
local function snap(time, is_tempo)
	time = math.max(0, time)
	if is_tempo then
		return r.SnapToGrid(0, time)
	end
	local beat, bar, beats = r.TimeMap2_timeToBeats(0, time)
	return r.TimeMap2_beatsToTime(0, 0, beat < beats / 2 and bar or bar + 1)
end

-- Return the marker at this time, and whether it changes the signature.
local function marker_at(time)
	local i = r.FindTempoTimeSigMarker(0, time + 1e-6)
	local found, start, _, _, _, top = r.GetTempoTimeSigMarker(0, i)
	if found and math.abs(start - time) < 1e-6 then
		return i, top > 0
	end
end

local function move_marker(from, to)
	local i = marker_at(from)
	local _, _, _, _, tempo, top, bottom, linear = r.GetTempoTimeSigMarker(0, i)
	local beat, bar = r.TimeMap2_timeToBeats(0, to)
	r.Undo_BeginBlock()
	r.SetTempoTimeSigMarker(
		0, i, -1, bar, beat, tempo, math.max(0, top), math.max(0, bottom), linear
	)
	r.UpdateTimeline()
	r.Undo_EndBlock("Move tempo/time signature marker", -1)
end

-- Open the window of REAPER that changes the marker at this time, or inserts one.
local function edit(time)
	local cursor = r.GetCursorPosition()
	r.SetEditCurPos(time, false, false)
	r.Main_OnCommand(40256, 0) -- Tempo envelope: Insert tempo/time signature marker
	r.SetEditCurPos(cursor, false, false)
end

-- Return the position of a new message of this type in the ruler.
local function received(message)
	local _, _, time, _, _, x, y = r.JS_WindowMessage_Peek(hwnd, message)
	if time ~= last_message[message] then
		last_message[message] = time
		return x, y
	end
end

local function mouse(start, zoom)
	local first, second, bottom = rows()
	local mouse_x, mouse_y = r.JS_Window_ScreenToClient(hwnd, r.GetMousePosition())
	local over = mouse_y >= first and mouse_y < bottom
	if over ~= OVER_BOXES then
		OVER_BOXES = over
		for _, message in ipairs(MESSAGES) do
			r.JS_WindowMessage_PassThrough(hwnd, message, not over)
		end
	end
	if drag then
		local to = drag.from
		if math.abs(mouse_x - drag.x) > 3 then
			drag.x = -math.huge -- it is not a click anymore
			local moved = start + mouse_x / zoom - drag.pressed
			to = snap(drag.from + moved, drag.is_tempo)
		end
		if to == drag.from or to > 0 and not marker_at(to) then
			drag.to = to
		end
		if r.JS_Mouse_GetState(1) == 0 then
			if drag.to ~= drag.from then
				move_marker(drag.from, drag.to)
			end
			drag, last_state = nil, nil
		end
	end
	for _, message in ipairs({ PRESS, DOUBLE, RIGHT }) do
		local x, y = received(message)
		if x and y >= first and y < bottom then
			local time, is_tempo = start + x / zoom, y < second
			local from, text = box_start(time, is_tempo)
			if message ~= PRESS then
				local left = math.max(0, (from - start) * zoom)
				local on_text = x < left + 5 + 7 * #text -- about 7 pixels per digit
				edit(on_text and from or snap(time, is_tempo))
			elseif from > 0 then
				local _, has_signature = marker_at(from)
				drag = {
					from = from,
					to = from,
					pressed = time,
					x = x,
					is_tempo = not has_signature,
				}
			end
		end
	end
end

local function detach()
	if hwnd and r.JS_Window_IsWindow(hwnd) then
		for _, message in ipairs(MESSAGES) do
			r.JS_WindowMessage_Release(hwnd, message)
		end
		r.JS_Composite_Unlink(hwnd, bitmap, true)
	end
	if bitmap then
		r.JS_LICE_DestroyBitmap(bitmap)
	end
	hwnd, bitmap, last_state, OVER_BOXES, drag = nil, nil, nil, nil, nil
end

local function attach(window, width, height)
	hwnd = window
	local h = height - rows()
	bitmap = r.JS_LICE_CreateBitmap(true, width, h)
	r.JS_Composite(hwnd, 0, rows(), width, h, bitmap, 0, 0, width, h, true)
	for _, message in ipairs(MESSAGES) do
		r.JS_WindowMessage_Intercept(hwnd, message, true)
		received(message)
	end
end

local function set_height()
	local wanted = layout().height
	local height = r.GetSetProjectInfo(0, "RULER_HEIGHT", 0, false)
	local tried = tostring(r.EnumProjects(-1)) .. " " .. wanted .. " " .. height
	if tried ~= last_try then
		last_try = tried -- only once, the window can be too small
		if height ~= wanted then
			r.GetSetProjectInfo(0, "RULER_HEIGHT", wanted, true)
			r.TrackList_AdjustWindows(false)
		end
	end
end

local function loop()
	r.defer(loop)
	hide_empty_lanes()
	set_height()
	local window = r.JS_Window_FindChildByID(r.GetMainHwnd(), ID)
	if not window then
		detach()
		return
	end
	local _, width, height = r.JS_Window_GetClientSize(window)
	local new_size = table.concat({ width, height, layout().numbers }, "x")
	if window ~= hwnd or size ~= new_size then
		detach()
		attach(window, width, height)
		size = new_size
	end
	local start = r.GetSet_ArrangeView2(0, false, 0, 0)
	local zoom = r.GetHZoomLevel()
	mouse(start, zoom)
	local project, changes = r.EnumProjects(-1), r.GetProjectStateChangeCount(0)
	local state = table.concat(
		{
			tostring(project), changes, start, zoom, r.Master_GetTempo(),
			drag and drag.to or 0, r.GetSet_LoopTimeRange(false, true, 0, 0, false),
		},
		" "
	)
	if state ~= last_state then
		last_state = state
		draw(width, height, start, zoom)
	end
end

r.atexit(function()
	detach()
	r.JS_LICE_DestroyFont(font)
	r.JS_GDI_DeleteObject(gdi_font)
end)
loop()
