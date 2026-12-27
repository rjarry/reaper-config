-- REAPER runs this file when it starts.

local DIR = reaper.GetResourcePath() .. "/Scripts/reaper-config/"
dofile(DIR .. "control-bar.lua")
dofile(DIR .. "inspector.lua")
dofile(DIR .. "loop.lua")
