-- Selecting a loop region in the ruler turns repeat on. Clicking on the region or
-- turning repeat off clears it.

local r = reaper
local last_project, had_region, was_on
local press -- horizontal position of the mouse when it was pressed in the ruler
local was_down = false

-- Return the time under the mouse after a click in the ruler, but not a drag.
local function clicked_time()
	local down = r.JS_Mouse_GetState(1) & 1 == 1
	local pressed, released = down and not was_down, was_down and not down
	was_down = down
	if pressed or released then
		local in_ruler = r.BR_GetMouseCursorContext() == "ruler" and not OVER_BOXES
		local x = r.GetMousePosition()
		if pressed then
			press = in_ruler and x or nil
		elseif press and in_ruler and math.abs(x - press) < 4 then
			return r.BR_GetMouseCursorContext_Position()
		end
	end
end

local function loop()
	r.defer(loop)
	local handle, file = r.EnumProjects(-1)
	local project = tostring(handle) .. file
	local first, last = r.GetSet_LoopTimeRange(false, true, 0, 0, false)
	local has_region, on = last > first, r.GetSetRepeat(-1) == 1
	local time = clicked_time()
	if has_region and time and time >= first and time <= last then
		r.GetSet_LoopTimeRange(true, true, 0, 0, false)
		has_region = false
	end
	if project == last_project then
		if has_region ~= had_region then
			on = has_region
			r.GetSetRepeat(on and 1 or 0)
		elseif was_on and not on and has_region then
			r.GetSet_LoopTimeRange(true, true, 0, 0, false)
			has_region = false
		end
	end
	last_project, had_region, was_on = project, has_region, on
end

loop()
