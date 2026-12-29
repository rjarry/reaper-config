-- Boxes above the bar numbers of the ruler: one for each constant tempo in the first
-- row, and for each time signature in the second. Their value stays visible when
-- their start is scrolled out. Double-click on a box to change it.

local r = reaper
local ID = 1005 -- of the window of the ruler
local ROW = 18 -- height of the boxes in pixels
-- Height of the ruler and top of its bar numbers, measured with rulerlayout=34820
local LAYOUTS = {
	{ height = 76, numbers = 50 }, -- constant tempo and signature
	{ height = 68, numbers = 42 }, -- with changes
	{ height = 124, numbers = 98 }, -- constant, with markers or regions
	{ height = 116, numbers = 90 }, -- with both
}
local BACKGROUND, TEXT = 0xFF2A2A2A, 0xFFE6E6E6
-- two shades, for the boxes that follow each other
local TEMPO, SIGNATURE = { 0xFF33465A, 0xFF3D536A }, { 0xFF4A3F5C, 0xFF574B6C }
local CLICK = "WM_LBUTTONDBLCLK"

local gdi_font = r.JS_GDI_CreateFont(12, 500, 0, false, false, false, "Inter")
local font = r.JS_LICE_CreateFont()
r.JS_LICE_SetFontFromGDI(font, gdi_font, "")
r.JS_LICE_SetFontColor(font, TEXT)

local hwnd, bitmap, size, last_state, last_try, last_click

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

local function layout()
	local changes = r.CountTempoTimeSigMarkers(0) > 0 and 1 or 0
	local markers = r.CountProjectMarkers(0) > 0 and 2 or 0
	return LAYOUTS[1 + changes + markers]
end

-- Return the top of both rows and the bottom of the last one.
local function rows()
	local bottom = layout().numbers
	return bottom - 2 * ROW, bottom - ROW, bottom
end

local function draw(width, height, start, zoom)
	local tempos, signatures = read()
	local first, second = rows()
	r.JS_LICE_FillRect(bitmap, 0, 0, width, 2 * ROW, BACKGROUND, 1, "COPY")
	draw_row(tempos, TEMPO, 0, start, zoom, width)
	draw_row(signatures, SIGNATURE, second - first, start, zoom, width)
	r.JS_Window_InvalidateRect(hwnd, 0, 0, width, height, false)
end

-- Open the window of REAPER that changes the marker at the start of a box.
local function edit(x, y, start, zoom)
	local _, second = rows()
	local tempos, signatures = read()
	local time = 0
	for _, box in ipairs(y < second and tempos or signatures) do
		if (box.time - start) * zoom <= x then
			time = box.time
		end
	end
	local cursor = r.GetCursorPosition()
	r.SetEditCurPos(time, false, false)
	r.Main_OnCommand(40256, 0) -- Tempo envelope: Insert tempo/time signature marker
	r.SetEditCurPos(cursor, false, false)
end

local function click(start, zoom)
	local _, _, time, w_low, w_high, x, y = r.JS_WindowMessage_Peek(hwnd, CLICK)
	if time == last_click then
		return
	end
	last_click = time
	local first, _, bottom = rows()
	if y >= first and y < bottom then
		edit(x, y, start, zoom)
	else
		r.JS_WindowMessage_Post(hwnd, CLICK, w_low, w_high, x, y)
	end
end

local function detach()
	if hwnd and r.JS_Window_IsWindow(hwnd) then
		r.JS_WindowMessage_Release(hwnd, CLICK)
		r.JS_Composite_Unlink(hwnd, bitmap, true)
	end
	if bitmap then
		r.JS_LICE_DestroyBitmap(bitmap)
	end
	hwnd, bitmap, last_state = nil, nil, nil
end

local function attach(window, width)
	hwnd = window
	local h = 2 * ROW
	bitmap = r.JS_LICE_CreateBitmap(true, width, h)
	r.JS_Composite(hwnd, 0, rows(), width, h, bitmap, 0, 0, width, h, true)
	r.JS_WindowMessage_Intercept(hwnd, CLICK, false)
	_, _, last_click = r.JS_WindowMessage_Peek(hwnd, CLICK)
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
	set_height()
	local window = r.JS_Window_FindChildByID(r.GetMainHwnd(), ID)
	if not window then
		detach()
		return
	end
	local _, width, height = r.JS_Window_GetClientSize(window)
	if window ~= hwnd or size ~= width .. "x" .. height then
		detach()
		attach(window, width)
		size = width .. "x" .. height
	end
	local start = r.GetSet_ArrangeView2(0, false, 0, 0)
	local zoom = r.GetHZoomLevel()
	click(start, zoom)
	local project, changes = r.EnumProjects(-1), r.GetProjectStateChangeCount(0)
	local state = table.concat(
		{ tostring(project), changes, start, zoom, r.Master_GetTempo() }, " "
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
