-- Mute the selected items or tracks. Clicking on an item also selects its track:
-- the last one that was clicked, item or track, tells which are wanted.

local r = reaper
local items, tracks = r.CountSelectedMediaItems(0), r.CountSelectedTracks(0)
if items > 0 and (tracks == 0 or r.GetCursorContext2(true) == 1) then
	r.Main_OnCommand(40175, 0) -- Item properties: Toggle mute
else
	r.Main_OnCommand(6, 0) -- Track: Toggle mute for selected tracks
end
