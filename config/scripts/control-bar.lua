-- Control bar with an LCD like Logic, instead of the transport of REAPER.
-- Double-click on the position, the tempo or the signature to change them.

local r = reaper
local DIR = r.GetResourcePath() .. "/Scripts/reaper-config/"
local DOCK_LEFT, DOCK_TOP, DOCK_BOTTOM = 1, 2, 0
local FONT = "Liberation Sans"
local LCD_W, LCD_H, BUTTON_W = 520, 48, 44

local GRAY = { 0.29, 0.29, 0.29 }
local BLUE = { 0.24, 0.48, 0.85 }
local GREEN = { 0.25, 0.65, 0.29 }
local RED = { 0.85, 0.22, 0.20 }
local GOLD = { 0.85, 0.65, 0.13 }

local function mixer_is_full()
	return r.DockGetPosition(r.GetConfigWantsDock("mixer")) == 0
end

-- The mixer is on the left, with only the selected track, or at the bottom.
local function toggle_mixer()
	local dock = mixer_is_full() and DOCK_LEFT or DOCK_BOTTOM
	r.Dock_UpdateDockID("mixer", dock)
	if r.GetToggleCommandState(40078) == 0 then
		r.Main_OnCommand(40078, 0) -- View: Toggle mixer visible
	else
		-- Mixer: Toggle docking in docker, twice to move it
		r.Main_OnCommand(40083, 0)
		r.Main_OnCommand(40083, 0)
	end
	local track = r.GetSelectedTrack(0, 0)
	if track then
		r.SetMixerScroll(track)
	end
end

local function command(id)
	return function()
		r.Main_OnCommand(id, 0)
	end
end

local function toggled(id)
	return function()
		return r.GetToggleCommandState(id) == 1
	end
end

local function bit(mask)
	return function()
		return r.GetPlayState() & mask ~= 0
	end
end

-- Icons are drawn around the center of the button.
local BUTTONS = {
	{
		icon = function(x, y)
			gfx.rect(x - 8, y - 7, 3, 15)
			gfx.triangle(x + 7, y - 7, x + 7, y + 7, x - 4, y)
		end,
		run = command(40042), -- Transport: Go to start of project
	},
	{
		icon = function(x, y)
			gfx.rect(x - 6, y - 6, 13, 13)
		end,
		run = command(1016), -- Transport: Stop
	},
	{
		icon = function(x, y)
			gfx.triangle(x - 5, y - 8, x - 5, y + 8, x + 8, y)
		end,
		run = function()
			dofile(DIR .. "play.lua")
		end,
		on = bit(1),
		color = GREEN,
	},
	{
		icon = function(x, y)
			gfx.circle(x, y, 7, true, true)
		end,
		run = command(1013), -- Transport: Record
		on = bit(4),
		color = RED,
	},
	{
		icon = function(x, y)
			gfx.roundrect(x - 9, y - 5, 18, 10, 5, true)
			gfx.triangle(x - 2, y - 9, x - 2, y - 1, x + 4, y - 5)
		end,
		run = command(1068), -- Transport: Toggle repeat
		on = toggled(1068),
		color = GOLD,
	},
	{
		icon = function(x, y)
			gfx.line(x - 6, y + 7, x - 2, y - 8, true)
			gfx.line(x + 6, y + 7, x + 2, y - 8, true)
			gfx.line(x - 6, y + 7, x + 6, y + 7, true)
			gfx.line(x - 2, y - 8, x + 2, y - 8, true)
			gfx.line(x, y + 3, x + 8, y - 6, true)
		end,
		run = command(40364), -- Options: Toggle metronome
		on = toggled(40364),
		color = BLUE,
	},
}

local MIXER = {
	icon = function(x, y)
		for i, knob in ipairs({ 3, -5, 0 }) do
			local fader = x - 14 + 7 * i
			gfx.line(fader, y - 8, fader, y + 8)
			gfx.rect(fader - 2, y + knob - 1, 5, 4)
		end
	end,
	run = toggle_mixer,
	on = mixer_is_full,
	color = BLUE,
}

