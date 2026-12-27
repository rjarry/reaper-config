-- Piano roll like Logic: a line in each note shows its velocity, the longer the
-- louder. Drag a note up or down with the right button to change the velocity of
-- the selected notes.

local r = reaper
local VIEW = 1001 -- id of the window with the notes
local RULER = 64 -- its height in pixels, at the top of the same window
local DOWN, UP = "WM_RBUTTONDOWN", "WM_RBUTTONUP"
-- opaque: the lines are light, as in Logic, except on selected notes which are pale
local LINE, SELECTED_LINE = 0xFFF0F6B8, 0xFF303030

local hwnd, bitmap, last_state
local peeked = { [DOWN] = 0, [UP] = 0 }
local drag -- velocity change in progress
local forward_up = false

-- Return the scroll position and zoom, which are only stored in the item.
local function read_view(take)
	local item = r.GetMediaItemTake_Item(take)
	local _, chunk = r.GetItemStateChunk(item, "", false)
	local _, guid = r.GetSetMediaItemTakeInfo_String(take, "GUID", "", false)
	local start = chunk:find("GUID " .. guid, 1, true) or 1
	local tick, zoom, row, height =
		chunk:match("\nCFGEDITVIEW (%S+) (%S+) (%S+) (%S+)", start)
	-- the 19th field is the time base, only the ones in beats are supported
	local base = chunk:match("\nCFGEDIT " .. ("%S+ "):rep(18) .. "(%S+)", start)
	if tick and (base == "0" or base == "2") then
		return {
			tick = tonumber(tick),
			zoom = tonumber(zoom),
			top = 127 - tonumber(row),
			height = tonumber(height),
		}
	end
end

local function each_note(take, callback)
	local _, count = r.MIDI_CountEvts(take)
	for i = 0, count - 1 do
		local _, selected, _, first, last, _, pitch, velocity = r.MIDI_GetNote(take, i)
		callback(i, first, last, pitch, velocity, selected)
	end
end

local function note_at(take, view, x, y)
	local tick = view.tick + x / view.zoom
	local pitch = view.top - (y - RULER) // view.height
	local found
	each_note(take, function(i, first, last, note)
		if y >= RULER and note == pitch and tick >= first and tick < last then
			found = i
		end
	end)
	return found
end

local function post(message, m)
	r.JS_WindowMessage_Post(hwnd, message, m.w_low, m.w_high, m.x, m.y)
end

-- Return the last message of this type if it is a new one.
local function peek(message)
	local _, _, time, w_low, w_high, x, y = r.JS_WindowMessage_Peek(hwnd, message)
	if time ~= peeked[message] then
		peeked[message] = time
		return { w_low = w_low, w_high = w_high, x = x, y = y }
	end
end

local function start_drag(take, note, message)
	local _, selected = r.MIDI_GetNote(take, note)
	if not selected then
		r.MIDI_SelectAll(take, false)
		r.MIDI_SetNote(take, note, true, nil, nil, nil, nil, nil, nil, true)
	end
	local _, y = r.GetMousePosition()
	drag = { take = take, y = y, change = 0, message = message, notes = {} }
	each_note(take, function(i, _, _, _, velocity, is_selected)
		if is_selected then
			drag.notes[i] = velocity
		end
	end)
end

local function continue_drag()
	local _, y = r.GetMousePosition()
	local change = drag.y - y
	if change ~= drag.change then
		drag.change = change
		drag.moved = true
		for i, velocity in pairs(drag.notes) do
			local new = math.max(1, math.min(127, velocity + change))
			r.MIDI_SetNote(drag.take, i, nil, nil, nil, nil, nil, nil, new, true)
		end
	end
end

local function end_drag(up)
	if drag.moved then
		local item = r.GetMediaItemTake_Item(drag.take)
		r.Undo_OnStateChange_Item(0, "Change note velocity", item)
	else
		-- only a click: let REAPER show its menu
		post(DOWN, drag.message)
		post(UP, up)
	end
	drag = nil
end

local function right_button(take, view)
	local down, up = peek(DOWN), peek(UP)
	if down then
		local note = view and note_at(take, view, down.x, down.y)
		if note then
			start_drag(take, note, down)
		else
			post(DOWN, down)
			forward_up = true
		end
	end
	if drag then
		continue_drag()
	end
	if up then
		if drag then
			end_drag(up)
		elseif forward_up then
			post(UP, up)
			forward_up = false
		end
	end
end

local function draw(take, view, width, height)
	r.JS_LICE_Clear(bitmap, 0)
	each_note(take, function(_, first, last, pitch, velocity, selected)
		local x = (first - view.tick) * view.zoom
		local w = (last - first) * view.zoom
		local y = RULER + (view.top - pitch) * view.height + view.height // 2
		if x + w > 0 and x < width and y > RULER and y < height and w >= 8 then
			local from = math.max(0, x + 3)
			local to = math.min(width, x + 3 + (w - 6) * velocity / 127)
			if to > from then
				local thick = view.height >= 12 and 2 or 1
				local left, top = math.floor(from), math.floor(y)
				local color = selected and SELECTED_LINE or LINE
				r.JS_LICE_FillRect(
					bitmap, left, top, math.ceil(to - from), thick, color, 1, "COPY"
				)
			end
		end
	end)
	r.JS_Window_InvalidateRect(hwnd, 0, 0, width, height, false)
end

local function detach()
	if hwnd and r.JS_Window_IsWindow(hwnd) then
		r.JS_WindowMessage_Release(hwnd, DOWN .. "," .. UP)
		r.JS_Composite_Unlink(hwnd, bitmap, true)
	end
	if bitmap then
		r.JS_LICE_DestroyBitmap(bitmap)
	end
	hwnd, bitmap, last_state, drag = nil, nil, nil, nil
end

local function attach(window, width, height)
	hwnd = window
	bitmap = r.JS_LICE_CreateBitmap(true, width, height)
	r.JS_Composite(hwnd, 0, 0, width, height, bitmap, 0, 0, width, height, true)
	for _, message in ipairs({ DOWN, UP }) do
		r.JS_WindowMessage_Intercept(hwnd, message, false)
		local _, _, time = r.JS_WindowMessage_Peek(hwnd, message)
		peeked[message] = time
	end
end

local size

local function loop()
	r.defer(loop)
	local editor = r.MIDIEditor_GetActive()
	local take = editor and r.MIDIEditor_GetTake(editor)
	local window = editor and r.JS_Window_FindChildByID(editor, VIEW)
	if not window or not take or not r.ValidatePtr2(0, take, "MediaItem_Take*") then
		detach()
		return
	end
	local _, width, height = r.JS_Window_GetClientSize(window)
	if window ~= hwnd or size ~= width .. "x" .. height then
		detach()
		attach(window, width, height)
		size = width .. "x" .. height
	end
	local view = read_view(take)
	right_button(take, view)

	-- notes that are moved with the left button have no line until it is released
	local hide = not view or r.JS_Mouse_GetState(1) & 1 == 1
	local _, hash = r.MIDI_GetHash(take, true, "")
	local state = hide and "hidden"
		or table.concat({ hash, view.tick, view.zoom, view.top, view.height }, " ")
	if state ~= last_state then
		last_state = state
		if hide then
			r.JS_LICE_Clear(bitmap, 0)
			r.JS_Window_InvalidateRect(hwnd, 0, 0, width, height, false)
		else
			draw(take, view, width, height)
		end
	end
end

r.atexit(detach)
loop()
