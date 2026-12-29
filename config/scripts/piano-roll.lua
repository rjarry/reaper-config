-- Piano roll like Logic: a line in each note shows its velocity, the longer the
-- louder. Drag a note up or down with the right button to change the velocity of
-- the selected notes. The note under the mouse is played until the button is
-- released. Double-click on the handle that resizes the piano roll to close it.

local r = reaper
local VIEW = 1001 -- id of the window with the notes
local RULER = 64 -- its height in pixels, at the top of the same window
local DOWN, UP = "WM_RBUTTONDOWN", "WM_RBUTTONUP"
local DOUBLE = "WM_LBUTTONDBLCLK"
-- opaque: the lines are light, as in Logic, except on selected notes which are pale
local LINE, SELECTED_LINE = 0xFFF0F6B8, 0xFF303030

local hwnd, bitmap, last_state
local peeked = { [DOWN] = 0, [UP] = 0 }
local drag -- velocity change in progress
local forward_up = false
-- in seconds: time before the first sound, a click is shorter, and between two sounds
local DELAY, PERIOD = 0.5, 1.0
local MIDI_FILE = r.GetResourcePath() .. "/velocity.mid"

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

-- Return the length of the loop, how many times it is repeated and the end of the item,
-- in ticks.
local function repeats(take)
	local item = r.GetMediaItemTake_Item(take)
	if r.GetMediaItemInfo_Value(item, "B_LOOPSRC") == 0 then
		return 0, 0, math.huge
	end
	local start = r.GetMediaItemInfo_Value(item, "D_POSITION")
	local stop = start + r.GetMediaItemInfo_Value(item, "D_LENGTH")
	local quarters = r.GetMediaSourceLength(r.GetMediaItemTake_Source(take))
	local length = r.MIDI_GetPPQPosFromProjQN(take, quarters)
		- r.MIDI_GetPPQPosFromProjQN(take, 0)
	local last = r.MIDI_GetPPQPosFromProjTime(take, stop)
	return length, math.max(0, math.ceil(last / length - 1e-6) - 1), last
end