local function position()
	if r.GetPlayState() & 1 == 1 then
		return r.GetPlayPosition()
	end
	return r.GetCursorPosition()
end

-- Return what the LCD shows at this time.
local function read(time)
	local beats, measure, beats_per_bar, _, denominator =
		r.TimeMap2_timeToBeats(0, time)
	-- Logic counts from 1, with 240 ticks per sixteenth
	local ticks = math.floor(beats * 960 * 4 / denominator + 0.5)
	local ticks_per_beat = 960 * 4 // denominator
	if ticks >= beats_per_bar * ticks_per_beat then
		ticks, measure = 0, measure + 1
	end
	local rest = ticks % ticks_per_beat
	local offset = r.SNM_GetIntConfigVar("projmeasoffs", 0)
	local quarters_per_minute = r.TimeMap_GetDividedBpmAtTime(time) * 4 / denominator
	return {
		bar = tostring(measure + 1 + offset),
		beat = tostring(ticks // ticks_per_beat + 1),
		division = tostring(rest // 240 + 1),
		tick = string.format("%03d", rest % 240 + 1),
		tempo = string.format("%.2f", quarters_per_minute),
		signature = beats_per_bar .. "/" .. denominator,
		clock = r.format_timestr_pos(time, "", 0),
	}
end

local function ask_position()
	local ok, text = r.GetUserInputs("Go to", 1, "Bar.beat", "")
	if ok and text:match("^%s*%-?%d") then
		r.SetEditCurPos(r.parse_timestr_pos(text, 2), true, true)
	end
end

-- Change the tempo marker in effect at this time, or the project if there is none.
local function set_tempo(time, bpm, numerator, denominator)
	r.Undo_BeginBlock()
	local index = r.FindTempoTimeSigMarker(0, time + 1e-9)
	if index < 0 then
		if bpm then
			r.SetCurrentBPM(0, bpm, false)
		else
			r.SetTempoTimeSigMarker(
				0, -1, 0, -1, -1, r.Master_GetTempo(), numerator, denominator, false
			)
		end
	else
		local _, at, _, _, old_bpm, old_num, old_den, linear =
			r.GetTempoTimeSigMarker(0, index)
		r.SetTempoTimeSigMarker(
			0, index, at, -1, -1, bpm or old_bpm,
			numerator or old_num, denominator or old_den, linear
		)
	end
	r.UpdateTimeline()
	r.Undo_EndBlock("Change tempo or time signature", -1)
end

local function ask_tempo(lcd, time)
	local ok, text = r.GetUserInputs("Tempo", 1, "BPM", lcd.tempo)
	local bpm = ok and tonumber(text)
	if bpm and bpm >= 2 and bpm <= 960 then
		set_tempo(time, bpm)
	end
end

local function ask_signature(lcd, time)
	local ok, text = r.GetUserInputs("Time signature", 1, "Signature", lcd.signature)
	local num, den = (ok and text or ""):match("^%s*(%d+)%s*/%s*(%d+)%s*$")
	num, den = tonumber(num), tonumber(den)
	if num and num > 0 and den > 0 and den <= 64 and den & (den - 1) == 0 then
		set_tempo(time, nil, num, den)
	end
end

-- x and width of the LCD fields
local FIELDS = {
	{ key = "bar", label = "BAR", x = 8, w = 80 },
	{ key = "beat", label = "BEAT", x = 88, w = 46 },
	{ key = "division", label = "DIV", x = 134, w = 36 },
	{ key = "tick", label = "TICK", x = 170, w = 60 },
	{ key = "tempo", label = "TEMPO", x = 244, w = 96, ask = ask_tempo },
	{ key = "signature", label = "TIME", x = 344, w = 66, ask = ask_signature },
	{ key = "clock", x = 414, w = 98, small = true },
}

gfx.init("Control bar", 1000, 56, 1 + (DOCK_TOP << 8))
gfx.setfont(1, FONT, 27)
gfx.setfont(2, FONT, 10)
gfx.setfont(3, FONT, 14)

local function centered(font, text, x, y, w)
	gfx.setfont(font)
	gfx.x, gfx.y = x + (w - gfx.measurestr(text)) // 2, y
	gfx.drawstr(text)
end

local function lcd_origin()
	local buttons = 8 + #BUTTONS * BUTTON_W
	return math.max(buttons + 12, (gfx.w - LCD_W) // 2), (gfx.h - LCD_H) // 2
end

local function button_origin(i)
	if i > #BUTTONS then
		return gfx.w - BUTTON_W - 8
	end
	return 8 + (i - 1) * BUTTON_W
end

local function each_button(callback)
	for i, button in ipairs(BUTTONS) do
		callback(button, button_origin(i))
	end
	callback(MIXER, button_origin(#BUTTONS + 1))
end

local function draw(lcd)
	gfx.clear = 0x2E2E2E
	gfx.set(0.18, 0.18, 0.18)
	gfx.rect(0, 0, gfx.w, gfx.h)
	each_button(function(button, x)
		local on = button.on and button.on()
		gfx.set(table.unpack(on and button.color or GRAY))
		gfx.rect(x, (gfx.h - 32) // 2, BUTTON_W - 2, 32)
		gfx.set(0.92, 0.92, 0.92)
		button.icon(x + BUTTON_W // 2 - 1, gfx.h // 2)
	end)
	local x, y = lcd_origin()
	gfx.set(0.11, 0.12, 0.14)
	gfx.rect(x, y, LCD_W, LCD_H)
	gfx.set(0.25, 0.27, 0.30)
	gfx.line(x + 236, y + 6, x + 236, y + LCD_H - 7)
	gfx.line(x + 412, y + 6, x + 412, y + LCD_H - 7)
	for _, field in ipairs(FIELDS) do
		gfx.set(0.76, 0.86, 0.96, field.small and 0.6 or 1)
		if field.small then
			centered(3, lcd[field.key], x + field.x, y + 17, field.w)
		else
			centered(1, lcd[field.key], x + field.x, y + 4, field.w)
			gfx.set(0.76, 0.86, 0.96, 0.5)
			centered(2, field.label, x + field.x, y + 34, field.w)
		end
	end
	gfx.update()
end

local function inside(x, w)
	return gfx.mouse_x >= x and gfx.mouse_x < x + w
end

local function click(lcd, time, double)
	each_button(function(button, x)
		if inside(x, BUTTON_W - 2) then
			button.run()
		end
	end)
	if double then
		local x = lcd_origin()
		for _, field in ipairs(FIELDS) do
			if inside(x + field.x, field.w) then
				(field.ask or ask_position)(lcd, time)
			end
		end
	end
end

local last_state, last_click, was_down = "", 0, false

local function loop()
	local key = gfx.getchar()
	if key < 0 then
		return
	end
	if key == 32 then
		dofile(DIR .. "play.lua")
	elseif key == 13 then
		r.Main_OnCommand(40042, 0) -- Transport: Go to start of project
	end
	local time = position()
	local lcd = read(time)
	local down = gfx.mouse_cap & 1 == 1
	if down and not was_down then
		local now = r.time_precise()
		local double = now - last_click < 0.4
		last_click = double and 0 or now
		click(lcd, time, double)
	end
	was_down = down

	-- only draw when something has changed
	local state = { gfx.w, gfx.h }
	for _, field in ipairs(FIELDS) do
		state[#state + 1] = lcd[field.key]
	end
	each_button(function(button)
		state[#state + 1] = tostring(button.on and button.on())
	end)
	state = table.concat(state, " ")
	if state ~= last_state then
		last_state = state
		draw(lcd)
	end
	r.defer(loop)
end

loop()
