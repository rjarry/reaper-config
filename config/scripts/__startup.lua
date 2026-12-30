-- REAPER runs this file when it starts.

local DIR = reaper.GetResourcePath() .. "/Scripts/reaper-config/"
dofile(DIR .. "control-bar.lua")
-- the plugin of the extension folder does the same as these ones
if reaper.GetExtState("reaper_logic", "loaded") == "" then
	dofile(DIR .. "add-button.lua")
	dofile(DIR .. "inspector.lua")
	dofile(DIR .. "loop.lua")
	dofile(DIR .. "piano-roll.lua")
	dofile(DIR .. "ruler.lua")
	os.execute("python3 -B '" .. DIR .. "space.py' &")
end