local function note_at(take, view, x, y)
	local tick = view.tick + x / view.zoom
	local length, count = repeats(take)
	if count > 0 then
		tick = tick - length * math.max(0, math.min(count, tick // length))
	end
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

local function stop_sound()
	if drag and drag.preview then
		r.CF_Preview_Stop(drag.preview)
		r.PCM_Source_Destroy(drag.source)
		drag.preview = nil
	end
end

-- Play the note under the mouse with the instrument of its track. Previews need a
-- file. The note starts after 10 ticks, because REAPER stops all notes when a preview
-- starts, and rings until the next one.
local function play_sound()
	stop_sound()
	drag.next_sound = r.time_precise() + PERIOD
	local _, _, _, _, _, channel, pitch, velocity = r.MIDI_GetNote(drag.take, drag.note)
	local ticks = math.floor(960 * (PERIOD + 1) * r.Master_GetTempo() / 60)
	local length =
		string.char(0x80 | ticks >> 14 & 127, 0x80 | ticks >> 7 & 127, ticks & 127)
	local events = string.char(10, 0x90 | channel, pitch, velocity)
		.. length
		.. string.char(0x80 | channel, pitch, 0, 0, 0xFF, 0x2F, 0)
	local file = assert(io.open(MIDI_FILE, "wb"))
	file:write("MThd", string.pack(">I4I2I2I2", 6, 0, 1, 960))
	file:write("MTrk", string.pack(">s4", events))
	file:close()
	drag.source = r.PCM_Source_CreateFromFile(MIDI_FILE)
	drag.preview = r.CF_CreatePreview(drag.source)
	r.CF_Preview_SetOutputTrack(drag.preview, 0, r.GetMediaItemTake_Track(drag.take))
	r.CF_Preview_Play(drag.preview)
end

local function start_drag(take, note, message)
	local _, selected = r.MIDI_GetNote(take, note)
	if not selected then
		r.MIDI_SelectAll(take, false)
		r.MIDI_SetNote(take, note, true, nil, nil, nil, nil, nil, nil, true)
	end
	local _, y = r.GetMousePosition()
	drag = {
		take = take, note = note, y = y, change = 0, message = message, notes = {},
		next_sound = r.time_precise() + DELAY,
	}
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
	if r.time_precise() >= drag.next_sound then
		play_sound()
	end
end

local function end_drag(up)
	local played = drag.preview
	stop_sound()
	if drag.moved then
		local item = r.GetMediaItemTake_Item(drag.take)
		r.Undo_OnStateChange_Item(0, "Change note velocity", item)
	elseif up and not played then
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
	if drag then
		-- the message goes to another window if the mouse is not over the notes anymore
		local released = r.JS_Mouse_GetState(2) == 0
		if up or released and drag.released then
			end_drag(up)
		else
			drag.released = released -- the message may still come
		end
	elseif up and forward_up then
		post(UP, up)
		forward_up = false
	end
end

local function draw(take, view, width, height)
	r.JS_LICE_Clear(bitmap, 0)
	local length, count, stop = repeats(take)
	each_note(take, function(_, first, last, pitch, velocity, selected)
		local w = (last - first) * view.zoom
		local y = RULER + (view.top - pitch) * view.height + view.height // 2
		if y <= RULER or y >= height or w < 8 then
			return
		end
		local thick = view.height >= 12 and 2 or 1
		local color = selected and SELECTED_LINE or LINE
		for i = 0, count do
			local tick = first + i * length
			local x = (tick - view.tick) * view.zoom
			local from = math.floor(math.max(0, x + 3))
			local to = math.min(width, x + 3 + (w - 6) * velocity / 127)
			if to > from and tick < stop then
				r.JS_LICE_FillRect(
					bitmap, from, math.floor(y), math.ceil(to - from), thick, color, 1, "COPY"
				)
			end
		end
	end)
	r.JS_Window_InvalidateRect(hwnd, 0, 0, width, height, false)
end

local function detach()
	stop_sound()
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

local dock, last_double -- panel around the piano roll, time of its last double-click

local function release_dock()
	if dock and r.JS_Window_IsWindow(dock) then
		r.JS_WindowMessage_Release(dock, DOUBLE)
	end
	dock = nil
end

-- By default, a double-click on the handle at the top of the panel extends it below
-- the mixer.
local function close_on_double_click(editor)
	local docked = editor and r.DockIsChildOfDock(editor) >= 0
	local panel = docked and r.JS_Window_IsVisible(editor) and r.JS_Window_GetParent(editor)
		or nil
	if panel ~= dock then
		release_dock()
		if panel then
			dock = panel
			r.JS_WindowMessage_Intercept(dock, DOUBLE, false)
			_, _, last_double = r.JS_WindowMessage_Peek(dock, DOUBLE)
		end
	end
	if not dock then
		return
	end
	local _, _, time, w_low, w_high, x, y = r.JS_WindowMessage_Peek(dock, DOUBLE)
	if time == last_double then
		return
	end
	last_double = time
	local _, _, dock_top = r.JS_Window_GetRect(dock)
	local _, _, editor_top = r.JS_Window_GetRect(editor)
	if y < editor_top - dock_top then
		release_dock()
		r.MIDIEditor_OnCommand(editor, 2) -- File: Close window
	else
		r.JS_WindowMessage_Post(dock, DOUBLE, w_low, w_high, x, y)
	end
end

local size

local function loop()
	r.defer(loop)
	close_on_double_click(r.MIDIEditor_GetActive())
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
		or table.concat(
			{ hash, view.tick, view.zoom, view.top, view.height, repeats(take) }, " "
		)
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

r.atexit(function()
	detach()
	release_dock()
	os.remove(MIDI_FILE)
end)
loop()
