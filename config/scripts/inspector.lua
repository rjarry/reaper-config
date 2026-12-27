-- Channel strips like the inspector of Logic. When the mixer is docked on the
-- left, it only shows the selected track and its output. Clicking on a send
-- shows its destination instead of the output.

local r = reaper
local LEFT = 1

local source, output -- tracks which are shown
local last_selected, last_project, last_count, was_left
local pressed -- what is under the mouse button
local press_time, press_in_mixer = 0, false

local function exists(track)
	return track and r.ValidatePtr2(0, track, "MediaTrack*")
end

-- Folder, bus or master. Tracks without main send play through a normal send,
-- the loudest one if there are others.
local function output_of(track)
	if r.GetMediaTrackInfo_Value(track, "B_MAINSEND") == 1 then
		return r.GetParentTrack(track) or r.GetMasterTrack(0)
	end
	local best, loudest = nil, -1
	for i = 0, r.GetTrackNumSends(track, 0) - 1 do
		local volume = r.GetTrackSendInfo_Value(track, 0, i, "D_VOL")
		if volume > loudest then
			best = r.GetTrackSendInfo_Value(track, 0, i, "P_DESTTRACK")
			loudest = volume
		end
	end
	return best
end

local function show(is_visible, with_master)
	local changed = false
	r.PreventUIRefresh(1)
	for i = 0, r.CountTracks(0) - 1 do
		local track = r.GetTrack(0, i)
		local value = is_visible(track) and 1 or 0
		if r.GetMediaTrackInfo_Value(track, "B_SHOWINMIXER") ~= value then
			r.SetMediaTrackInfo_Value(track, "B_SHOWINMIXER", value)
			changed = true
		end
	end
	-- bit 2 is set when the master is hidden in the mixer
	local flags = r.GetMasterTrackVisibility()
	local wanted = with_master and flags & ~2 or flags | 2
	if wanted ~= flags then
		r.SetMasterTrackVisibility(wanted)
		changed = true
	end
	r.PreventUIRefresh(-1)
	if changed then
		r.TrackList_AdjustWindows(false)
	end
end

-- Return the destination of the send that was clicked, once the button is
-- released: changing the mixer earlier would interrupt the move of its level.
local function clicked_send()
	local down = r.JS_Mouse_GetState(1) & 1 == 1
	if down and not pressed then
		local track, part = r.GetThingFromPoint(r.GetMousePosition())
		pressed = { track = track, part = part }
		press_time, press_in_mixer = r.time_precise(), part:find("mcp") ~= nil
	elseif not down and pressed then
		local track, part = pressed.track, pressed.part
		pressed = nil
		local index = part:match("sendlist %d+ send:(%d+)")
		if index and exists(track) then
			local send = tonumber(index)
			return track, r.GetTrackSendInfo_Value(track, 0, send, "P_DESTTRACK")
		end
	end
end

local function loop()
	r.defer(loop)
	local left = r.DockGetPosition(r.GetConfigWantsDock("mixer")) == LEFT
	-- projects opened in the same tab have the same handle
	local handle, file = r.EnumProjects(-1)
	local project = tostring(handle) .. file
	if r.GetToggleCommandState(40389) == 0 then
		r.Main_OnCommand(40389, 0) -- Mixer: Toggle show master track on right side
	end
	if not left then
		if was_left ~= left or project ~= last_project then
			show(function() return true end, true)
		end
		was_left, last_project = left, project
		return
	end
	local count = r.GetProjectStateChangeCount(0)
	local refresh = was_left ~= left or project ~= last_project or count ~= last_count
	was_left, last_project, last_count = left, project, count

	local track, destination = clicked_send()
	if exists(destination) then
		source, output = track, destination
		refresh = true
	end
	local selected = r.GetSelectedTrack(0, 0)
	if selected ~= last_selected then
		last_selected = selected
		-- keep the same strips when clicking on one of them
		local click = press_in_mixer and r.time_precise() - press_time < 0.5
		if selected and not click then
			source, output = selected, output_of(selected)
			refresh = true
		end
	end
	if not exists(source) then
		source = selected or r.GetTrack(0, 0)
		output = source and output_of(source)
		refresh = true
	elseif output and output ~= r.GetMasterTrack(0) and not exists(output) then
		output = output_of(source)
		refresh = true
	end
	if refresh then
		show(function(t) return t == source or t == output end,
			output == r.GetMasterTrack(0) or not source)
	end
end

loop()
