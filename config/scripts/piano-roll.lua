-- Piano roll like Logic: drag a note up or down with the right button to change the
-- velocity of the selected notes. The one under the mouse is played until the button is
-- released. Double-click on the handle that resizes the piano roll to close it. The
-- first one that opens is zoomed in, the next ones have the same zoom.

local r = reaper
local VIEW = 1001 -- id of the window with the notes
local _, scale = r.get_config_var_string("uiscale")
local RULER = math.floor(64 * tonumber(scale)) -- its height, at the top of the same window
local ROW = 12 -- default height of the notes in pixels
local DOWN, UP = "WM_RBUTTONDOWN", "WM_RBUTTONUP"
local DOUBLE = "WM_LBUTTONDBLCLK"
local SET_CURSOR = "WM_SETCURSOR"

local hwnd
local peeked = { [DOWN] = 0, [UP] = 0 }
local drag -- velocity change in progress
local forward_up = false
-- in seconds: time before the first sound, a click is shorter, and between two sounds
local DELAY, PERIOD = 0.5, 1.0
-- the one that REAPER also uses for its own velocity drag
local CURSOR = r.JS_Mouse_LoadCursorFromFile(r.GetResourcePath() .. "/Cursors/midi_vel.cur")
	or r.JS_Mouse_LoadCursor(32645) -- up/down arrow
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

-- Return the length of the loop in ticks and how many times it is repeated.
local function repeats(take)
	local item = r.GetMediaItemTake_Item(take)
	if r.GetMediaItemInfo_Value(item, "B_LOOPSRC") == 0 then
		return 0, 0
	end
	local start = r.GetMediaItemInfo_Value(item, "D_POSITION")
	local stop = start + r.GetMediaItemInfo_Value(item, "D_LENGTH")
	local quarters = r.GetMediaSourceLength(r.GetMediaItemTake_Source(take))
	local length = r.MIDI_GetPPQPosFromProjQN(take, quarters)
		- r.MIDI_GetPPQPosFromProjQN(take, 0)
	local last = r.MIDI_GetPPQPosFromProjTime(take, stop)
	return length, math.max(0, math.ceil(last / length - 1e-6) - 1)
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
	r.JS_WindowMessage_Intercept(hwnd, SET_CURSOR, false) -- keep REAPER from changing it
	r.JS_Mouse_SetCursor(CURSOR)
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
	if drag.moved then
		local velocity = select(8, r.MIDI_GetNote(drag.take, drag.note))
		local x = r.GetMousePosition()
		r.TrackCtl_SetToolTip(string.format("%d", velocity), x + 16, y - 24, true)
	end
	if r.time_precise() >= drag.next_sound then
		play_sound()
	end
end

local function end_drag(up)
	r.JS_WindowMessage_Release(hwnd, SET_CURSOR)
	local played = drag.preview
	stop_sound()
	if drag.moved then
		local item = r.GetMediaItemTake_Item(drag.take)
		r.Undo_OnStateChange_Item(0, "Change note velocity", item)
		r.TrackCtl_SetToolTip("", 0, 0, true)
	elseif up and not played then
		-- only a click: let REAPER show its menu
		post(DOWN, drag.message)
		post(UP, up)
	end
	drag = nil
end

local function right_button(take)
	local down, up = peek(DOWN), peek(UP)
	if down then
		local view = read_view(take)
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

local function detach()
	stop_sound()
	if hwnd and r.JS_Window_IsWindow(hwnd) then
		r.JS_WindowMessage_Release(hwnd, DOWN .. "," .. UP .. "," .. SET_CURSOR)
	end
	hwnd, drag = nil, nil
end

local function attach(window)
	hwnd = window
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

local zoomed = false

-- Make room for the velocity numbers. There is no setting for the default zoom.
local function zoom_once(editor, take)
	local view = not zoomed and read_view(take)
	if view then
		zoomed = true
		if view.height == ROW then
			r.MIDIEditor_OnCommand(editor, 40111) -- View: Zoom in vertically
		end
	end
end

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
	if window ~= hwnd then
		detach()
		attach(window)
	end
	zoom_once(editor, take)
	right_button(take)
end

r.atexit(function()
	detach()
	release_dock()
	os.remove(MIDI_FILE)
end)
loop()
