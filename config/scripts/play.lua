-- Play/stop. Like Logic, start from the beginning of the loop when repeat is on.

if reaper.GetPlayState() & 1 == 0 and reaper.GetSetRepeat(-1) == 1 then
	local first, last = reaper.GetSet_LoopTimeRange(false, true, 0, 0, false)
	if last > first then
		reaper.SetEditCurPos(first, true, false)
	end
end
reaper.Main_OnCommand(40044, 0) -- Transport: Play/stop
