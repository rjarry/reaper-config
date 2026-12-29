-- Ask for the type of the new track: audio, instrument or track template. It is
-- inserted after the selected track.

local r = reaper
local TEMPLATES = r.GetResourcePath() .. "/TrackTemplates"

-- Append the templates of a folder and of its subfolders.
local function find_templates(folder, found)
	local i = 0
	local name = r.EnumerateFiles(folder, i)
	while name do
		if name:match("%.RTrackTemplate$") then
			found[#found + 1] = { name = name:gsub("%.RTrackTemplate$", ""):gsub("_", " "), path = folder .. "/" .. name }
		end
		i = i + 1
		name = r.EnumerateFiles(folder, i)
	end
	i = 0
	name = r.EnumerateSubdirectories(folder, i)
	while name do
		find_templates(folder .. "/" .. name, found)
		i = i + 1
		name = r.EnumerateSubdirectories(folder, i)
	end
	return found
end

local function audio_track(input)
	r.Undo_BeginBlock()
	r.Main_OnCommand(40001, 0) -- Track: Insert new track
	r.SetMediaTrackInfo_Value(r.GetSelectedTrack(0, 0), "I_RECINPUT", input)
	r.Undo_EndBlock("Insert audio track", -1)
end

local templates = find_templates(TEMPLATES, {})
table.sort(templates, function(a, b)
	return a.name < b.name
end)
local names = {}
for i, template in ipairs(templates) do
	names[i] = template.name
end
local menu = "#Create which type of track?||Audio mono|Audio stereo|Instrument..."
if #names > 0 then
	names[#names] = "<" .. names[#names]
	menu = menu .. "|>Template|" .. table.concat(names, "|")
end

-- the submenu itself has no number
local choice = gfx.showmenu(menu) - 1
if choice == 1 then
	audio_track(0) -- first input
elseif choice == 2 then
	audio_track(1024) -- first two inputs
elseif choice == 3 then
	r.Main_OnCommand(40701, 0) -- Insert virtual instrument on new track...
elseif choice > 3 then
	r.Main_openProject(templates[choice - 3].path)
end
