-- REAPER runs this file when it starts.

local DIR = reaper.GetResourcePath() .. "/Scripts/reaper-config/"
dofile(DIR .. "control-bar.lua")
dofile(DIR .. "extension.lua")
dofile(DIR .. "inspector.lua")
dofile(DIR .. "loop.lua")
dofile(DIR .. "piano-roll.lua")
os.execute("python3 -B '" .. DIR .. "space.py' &")
