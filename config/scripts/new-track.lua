-- Dialog that asks for the name and the type of the new track: audio, instrument,
-- bus or track template. It is inserted after the selected track, or at the end for a
-- bus. Type the name, then choose with the mouse, or with the arrows and Enter.
-- Escape goes back or closes it.

local r = reaper
local TITLE = "New track"
local WIDTH, ROW, MARGIN = 300, 30, 12
local UP, DOWN, ENTER, ESCAPE, BACKSPACE = 30064, 1685026670, 13, 27, 8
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

local name = "" -- typed in the dialog

local function set_name(default)
	local new = name ~= "" and name or default
	if new then
		r.GetSetMediaTrackInfo_String(r.GetSelectedTrack(0, 0), "P_NAME", new, true)
	end
end

-- Return "Track #3" after "Track #2". The converted songs have names without a #.
local function next_name(prefix)
	local last = 0
	for i = 0, r.CountTracks(0) - 1 do
		local _, track = r.GetSetMediaTrackInfo_String(r.GetTrack(0, i), "P_NAME", "", false)
		last = math.max(last, tonumber(track:match("^" .. prefix .. " #?(%d+)$")) or 0)
	end
	return prefix .. " #" .. last + 1
end

local function audio_track(input)
	r.Undo_BeginBlock()
	local default = next_name("Track")
	r.Main_OnCommand(40001, 0) -- Track: Insert new track
	r.SetMediaTrackInfo_Value(r.GetSelectedTrack(0, 0), "I_RECINPUT", input)
	set_name(default)
	r.Undo_EndBlock("Insert audio track", -1)
end

-- REAPER creates the track later, if an instrument is chosen in its window.
local function instrument_track()
	local count, stop = r.CountTracks(0), r.time_precise() + 1
	r.Main_OnCommand(40701, 0) -- Insert virtual instrument on new track...
	local function wait()
		if r.CountTracks(0) > count then
			-- without its own undo point, the next undo loses these changes
			r.Undo_BeginBlock()
			-- REAPER arms it, whatever the settings of new tracks
			r.SetMediaTrackInfo_Value(r.GetSelectedTrack(0, 0), "I_RECARM", 0)
			set_name()
			r.Undo_EndBlock("Set up instrument track", 1)
			return
		end
		if r.JS_Window_Find("Insert Virtual Instrument on New Track...", true) then
			stop = r.time_precise() + 1
		end
		if r.time_precise() < stop then
			r.defer(wait)
		end
	end
	wait()
end

-- Like in Logic, a bus is only visible in the mixer and cannot record.
local function bus_track()
	r.Undo_BeginBlock()
	local default = next_name("Bus")
	r.Main_OnCommand(40702, 0) -- Track: Insert new track at end of track list
	local track = r.GetSelectedTrack(0, 0)
	r.SetMediaTrackInfo_Value(track, "B_AUTO_RECARM", 0)
	r.SetMediaTrackInfo_Value(track, "I_RECARM", 0)
	r.SetMediaTrackInfo_Value(track, "I_RECINPUT", -1)
	r.SetMediaTrackInfo_Value(track, "B_SHOWINTCP", 0)
	set_name(default)
	r.TrackList_AdjustWindows(false)
	r.Undo_EndBlock("Insert bus", -1)
end

local templates = find_templates(TEMPLATES, {})
table.sort(templates, function(a, b)
	return a.name < b.name
end)
for _, template in ipairs(templates) do
	template.run = function()
		r.Undo_BeginBlock()
		r.Main_openProject(template.path)
		set_name()
		r.Undo_EndBlock("Insert track template", -1)
	end
end

local types = {
	title = "Create which type of track?",
	{
		name = "Audio mono",
		default = next_name("Track"),
		run = function()
			audio_track(0) -- first input
		end,
	},
	{
		name = "Audio stereo",
		default = next_name("Track"),
		run = function()
			audio_track(1024) -- first two inputs
		end,
	},
	{ name = "Instrument...", run = instrument_track },
	{ name = "Bus", run = bus_track, default = next_name("Bus") },
}
if #templates > 0 then
	templates.title = "Which template?"
	types[#types + 1] = { name = "Template...", list = templates }
end

local list, selected, clicked, mouse_y

-- Show a list in the middle of the main window.
local function open(new)
	list, selected = new, 1
	clicked, mouse_y = true, nil -- ignore the click that opened the list
	local width, height = WIDTH, ROW * (#list + 2) + 2 * MARGIN
	local _, left, top, right, bottom = r.JS_Window_GetRect(r.GetMainHwnd())
	gfx.quit()
	gfx.init(TITLE, width, height, 0, (left + right - width) // 2, (top + bottom - height) // 2)
	-- without a border to resize it, sway does not tile the window
	local window = r.JS_Window_Find(TITLE, true)
	r.JS_Window_SetStyle(window, "CAPTION,SYSMENU")
	r.JS_Window_SetFocus(window)
	gfx.setfont(1, "Liberation Sans", 16)
	gfx.clear = 0x383838
end

local function draw()
	local text = (ROW - gfx.texth) // 2
	gfx.set(0.15, 0.15, 0.15)
	gfx.rect(MARGIN, MARGIN, gfx.w - 2 * MARGIN, ROW)
	gfx.x, gfx.y = 2 * MARGIN, MARGIN + text
	if name == "" then
		gfx.set(0.55, 0.55, 0.55)
		gfx.drawstr("|" .. (list[selected].default or "Name"))
	else
		gfx.set(0.9, 0.9, 0.9)
		gfx.drawstr(name .. "|")
	end
	gfx.set(0.7, 0.7, 0.7)
	gfx.x, gfx.y = 2 * MARGIN, MARGIN + ROW + text
	gfx.drawstr(list.title)
	for i, item in ipairs(list) do
		local y = MARGIN + (i + 1) * ROW
		if i == selected then
			gfx.set(0.16, 0.44, 0.71)
			gfx.rect(MARGIN, y, gfx.w - 2 * MARGIN, ROW)
		end
		gfx.set(0.9, 0.9, 0.9)
		gfx.x, gfx.y = 2 * MARGIN, y + text
		gfx.drawstr(item.name)
	end
	gfx.update()
end

local function loop()
	local key = gfx.getchar()
	if key == ESCAPE and list == templates then
		open(types)
	elseif key == ESCAPE or key == -1 then
		gfx.quit()
		return
	end

	local hovered = (gfx.mouse_y - MARGIN) // ROW - 1
	local inside = list[hovered] and gfx.mouse_x >= 0 and gfx.mouse_x < gfx.w
	if inside and mouse_y and gfx.mouse_y ~= mouse_y then
		selected = hovered // 1
	end
	mouse_y = gfx.mouse_y
	if key == DOWN then
		selected = selected % #list + 1
	elseif key == UP then
		selected = (selected - 2) % #list + 1
	elseif key == BACKSPACE then
		name = name:sub(1, (utf8.offset(name, -1) or 1) - 1)
	elseif key >= 32 and key < 256 and key ~= 127 then
		name = name .. utf8.char(key)
	end

	local click = gfx.mouse_cap & 1 == 1
	if key == ENTER or (click and not clicked and inside) then
		local item = list[selected]
		if not item.list then
			gfx.quit()
			item.run()
			return
		end
		open(item.list)
	end
	clicked = click
	draw()
	r.defer(loop)
end

r.set_action_options(3) -- open it again if it is already open
open(types)
loop()
