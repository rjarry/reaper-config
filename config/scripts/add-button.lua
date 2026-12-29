-- Open the dialog of new-track.lua with the (+) button below the tracks, which only
-- inserts audio tracks. Clicks are only intercepted when the mouse is on it.

local r = reaper
local NEW_TRACK = "_RS9ee8565f2e9e91adf8138bac862092c91c681f91" -- see reaper-kb.ini
local DOWN, UP = "WM_LBUTTONDOWN", "WM_LBUTTONUP"
-- Center of the button below the last track and its radius, with uiscale=1.1
local CENTER, RADIUS = 38, 14

local panel, last_time

-- Bottom of the last visible track, from the top of the panel.
local function tracks_bottom()
	for i = r.CountTracks(0) - 1, -1, -1 do
		local track = i < 0 and r.GetMasterTrack(0) or r.GetTrack(0, i)
		local height = r.GetMediaTrackInfo_Value(track, "I_WNDH")
		if height > 0 then
			return r.GetMediaTrackInfo_Value(track, "I_TCPY") + height
		end
	end
	return 0
end

-- Return the panel of the tracks if the mouse is on its button.
local function find_button()
	local x, y = r.GetMousePosition()
	local window = r.JS_Window_FromPoint(x, y)
	if not window or r.JS_Window_GetClassName(window) ~= "REAPERTCPDisplay" then
		return
	end
	local _, left, top, right = r.JS_Window_GetRect(window)
	local dx, dy = x - (left + right) / 2, y - top - tracks_bottom() - CENTER
	if dx * dx + dy * dy <= RADIUS * RADIUS then
		return window
	end
end

local function release()
	if panel and r.JS_Window_IsWindow(panel) then
		r.JS_WindowMessage_Release(panel, DOWN .. "," .. UP)
	end
	panel = nil
end

local function loop()
	r.defer(loop)
	if panel then
		local _, _, time = r.JS_WindowMessage_Peek(panel, UP)
		if time ~= last_time then
			release()
			r.Main_OnCommand(r.NamedCommandLookup(NEW_TRACK), 0)
			return
		end
	end
	local window = find_button()
	if window ~= panel then
		release()
		-- let REAPER see the end of a drag that started elsewhere
		if window and r.JS_Mouse_GetState(1) == 0 then
			panel = window
			r.JS_WindowMessage_Intercept(panel, DOWN, false)
			r.JS_WindowMessage_Intercept(panel, UP, false)
			_, _, last_time = r.JS_WindowMessage_Peek(panel, UP)
		end
	end
end

r.atexit(release)
loop()
