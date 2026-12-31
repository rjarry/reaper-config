# Actions: MIDI Editor

[Index](../README.md)

| ID | Action | Shortcut | Mine | State | My state |
|---|---|---|---|---|---|
| 2 | File: Close window |  |  |  |  |
| 998 | Edit: Move events left/right (mousewheel/MIDI relative only) | Shift+HorizWheel |  |  |  |
| 999 | Edit: Adjust value for events (mousewheel/MIDI controller only) | Shift+Mousewheel | **none** |  |  |
| 1000 | Edit: Insert note at edit cursor (no advance edit cursor) |  |  |  |  |
| 1005 | File: Save file (MIDI file mode only) or project (in-project MIDI mode) | Ctrl+S |  |  |  |
| 1011 | View: Zoom out horizontally | -, Down, NumPad - | **-, Down, NumPad -, R** |  |  |
| 1012 | View: Zoom in horizontally | +, =, NumPad +, Up | **+, =, NumPad +, Up, T** |  |  |
| 1013 | File: Revert file (MIDI file mode only) | Alt+R |  |  |  |
| 1014 | View: Toggle snap to grid | Alt+S |  |  |  |
| 1017 | View: Toggle grid | Alt+G |  |  |  |
| 1139 | Transport: Toggle repeat | R | **C** |  |  |
| 1140 | Transport: Play |  |  |  |  |
| 1141 | Transport: Pause |  |  |  |  |
| 1142 | Transport: Stop |  |  |  |  |
| 2000 | Action: Prompt to continue (only valid within custom actions) |  |  |  |  |
| 2001 | Action: Set action loop start (only valid within custom actions) |  |  |  |  |
| 2002 | Action: Prompt to go to action loop start (only valid within custom actions) |  |  |  |  |
| 2003 | Action: Modify MIDI CC/mousewheel: Negative |  |  |  |  |
| 2004 | Action: Modify MIDI CC/mousewheel: 0.5x |  |  |  |  |
| 2005 | Action: Modify MIDI CC/mousewheel: 2x |  |  |  |  |
| 2006 | Action: Modify MIDI CC/mousewheel: +10% |  |  |  |  |
| 2007 | Action: Modify MIDI CC/mousewheel: -10% |  |  |  |  |
| 2008 | Action: Wait 0.1 seconds before next action |  |  |  |  |
| 2009 | Action: Wait 0.5 seconds before next action |  |  |  |  |
| 2010 | Action: Wait 1 second before next action |  |  |  |  |
| 2011 | Action: Wait 5 seconds before next action |  |  |  |  |
| 2012 | Action: Wait 10 seconds before next action |  |  |  |  |
| 2013 | Action: Skip next action if CC parameter &lt;0/mid |  |  |  |  |
| 2014 | Action: Skip next action if CC parameter >0/mid |  |  |  |  |
| 2015 | Action: Skip next action if CC parameter &lt;=0/mid |  |  |  |  |
| 2016 | Action: Skip next action if CC parameter >=0/mid |  |  |  |  |
| 2017 | Action: Skip next action if CC parameter ==0/mid |  |  |  |  |
| 2018 | Action: Skip next action if CC parameter !=0/mid |  |  |  |  |
| 2019 | Action: Arm next action |  |  |  |  |
| 2020 | Action: Disarm action |  |  |  |  |
| 2021 | Action: Toggle arm of next action |  |  |  |  |
| 2022 | Action: Skip next action, set CC parameter to relative +1 if action toggle state enabled, -1 if disabled, 0 if toggle state unavailable. |  |  |  |  |
| 2023 | Action: Skip next action, set CC parameter to relative +1 if action armed, 0 otherwise |  |  |  |  |
| 2024 | Action: Debug MIDI CC/mousewheel value to console |  |  |  |  |
| 2999 | Action: Repeat the most recent action |  |  |  |  |
| 3000 | Action: Repeat the action prior to the most recent action |  |  |  |  |
| 40001 | Edit: Insert note at mouse cursor | Insert |  |  |  |
| 40002 | Edit: Delete notes |  |  |  |  |
| 40003 | Edit: Select all notes |  |  |  |  |
| 40004 | Edit: Event properties | Ctrl+F2 |  |  |  |
| 40006 | Edit: Select all events | Ctrl+A |  |  |  |
| 40009 | Quantize... | Q |  |  |  |
| 40010 | Edit: Copy | Ctrl+C |  |  |  |
| 40011 | Edit: Paste | Ctrl+V |  |  |  |
| 40012 | Edit: Cut | Ctrl+X |  |  |  |
| 40013 | Edit: Undo | Ctrl+Z |  |  |  |
| 40014 | Edit: Redo | Ctrl+Shift+Z |  |  |  |
| 40016 | Transport: Play/stop | Space | **none** |  |  |
| 40017 | Transport: Play/pause | Ctrl+Space |  |  |  |
| 40018 | Options: Toggle window docking |  |  |  |  |
| 40019 | Edit: Reverse all events |  |  |  |  |
| 40020 | Edit: Set events to channel 01 |  |  |  |  |
| 40021 | Edit: Set events to channel 02 |  |  |  |  |
| 40022 | Edit: Set events to channel 03 |  |  |  |  |
| 40023 | Edit: Set events to channel 04 |  |  |  |  |
| 40024 | Edit: Set events to channel 05 |  |  |  |  |
| 40025 | Edit: Set events to channel 06 |  |  |  |  |
| 40026 | Edit: Set events to channel 07 |  |  |  |  |
| 40027 | Edit: Set events to channel 08 |  |  |  |  |
| 40028 | Edit: Set events to channel 09 |  |  |  |  |
| 40029 | Edit: Set events to channel 10 |  |  |  |  |
| 40030 | Edit: Set events to channel 11 |  |  |  |  |
| 40031 | Edit: Set events to channel 12 |  |  |  |  |
| 40032 | Edit: Set events to channel 13 |  |  |  |  |
| 40033 | Edit: Set events to channel 14 |  |  |  |  |
| 40034 | Edit: Set events to channel 15 |  |  |  |  |
| 40035 | Edit: Set events to channel 16 |  |  |  |  |
| 40036 | View: Go to start of file | W, Home |  |  |  |
| 40037 | View: Go to end of file | End |  |  |  |
| 40038 | File: Export contents as .MID |  |  |  |  |
| 40039 | Options: Synchronize transport with main transport |  |  |  |  |
| 40040 | View: Show velocity handles on notes | Alt+9 |  |  |  |
| 40041 | Options: Preview notes when inserting or editing |  |  |  |  |
| 40042 | Mode: Piano Roll | Alt+1 |  |  |  |
| 40043 | Mode: Named Notes (Drum Map) | Alt+2 |  |  |  |
| 40045 | View: Show note names on notes | Alt+0 |  |  |  |
| 40046 | Edit: Split notes | S | **B** |  |  |
| 40047 | Navigate: Move edit cursor left by grid | Left, Ctrl+NumPad 4 |  |  |  |
| 40048 | Navigate: Move edit cursor right by grid | Ctrl+NumPad 6, Right |  |  |  |
| 40049 | Edit: Increase pitch cursor one semitone | Ctrl+NumPad 8, Shift+Up |  |  |  |
| 40050 | Edit: Decrease pitch cursor one semitone | Shift+Down, Ctrl+NumPad 2 |  |  |  |
| 40051 | Edit: Insert note at edit cursor | I, Shift+I, Ctrl+NumPad 5 |  |  |  |
| 40052 | Edit: Split notes at mouse cursor | Shift+S |  |  |  |
| 40053 | Options: F1-F12 as step input mode |  |  |  |  |
| 40055 | Edit: Mute events (toggle) | Alt+M | **Alt+M, M** |  |  |
| 40056 | Mode: Event List | Alt+3 |  |  |  |
| 40057 | Edit: Mute events |  |  |  |  |
| 40058 | Edit: Unmute events |  |  |  |  |
| 40060 | View: Show note names on piano roll keys |  |  |  |  |
| 40110 | Options: Display note length in velocity lane |  |  |  |  |
| 40111 | View: Zoom in vertically | Page Up, Ctrl+Shift+Up | **Page Up** |  |  |
| 40112 | View: Zoom out vertically | Ctrl+Shift+Down, Page Down | **Page Down** |  |  |
| 40138 | View: Scroll view up | Alt+Up |  |  |  |
| 40139 | View: Scroll view down | Alt+Down |  |  |  |
| 40140 | View: Scroll view left | Alt+Left |  |  |  |
| 40141 | View: Scroll view right | Alt+Right |  |  |  |
| 40143 | View: Show custom note row view |  |  |  |  |
| 40150 | View: Go to play cursor | ' |  |  |  |
| 40151 | View: Go to edit cursor | " |  |  |  |
| 40152 | Step input: Insert note at current -12 semitones |  |  |  |  |
| 40153 | Step input: Insert note at current -11 semitones |  |  |  |  |
| 40154 | Step input: Insert note at current -10 semitones |  |  |  |  |
| 40155 | Step input: Insert note at current -09 semitones |  |  |  |  |
| 40156 | Step input: Insert note at current -08 semitones |  |  |  |  |
| 40157 | Step input: Insert note at current -07 semitones |  |  |  |  |
| 40158 | Step input: Insert note at current -06 semitones |  |  |  |  |
| 40159 | Step input: Insert note at current -05 semitones |  |  |  |  |
| 40160 | Step input: Insert note at current -04 semitones |  |  |  |  |
| 40161 | Step input: Insert note at current -03 semitones |  |  |  |  |
| 40162 | Step input: Insert note at current -02 semitones |  |  |  |  |
| 40163 | Step input: Insert note at current -01 semitones |  |  |  |  |
| 40164 | Step input: Insert note at current note |  |  |  |  |
| 40165 | Step input: Insert note at current +01 semitones |  |  |  |  |
| 40166 | Step input: Insert note at current +02 semitones |  |  |  |  |
| 40167 | Step input: Insert note at current +03 semitones |  |  |  |  |
| 40168 | Step input: Insert note at current +04 semitones |  |  |  |  |
| 40169 | Step input: Insert note at current +05 semitones |  |  |  |  |
| 40170 | Step input: Insert note at current +06 semitones |  |  |  |  |
| 40171 | Step input: Insert note at current +07 semitones |  |  |  |  |
| 40172 | Step input: Insert note at current +08 semitones |  |  |  |  |
| 40173 | Step input: Insert note at current +09 semitones |  |  |  |  |
| 40174 | Step input: Insert note at current +10 semitones |  |  |  |  |
| 40175 | Step input: Insert note at current +11 semitones |  |  |  |  |
| 40176 | Step input: Insert note at current +12 semitones |  |  |  |  |
| 40177 | Edit: Move notes up one semitone | NumPad 8, Ctrl+Up |  |  |  |
| 40178 | Edit: Move notes down one semitone | Ctrl+Down, NumPad 2 |  |  |  |
| 40179 | Edit: Move notes up one octave | Alt+NumPad 8 | **Alt+NumPad 8, Ctrl+Shift+Up** |  |  |
| 40180 | Edit: Move notes down one octave | Alt+NumPad 2 | **Alt+NumPad 2, Ctrl+Shift+Down** |  |  |
| 40181 | Edit: Move notes left one pixel | Ctrl+Shift+Left, Alt+NumPad 4 |  |  |  |
| 40182 | Edit: Move notes right one pixel | Alt+NumPad 6, Ctrl+Shift+Right |  |  |  |
| 40183 | Edit: Move notes left one grid unit | Ctrl+Left, NumPad 4 |  |  |  |
| 40184 | Edit: Move notes right one grid unit | NumPad 6, Ctrl+Right |  |  |  |
| 40185 | Edit: Move edit cursor left one pixel | Shift+Left, Ctrl+Alt+NumPad 4 |  |  |  |
| 40186 | Edit: Move edit cursor right one pixel | Ctrl+Alt+NumPad 6, Shift+Right |  |  |  |
| 40187 | Edit: Increase pitch cursor one octave | Alt+Shift+Up |  |  |  |
| 40188 | Edit: Decrease pitch cursor one octave | Alt+Shift+Down |  |  |  |
| 40189 | Grid: Set to 1/48 (1/32 note triplet) |  |  |  |  |
| 40190 | Grid: Set to 1/32 |  |  |  |  |
| 40191 | Grid: Set to 1/24 (1/16 note triplet) |  |  |  |  |
| 40192 | Grid: Set to 1/16 |  |  |  |  |
| 40193 | Grid: Set to 1/12 (1/8 note triplet) |  |  |  |  |
| 40195 | Grid: Set to 1/10 (1/8 note quintuplet) |  |  |  |  |
| 40196 | Grid: Set to 1/9 |  |  |  |  |
| 40197 | Grid: Set to 1/8 |  |  |  |  |
| 40198 | Grid: Set to 1/7 (1/4 note septuplet) |  |  |  |  |
| 40199 | Grid: Set to 1/6 (1/4 note triplet) |  |  |  |  |
| 40200 | Grid: Set to 1/5 (1/4 note quintuplet) |  |  |  |  |
| 40201 | Grid: Set to 1/4 |  |  |  |  |
| 40202 | Grid: Set to 1/3 (1/2 note triplet) |  |  |  |  |
| 40203 | Grid: Set to 1/2 |  |  |  |  |
| 40204 | Grid: Set to 1 |  |  |  |  |
| 40205 | Grid: Set to 2 |  |  |  |  |
| 40206 | Grid: Set to 3 |  |  |  |  |
| 40207 | Grid: Set to 4 |  |  |  |  |
| 40210 | Grid: Multiply grid size by 2 |  |  |  |  |
| 40211 | Grid: Multiply grid size by 3 |  |  |  |  |
| 40212 | Grid: Multiply grid size by 1/2 |  |  |  |  |
| 40213 | Grid: Multiply grid size by 1/3 |  |  |  |  |
| 40214 | Edit: Unselect all |  |  |  |  |
| 40215 | Channel: Show only previous channel |  |  |  |  |
| 40216 | Channel: Show only next channel |  |  |  |  |
| 40217 | Channel: Show all channels | ~ |  |  |  |
| 40218 | Channel: Show only channel 01 | Shift+1 |  |  |  |
| 40219 | Channel: Show only channel 02 | Shift+2 |  |  |  |
| 40220 | Channel: Show only channel 03 | Shift+3 |  |  |  |
| 40221 | Channel: Show only channel 04 | Shift+4 |  |  |  |
| 40222 | Channel: Show only channel 05 | Shift+5 |  |  |  |
| 40223 | Channel: Show only channel 06 | Shift+6 |  |  |  |
| 40224 | Channel: Show only channel 07 | Shift+7 |  |  |  |
| 40225 | Channel: Show only channel 08 | Shift+8 |  |  |  |
| 40226 | Channel: Show only channel 09 | Shift+9 |  |  |  |
| 40227 | Channel: Show only channel 10 | Shift+0 |  |  |  |
| 40228 | Channel: Show only channel 11 |  |  |  |  |
| 40229 | Channel: Show only channel 12 |  |  |  |  |
| 40230 | Channel: Show only channel 13 |  |  |  |  |
| 40231 | Channel: Show only channel 14 |  |  |  |  |
| 40232 | Channel: Show only channel 15 |  |  |  |  |
| 40233 | Channel: Show only channel 16 |  |  |  |  |
| 40234 | CC: Next CC lane |  |  |  |  |
| 40235 | CC: Previous CC lane |  |  |  |  |
| 40237 | CC: Set CC lane to Velocity |  |  |  |  |
| 40238 | CC: Set CC lane to 000 Bank Select MSB |  |  |  |  |
| 40239 | CC: Set CC lane to 001 Mod Wheel MSB |  |  |  |  |
| 40240 | CC: Set CC lane to 002 Breath MSB |  |  |  |  |
| 40241 | CC: Set CC lane to 003 |  |  |  |  |
| 40242 | CC: Set CC lane to 004 Foot Pedal MSB |  |  |  |  |
| 40243 | CC: Set CC lane to 005 Portamento MSB |  |  |  |  |
| 40244 | CC: Set CC lane to 006 Data Entry MSB |  |  |  |  |
| 40245 | CC: Set CC lane to 007 Volume MSB |  |  |  |  |
| 40246 | CC: Set CC lane to 008 Balance MSB |  |  |  |  |
| 40247 | CC: Set CC lane to 009 |  |  |  |  |
| 40248 | CC: Set CC lane to 010 Pan Position MSB |  |  |  |  |
| 40249 | CC: Set CC lane to 011 Expression MSB |  |  |  |  |
| 40250 | CC: Set CC lane to 012 Control 1 MSB |  |  |  |  |
| 40251 | CC: Set CC lane to 013 Control 2 MSB |  |  |  |  |
| 40252 | CC: Set CC lane to 014 |  |  |  |  |
| 40253 | CC: Set CC lane to 015 |  |  |  |  |
| 40254 | CC: Set CC lane to 016 GP Slider 1 |  |  |  |  |
| 40255 | CC: Set CC lane to 017 GP Slider 2 |  |  |  |  |
| 40256 | CC: Set CC lane to 018 GP Slider 3 |  |  |  |  |
| 40257 | CC: Set CC lane to 019 GP Slider 4 |  |  |  |  |
| 40258 | CC: Set CC lane to 020 |  |  |  |  |
| 40259 | CC: Set CC lane to 021 |  |  |  |  |
| 40260 | CC: Set CC lane to 022 |  |  |  |  |
| 40261 | CC: Set CC lane to 023 |  |  |  |  |
| 40262 | CC: Set CC lane to 024 |  |  |  |  |
| 40263 | CC: Set CC lane to 025 |  |  |  |  |
| 40264 | CC: Set CC lane to 026 |  |  |  |  |
| 40265 | CC: Set CC lane to 027 |  |  |  |  |
| 40266 | CC: Set CC lane to 028 |  |  |  |  |
| 40267 | CC: Set CC lane to 029 |  |  |  |  |
| 40268 | CC: Set CC lane to 030 |  |  |  |  |
| 40269 | CC: Set CC lane to 031 |  |  |  |  |
| 40270 | CC: Set CC lane to 032 Bank Select LSB |  |  |  |  |
| 40271 | CC: Set CC lane to 033 Mod Wheel LSB |  |  |  |  |
| 40272 | CC: Set CC lane to 034 Breath LSB |  |  |  |  |
| 40273 | CC: Set CC lane to 035 |  |  |  |  |
| 40274 | CC: Set CC lane to 036 Foot Pedal LSB |  |  |  |  |
| 40275 | CC: Set CC lane to 037 Portamento LSB |  |  |  |  |
| 40276 | CC: Set CC lane to 038 Data Entry LSB |  |  |  |  |
| 40277 | CC: Set CC lane to 039 Volume LSB |  |  |  |  |
| 40278 | CC: Set CC lane to 040 Balance LSB |  |  |  |  |
| 40279 | CC: Set CC lane to 041 |  |  |  |  |
| 40280 | CC: Set CC lane to 042 Pan Position LSB |  |  |  |  |
| 40281 | CC: Set CC lane to 043 Expression LSB |  |  |  |  |
| 40282 | CC: Set CC lane to 044 Control 1 LSB |  |  |  |  |
| 40283 | CC: Set CC lane to 045 Control 2 LSB |  |  |  |  |
| 40284 | CC: Set CC lane to 046 |  |  |  |  |
| 40285 | CC: Set CC lane to 047 |  |  |  |  |
| 40286 | CC: Set CC lane to 048 |  |  |  |  |
| 40287 | CC: Set CC lane to 049 |  |  |  |  |
| 40288 | CC: Set CC lane to 050 |  |  |  |  |
| 40289 | CC: Set CC lane to 051 |  |  |  |  |
| 40290 | CC: Set CC lane to 052 |  |  |  |  |
| 40291 | CC: Set CC lane to 053 |  |  |  |  |
| 40292 | CC: Set CC lane to 054 |  |  |  |  |
| 40293 | CC: Set CC lane to 055 |  |  |  |  |
| 40294 | CC: Set CC lane to 056 |  |  |  |  |
| 40295 | CC: Set CC lane to 057 |  |  |  |  |
| 40296 | CC: Set CC lane to 058 |  |  |  |  |
| 40297 | CC: Set CC lane to 059 |  |  |  |  |
| 40298 | CC: Set CC lane to 060 |  |  |  |  |
| 40299 | CC: Set CC lane to 061 |  |  |  |  |
| 40300 | CC: Set CC lane to 062 |  |  |  |  |
| 40301 | CC: Set CC lane to 063 |  |  |  |  |
| 40302 | CC: Set CC lane to 064 Hold Pedal (on/off) |  |  |  |  |
| 40303 | CC: Set CC lane to 065 Portamento (on/off) |  |  |  |  |
| 40304 | CC: Set CC lane to 066 Sostenuto (on/off) |  |  |  |  |
| 40305 | CC: Set CC lane to 067 Soft Pedal (on/off) |  |  |  |  |
| 40306 | CC: Set CC lane to 068 Legato Pedal (on/off) |  |  |  |  |
| 40307 | CC: Set CC lane to 069 Hold 2 Pedal (on/off) |  |  |  |  |
| 40308 | CC: Set CC lane to 070 Sound Variation |  |  |  |  |
| 40309 | CC: Set CC lane to 071 Timbre/Resonance |  |  |  |  |
| 40310 | CC: Set CC lane to 072 Sound Release |  |  |  |  |
| 40311 | CC: Set CC lane to 073 Sound Attack |  |  |  |  |
| 40312 | CC: Set CC lane to 074 Brightness/Cutoff Freq |  |  |  |  |
| 40313 | CC: Set CC lane to 075 Sound Control 6 |  |  |  |  |
| 40315 | CC: Set CC lane to 077 Sound Control 8 |  |  |  |  |
| 40316 | CC: Set CC lane to 078 Sound Control 9 |  |  |  |  |
| 40317 | CC: Set CC lane to 079 Sound Control 10 |  |  |  |  |
| 40318 | CC: Set CC lane to 080 GP Button 1 (on/off) |  |  |  |  |
| 40319 | CC: Set CC lane to 081 GP Button 2 (on/off) |  |  |  |  |
| 40320 | CC: Set CC lane to 082 GP Button 3 (on/off) |  |  |  |  |
| 40321 | CC: Set CC lane to 083 GP Button 4 (on/off) |  |  |  |  |
| 40322 | CC: Set CC lane to 084 |  |  |  |  |
| 40323 | CC: Set CC lane to 085 |  |  |  |  |
| 40324 | CC: Set CC lane to 086 |  |  |  |  |
| 40325 | CC: Set CC lane to 087 |  |  |  |  |
| 40326 | CC: Set CC lane to 088 |  |  |  |  |
| 40327 | CC: Set CC lane to 089 |  |  |  |  |
| 40328 | CC: Set CC lane to 090 |  |  |  |  |
| 40329 | CC: Set CC lane to 091 Effects Level |  |  |  |  |
| 40330 | CC: Set CC lane to 092 Tremolo Level |  |  |  |  |
| 40331 | CC: Set CC lane to 093 Chorus Level |  |  |  |  |
| 40332 | CC: Set CC lane to 094 Celeste Level |  |  |  |  |
| 40333 | CC: Set CC lane to 095 Phaser Level |  |  |  |  |
| 40334 | CC: Set CC lane to 096 Data Button Inc |  |  |  |  |
| 40335 | CC: Set CC lane to 097 Data Button Dec |  |  |  |  |
| 40336 | CC: Set CC lane to 098 Non-Reg Parm LSB |  |  |  |  |
| 40337 | CC: Set CC lane to 099 Non-Reg Parm MSB |  |  |  |  |
| 40338 | CC: Set CC lane to 100 Reg Parm LSB |  |  |  |  |
| 40339 | CC: Set CC lane to 101 Reg Parm MSB |  |  |  |  |
| 40340 | CC: Set CC lane to 102 |  |  |  |  |
| 40341 | CC: Set CC lane to 103 |  |  |  |  |
| 40342 | CC: Set CC lane to 104 |  |  |  |  |
| 40343 | CC: Set CC lane to 105 |  |  |  |  |
| 40344 | CC: Set CC lane to 106 |  |  |  |  |
| 40345 | CC: Set CC lane to 107 |  |  |  |  |
| 40346 | CC: Set CC lane to 108 |  |  |  |  |
| 40347 | CC: Set CC lane to 109 |  |  |  |  |
| 40348 | CC: Set CC lane to 110 |  |  |  |  |
| 40349 | CC: Set CC lane to 111 |  |  |  |  |
| 40350 | CC: Set CC lane to 112 |  |  |  |  |
| 40351 | CC: Set CC lane to 113 |  |  |  |  |
| 40352 | CC: Set CC lane to 114 |  |  |  |  |
| 40353 | CC: Set CC lane to 115 |  |  |  |  |
| 40354 | CC: Set CC lane to 116 |  |  |  |  |
| 40355 | CC: Set CC lane to 117 |  |  |  |  |
| 40356 | CC: Set CC lane to 118 |  |  |  |  |
| 40357 | CC: Set CC lane to 119 |  |  |  |  |
| 40358 | CC: Set CC lane to Poly Aftertouch |  |  |  |  |
| 40366 | CC: Set CC lane to Pitch |  |  |  |  |
| 40367 | CC: Set CC lane to Program |  |  |  |  |
| 40368 | CC: Set CC lane to Channel Pressure |  |  |  |  |
| 40369 | CC: Set CC lane to Bank/Program Select |  |  |  |  |
| 40370 | CC: Set CC lane to Text Events |  |  |  |  |
| 40371 | CC: Set CC lane to Sysex |  |  |  |  |
| 40401 | Misc: Pass through key to main window |  |  |  |  |
| 40402 | Unquantize |  |  |  |  |
| 40403 | Freeze quantization |  |  |  |  |
| 40404 | Remove selected duplicate notes |  |  |  |  |
| 40405 | Set note ends to start of next note (legato) |  |  |  |  |
| 40406 | Quantize notes using last quantize dialog settings |  |  |  |  |
| 40407 | View: Cycle events view rectangles/triangles/diamonds |  |  |  |  |
| 40409 | Load note/CC names from file... |  |  |  |  |
| 40410 | Save note/CC names to file... |  |  |  |  |
| 40411 | Rename last clicked note... |  |  |  |  |
| 40412 | Clear all note/CC names |  |  |  |  |
| 40413 | Navigate: Select next note |  |  |  |  |
| 40414 | Navigate: Select previous note |  |  |  |  |
| 40415 | Remove selected duplicate events |  |  |  |  |
| 40416 | Rename last clicked CC lane... |  |  |  |  |
| 40420 | Show action list | ? |  |  |  |
| 40421 | Add previous note to selection |  |  |  |  |
| 40422 | Add next note to selection |  |  |  |  |
| 40425 | Select note nearest to the edit cursor |  |  |  |  |
| 40426 | Add note nearest to the edit cursor to selection |  |  |  |  |
| 40427 | Navigate: Select previous note with the same pitch |  |  |  |  |
| 40428 | Navigate: Select next note with the same pitch |  |  |  |  |
| 40429 | Edit: Paste preserving position in measure | Ctrl+Shift+V |  |  |  |
| 40430 | View: Zoom vertically (MIDI relative/mousewheel) | Ctrl+Mousewheel |  |  |  |
| 40431 | View: Zoom horizontally (MIDI relative/mousewheel) | Mousewheel, Alt+HorizWheel | **Ctrl+Shift+Mousewheel** |  |  |
| 40432 | View: Scroll vertically (MIDI relative/mousewheel) | Ctrl+Alt+Mousewheel | **Ctrl+Alt+Mousewheel, Mousewheel** |  |  |
| 40433 | View: Scroll horizontally (MIDI relative/mousewheel) | Alt+Mousewheel, HorizWheel | **Alt+Mousewheel** |  |  |
| 40434 | Select all notes with the same pitch |  |  |  |  |
| 40435 | Send all notes off to all MIDI outputs/plug-ins | F3 |  |  |  |
| 40436 | Loop points: Set start point |  |  |  |  |
| 40437 | Loop points: Set end point |  |  |  |  |
| 40438 | Move cursor to start of loop |  |  |  |  |
| 40439 | Move cursor to end of loop |  |  |  |  |
| 40440 | Navigate: Move edit cursor to start of selected events |  |  |  |  |
| 40441 | Loop: Halve loop length |  |  |  |  |
| 40442 | Loop: Double loop length |  |  |  |  |
| 40443 | View: Move edit cursor to mouse cursor |  |  |  |  |
| 40444 | Edit: Lengthen notes one pixel |  |  |  |  |
| 40445 | Edit: Shorten notes one pixel |  |  |  |  |
| 40446 | Edit: Lengthen notes one grid unit |  |  |  |  |
| 40447 | Edit: Shorten notes one grid unit |  |  |  |  |
| 40448 | View: Show events as triangles (drum mode) | Alt+6 |  |  |  |
| 40449 | View: Show events as rectangles (normal mode) | Alt+5 |  |  |  |
| 40450 | View: Show events as diamonds (drum mode) | Alt+7 |  |  |  |
| 40451 | Navigate: Move edit cursor to start of next measure |  |  |  |  |
| 40452 | View: Show all note rows |  |  |  |  |
| 40453 | View: Hide unused note rows |  |  |  |  |
| 40454 | View: Hide unused and unnamed note rows |  |  |  |  |
| 40455 | Rename MIDI take... |  |  |  |  |
| 40456 | Edit: Join notes | J |  |  |  |
| 40457 | Humanize notes... | H |  |  |  |
| 40458 | Insert text event... |  |  |  |  |
| 40459 | Timebase: Beats (project) |  |  |  |  |
| 40460 | Timebase: Time (project) |  |  |  |  |
| 40461 | Timebase: Sync to arrange view |  |  |  |  |
| 40462 | Edit: Note velocity +01 |  |  |  |  |
| 40463 | Edit: Note velocity +10 |  |  |  |  |
| 40464 | Edit: Note velocity -01 |  |  |  |  |
| 40465 | Edit: Note velocity -10 |  |  |  |  |
| 40466 | View: Zoom to content |  |  |  |  |
| 40467 | Time selection: Remove time selection and loop points |  |  |  |  |
| 40468 | View: Zoom to one loop iteration |  |  |  |  |
| 40469 | Quantize notes position to grid |  |  |  |  |
| 40470 | Timebase: Beats (source) |  |  |  |  |
| 40471 | Filter: Enable/disable event filter and show/hide filter window... |  |  |  |  |
| 40472 | Options: CC selection follows note selection |  |  |  |  |
| 40473 | Insert or edit text (lyric) event at first selected note |  |  |  |  |
| 40474 | Align lyric events with notes |  |  |  |  |
| 40475 | Shift lyric events forward one note |  |  |  |  |
| 40476 | Shift lyric events backward one note |  |  |  |  |
| 40477 | Misc: Close window if not docked, otherwise pass to main window | ESC |  |  |  |
| 40478 | Double length of MIDI (repeating contents) | Ctrl+Alt+2 |  |  |  |
| 40479 | Options: Drawing or selecting a note sets the new note length |  |  |  |  |
| 40480 | Insert sysex event... |  |  |  |  |
| 40481 | Options: MIDI inputs as step input mode |  |  |  |  |
| 40482 | Set channel for new events to 01 |  |  |  |  |
| 40483 | Set channel for new events to 02 |  |  |  |  |
| 40484 | Set channel for new events to 03 |  |  |  |  |
| 40485 | Set channel for new events to 04 |  |  |  |  |
| 40486 | Set channel for new events to 05 |  |  |  |  |
| 40487 | Set channel for new events to 06 |  |  |  |  |
| 40488 | Set channel for new events to 07 |  |  |  |  |
| 40489 | Set channel for new events to 08 |  |  |  |  |
| 40490 | Set channel for new events to 09 |  |  |  |  |
| 40491 | Set channel for new events to 10 |  |  |  |  |
| 40492 | Set channel for new events to 11 |  |  |  |  |
| 40493 | Set channel for new events to 12 |  |  |  |  |
| 40494 | Set channel for new events to 13 |  |  |  |  |
| 40495 | Set channel for new events to 14 |  |  |  |  |
| 40496 | Set channel for new events to 15 |  |  |  |  |
| 40497 | Set channel for new events to 16 |  |  |  |  |
| 40498 | View: Load note color map from file |  |  |  |  |
| 40499 | View: Clear note color map (use default) |  |  |  |  |
| 40500 | Activate next visible MIDI item | Alt+N |  |  |  |
| 40501 | Invert selection | Ctrl+I |  |  |  |
| 40502 | View: Move edit cursor to play cursor |  |  |  |  |
| 40503 | Import lyrics for selected notes from file |  |  |  |  |
| 40504 | Filter: Enable/disable event filter |  |  |  |  |
| 40632 | View: Show velocity numbers on notes |  |  |  |  |
| 40633 | Edit: Set note lengths to grid size |  |  |  |  |
| 40634 | Select next lyric event |  |  |  |  |
| 40635 | Select previous lyric event |  |  |  |  |
| 40636 | Activate previous visible MIDI item | Alt+Shift+N |  |  |  |
| 40637 | Options: Snap note ends to grid (when snap is enabled) |  |  |  |  |
| 40639 | Navigate: Move edit cursor to end of selected events |  |  |  |  |
| 40640 | Timebase: Toggle sync to arrange view |  |  |  |  |
| 40641 | Split notes on grid |  |  |  |  |
| 40642 | Customize MIDI editor toolbar |  |  |  |  |
| 40643 | Channel: Toggle channel 01 |  |  |  |  |
| 40644 | Channel: Toggle channel 02 |  |  |  |  |
| 40645 | Channel: Toggle channel 03 |  |  |  |  |
| 40646 | Channel: Toggle channel 04 |  |  |  |  |
| 40647 | Channel: Toggle channel 05 |  |  |  |  |
| 40648 | Channel: Toggle channel 06 |  |  |  |  |
| 40649 | Channel: Toggle channel 07 |  |  |  |  |
| 40650 | Channel: Toggle channel 08 |  |  |  |  |
| 40651 | Channel: Toggle channel 09 |  |  |  |  |
| 40652 | Channel: Toggle channel 10 |  |  |  |  |
| 40653 | Channel: Toggle channel 11 |  |  |  |  |
| 40654 | Channel: Toggle channel 12 |  |  |  |  |
| 40655 | Channel: Toggle channel 13 |  |  |  |  |
| 40656 | Channel: Toggle channel 14 |  |  |  |  |
| 40657 | Channel: Toggle channel 15 |  |  |  |  |
| 40658 | Channel: Toggle channel 16 |  |  |  |  |
| 40659 | Correct overlapping notes |  |  |  |  |
| 40660 | View: Scroll horizontally reversed (MIDI relative/mousewheel) |  | **Shift+Mousewheel, HorizWheel** |  |  |
| 40661 | View: Scroll vertically reversed (MIDI relative/mousewheel) |  |  |  |  |
| 40662 | View: Zoom horizontally reversed (MIDI relative/mousewheel) |  | **Ctrl+HorizWheel** |  |  |
| 40663 | View: Zoom vertically reversed (MIDI relative/mousewheel) |  |  |  |  |
| 40664 | Edit: Toggle selection of all CC events under selected notes |  |  |  |  |
| 40666 | Show raw MIDI data |  |  |  |  |
| 40667 | Edit: Delete events | Delete | **Delete, Backspace** |  |  |
| 40668 | Select all CC events in last clicked lane |  |  |  |  |
| 40669 | Unselect all CC events in last clicked lane |  |  |  |  |
| 40670 | Select all CC events |  |  |  |  |
| 40671 | Unselect all CC events |  |  |  |  |
| 40672 | Edit: Move CC events left 1 pixel |  |  |  |  |
| 40673 | Edit: Move CC events right 1 pixel |  |  |  |  |
| 40674 | Edit: Move CC events left by grid |  |  |  |  |
| 40675 | Edit: Move CC events right by grid |  |  |  |  |
| 40676 | Edit: Increase value a little bit for CC events |  |  |  |  |
| 40677 | Edit: Decrease value a little bit for CC events |  |  |  |  |
| 40678 | Reset all MIDI devices |  |  |  |  |
| 40679 | Toggle locking MIDI to project tempo at media item start time |  |  |  |  |
| 40680 | Edit: Set or insert CC event at mouse cursor |  |  |  |  |
| 40681 | Options: Correct overlapping notes while editing |  |  |  |  |
| 40682 | Navigate: Move edit cursor right one measure |  |  |  |  |
| 40683 | Navigate: Move edit cursor left one measure |  |  |  |  |
| 40684 | Navigate: Move edit cursor to start of measure |  |  |  |  |
| 40685 | Insert note: 1/128 |  |  |  |  |
| 40686 | Insert note: 1/128. |  |  |  |  |
| 40687 | Insert note: 1/64 |  |  |  |  |
| 40688 | Insert note: 1/64. |  |  |  |  |
| 40689 | Insert note: 1/32T |  |  |  |  |
| 40690 | Insert note: 1/32 |  |  |  |  |
| 40691 | Insert note: 1/32. |  |  |  |  |
| 40692 | Insert note: 1/16T |  |  |  |  |
| 40693 | Insert note: 1/16 |  |  |  |  |
| 40694 | Insert note: 1/16. |  |  |  |  |
| 40695 | Insert note: 1/8T |  |  |  |  |
| 40696 | Insert note: 1/8 |  |  |  |  |
| 40697 | Insert note: 1/8. |  |  |  |  |
| 40698 | Insert note: 1/4T |  |  |  |  |
| 40699 | Insert note: 1/4 |  |  |  |  |
| 40700 | Insert note: 1/4. |  |  |  |  |
| 40701 | Insert note: 1/2T |  |  |  |  |
| 40702 | Insert note: 1/2 |  |  |  |  |
| 40703 | Insert note: 1/2. |  |  |  |  |
| 40704 | Insert note: 1 |  |  |  |  |
| 40705 | Cursor: Advance 1/128 |  |  |  |  |
| 40706 | Cursor: Advance 1/128. |  |  |  |  |
| 40707 | Cursor: Advance 1/64 |  |  |  |  |
| 40708 | Cursor: Advance 1/64. |  |  |  |  |
| 40709 | Cursor: Advance 1/32T |  |  |  |  |
| 40710 | Cursor: Advance 1/32 |  |  |  |  |
| 40711 | Cursor: Advance 1/32. |  |  |  |  |
| 40712 | Cursor: Advance 1/16T |  |  |  |  |
| 40713 | Cursor: Advance 1/16 |  |  |  |  |
| 40714 | Cursor: Advance 1/16. |  |  |  |  |
| 40715 | Cursor: Advance 1/8T |  |  |  |  |
| 40716 | Cursor: Advance 1/8 |  |  |  |  |
| 40717 | Cursor: Advance 1/8. |  |  |  |  |
| 40718 | Cursor: Advance 1/4T |  |  |  |  |
| 40719 | Cursor: Advance 1/4 |  |  |  |  |
| 40720 | Cursor: Advance 1/4. |  |  |  |  |
| 40721 | Cursor: Advance 1/2T |  |  |  |  |
| 40722 | Cursor: Advance 1/2 |  |  |  |  |
| 40723 | Cursor: Advance 1/2. |  |  |  |  |
| 40724 | Cursor: Advance 1 |  |  |  |  |
| 40725 | View: Zoom to selected notes/CC |  |  |  |  |
| 40726 | View: Zoom to project loop selection |  |  |  |  |
| 40727 | Quantize events using last quantize dialog settings |  |  |  |  |
| 40728 | Quantize events to grid |  |  |  |  |
| 40729 | Quantize notes position and end to grid |  |  |  |  |
| 40731 | Edit: Copy events within time selection |  |  |  |  |
| 40732 | Edit: Cut events within time selection |  |  |  |  |
| 40733 | Edit: Copy events within time selection, if any (smart copy) | Ctrl+Shift+C |  |  |  |
| 40734 | Edit: Cut events within time selection, if any (smart cut) | Ctrl+Shift+X |  |  |  |
| 40736 | Time format: Measures.Beats.100ths |  |  |  |  |
| 40737 | Time format: Measures.Beats.PPQ |  |  |  |  |
| 40738 | Color notes by velocity |  |  |  |  |
| 40739 | Color notes/CC by channel |  |  |  |  |
| 40740 | Color notes by pitch |  |  |  |  |
| 40741 | Color notes/CC by source, using colormap |  |  |  |  |
| 40744 | Loop points: Remove loop points |  |  |  |  |
| 40745 | Time selection: Remove time selection |  |  |  |  |
| 40746 | Edit: Select all notes in time selection |  |  |  |  |
| 40747 | Edit: Select all CC events in time selection (in last clicked CC lane) |  |  |  |  |
| 40748 | Options: Always snap notes to the left (when snap is enabled) |  |  |  |  |
| 40750 | View: Toggle auto-view-scroll on playback |  |  |  |  |
| 40751 | Edit: Select all CC events in time selection (even if CC lane is hidden) |  |  |  |  |
| 40752 | Edit: Set time selection to selected notes |  |  |  |  |
| 40753 | Edit: Set loop points to selected notes |  |  |  |  |
| 40754 | Edit: Fit notes to time selection |  |  |  |  |
| 40755 | Set note position to edit cursor |  |  |  |  |
| 40756 | Select previous key signature |  |  |  |  |
| 40757 | Select next key signature |  |  |  |  |
| 40759 | Transpose notes... | T | **none** |  |  |
| 40760 | Time format: Ruler in Measures.Beats only |  |  |  |  |
| 40761 | Time format: Ruler also displays project H:M:S[:F] |  |  |  |  |
| 40762 | Filter: Show/hide filter window... | F |  |  |  |
| 40763 | Select previous key signature root |  |  |  |  |
| 40764 | Select next key signature root |  |  |  |  |
| 40765 | Edit: Make notes legato, preserving note start times |  |  |  |  |
| 40766 | Edit: Make notes legato, preserving relative note spacing |  |  |  |  |
| 40767 | Force selected notes into key signature |  |  |  |  |
| 40768 | Color notes/CC by track custom color |  |  |  |  |
| 40769 | Color notes/CC by media item custom color |  |  |  |  |
| 40771 | Edit: Set event channel higher |  |  |  |  |
| 40772 | Edit: Set event channel lower |  |  |  |  |
| 40773 | Edit: Set note length to double |  |  |  |  |
| 40774 | Edit: Set note length to half |  |  |  |  |
| 40775 | Edit: Set channel higher for new events |  |  |  |  |
| 40776 | Edit: Set channel lower for new events |  |  |  |  |
| 40777 | Toolbar: Open MIDI toolbar 1 |  |  |  |  |
| 40778 | Toolbar: Open MIDI toolbar 2 |  |  |  |  |
| 40779 | Toolbar: Open MIDI toolbar 3 |  |  |  |  |
| 40780 | Toolbar: Open MIDI toolbar 4 |  |  |  |  |
| 40781 | Toolbar: Open MIDI toolbar 1 at mouse cursor |  |  |  |  |
| 40782 | Toolbar: Open MIDI toolbar 2 at mouse cursor |  |  |  |  |
| 40783 | Toolbar: Open MIDI toolbar 3 at mouse cursor |  |  |  |  |
| 40784 | Toolbar: Open MIDI toolbar 4 at mouse cursor |  |  |  |  |
| 40785 | Toolbar: Switch to MIDI toolbar 1 |  |  |  |  |
| 40786 | Toolbar: Switch to MIDI toolbar 2 |  |  |  |  |
| 40787 | Toolbar: Switch to MIDI toolbar 3 |  |  |  |  |
| 40788 | Toolbar: Switch to MIDI toolbar 4 |  |  |  |  |
| 40789 | Toolbar: Switch to MIDI piano roll toolbar |  |  |  |  |
| 40790 | Edit: Trim left edge of note to edit cursor |  |  |  |  |
| 40791 | Edit: Trim right edge of note to edit cursor |  |  |  |  |
| 40792 | Edit: Move left edge of note to edit cursor |  |  |  |  |
| 40793 | Edit: Move right edge of note to edit cursor |  |  |  |  |
| 40794 | View: Toggle show MIDI editor windows |  |  |  |  |
| 40796 | Contents: Display editor contents menu at mouse position |  |  |  |  |
| 40797 | Contents: Activate previous MIDI media item on this track, clearing the editor first |  |  |  |  |
| 40798 | Contents: Activate next MIDI media item on this track, clearing the editor first |  |  |  |  |
| 40799 | Contents: Display all MIDI media items on this track |  |  |  |  |
| 40800 | Contents: Activate previous MIDI media item on this track, preserving existing editor contents |  |  |  |  |
| 40801 | Contents: Activate next MIDI media item on this track, preserving existing editor contents |  |  |  |  |
| 40802 | Edit: Select all CC events in time selection (in all visible CC lanes) |  |  |  |  |
| 40803 | Edit: Select all muted notes |  |  |  |  |
| 40804 | Edit: Delete trailing notes of less than 1/8 note in length |  |  |  |  |
| 40805 | Edit: Delete trailing notes of less than 1/16 note in length |  |  |  |  |
| 40806 | Edit: Delete trailing notes of less than 1/32 note in length |  |  |  |  |
| 40807 | Edit: Delete trailing notes of less than 1/64 note in length |  |  |  |  |
| 40808 | Edit: Delete trailing notes of less than 1/128 note in length |  |  |  |  |
| 40809 | Edit: Delete trailing notes of less than 1/256 note in length |  |  |  |  |
| 40810 | Edit: Delete all notes of less than 1/8 note in length |  |  |  |  |
| 40811 | Edit: Delete all notes of less than 1/16 note in length |  |  |  |  |
| 40812 | Edit: Delete all notes of less than 1/32 note in length |  |  |  |  |
| 40813 | Edit: Delete all notes of less than 1/64 note in length |  |  |  |  |
| 40814 | Edit: Delete all notes of less than 1/128 note in length |  |  |  |  |
| 40815 | Edit: Delete all notes of less than 1/256 note in length |  |  |  |  |
| 40816 | Options: Display 14-bit MSB/LSB CC data as a single entry in event list view and event properties dialog |  |  |  |  |
| 40817 | Options: Enable extending parent media item when editing MIDI notes (if parent item is exactly the length of the MIDI content) |  |  |  |  |
| 40818 | Contents: Show/hide track list |  |  |  |  |
| 40819 | Contents: Show/hide media item lane |  |  |  |  |
| 40820 | Options: Choose which tracks appear in track list |  |  |  |  |
| 40826 | Options: Active MIDI item follows media item selection changes in arrange view |  |  |  |  |
| 40829 | View: Toggle relative snap to grid |  |  |  |  |
| 40830 | Options: Preview on velocity change (when preview is enabled) |  |  |  |  |
| 40831 | Options: Preview on keyboard action (when preview is enabled) |  |  |  |  |
| 40832 | Options: Preview all selected notes that overlap with the edited note (when preview is enabled) |  |  |  |  |
| 40833 | Activate next MIDI item |  |  |  |  |
| 40834 | Activate previous MIDI item |  |  |  |  |
| 40835 | Activate next MIDI track |  |  |  |  |
| 40836 | Activate previous MIDI track |  |  |  |  |
| 40838 | Options: Double-click extends the bounds of the nearest media item |  |  |  |  |
| 40840 | CC: Set CC lane to 00/32 Bank Select 14-bit |  |  |  |  |
| 40841 | CC: Set CC lane to 01/33 Mod Wheel 14-bit |  |  |  |  |
| 40842 | CC: Set CC lane to 02/34 Breath 14-bit |  |  |  |  |
| 40843 | CC: Set CC lane to 03/35 14-bit |  |  |  |  |
| 40844 | CC: Set CC lane to 04/36 Foot Pedal 14-bit |  |  |  |  |
| 40845 | CC: Set CC lane to 05/37 Portamento 14-bit |  |  |  |  |
| 40846 | CC: Set CC lane to 06/38 Data Entry 14-bit |  |  |  |  |
| 40847 | CC: Set CC lane to 07/39 Volume 14-bit |  |  |  |  |
| 40848 | CC: Set CC lane to 08/40 Balance 14-bit |  |  |  |  |
| 40849 | CC: Set CC lane to 09/41 14-bit |  |  |  |  |
| 40850 | CC: Set CC lane to 10/42 Pan Position 14-bit |  |  |  |  |
| 40851 | CC: Set CC lane to 11/43 Expression 14-bit |  |  |  |  |
| 40852 | CC: Set CC lane to 12/44 Control 1 14-bit |  |  |  |  |
| 40853 | CC: Set CC lane to 13/45 Control 2 14-bit |  |  |  |  |
| 40854 | CC: Set CC lane to 14/46 14-bit |  |  |  |  |
| 40855 | CC: Set CC lane to 15/47 14-bit |  |  |  |  |
| 40856 | CC: Set CC lane to 16/48 GP Slider 1 14-bit |  |  |  |  |
| 40857 | CC: Set CC lane to 17/49 GP Slider 2 14-bit |  |  |  |  |
| 40858 | CC: Set CC lane to 18/50 GP Slider 3 14-bit |  |  |  |  |
| 40859 | CC: Set CC lane to 19/51 GP Slider 4 14-bit |  |  |  |  |
| 40860 | CC: Set CC lane to 20/52 14-bit |  |  |  |  |
| 40861 | CC: Set CC lane to 21/53 14-bit |  |  |  |  |
| 40862 | CC: Set CC lane to 22/54 14-bit |  |  |  |  |
| 40863 | CC: Set CC lane to 23/55 14-bit |  |  |  |  |
| 40864 | CC: Set CC lane to 24/56 14-bit |  |  |  |  |
| 40865 | CC: Set CC lane to 25/57 14-bit |  |  |  |  |
| 40866 | CC: Set CC lane to 26/58 14-bit |  |  |  |  |
| 40867 | CC: Set CC lane to 27/59 14-bit |  |  |  |  |
| 40868 | CC: Set CC lane to 28/60 14-bit |  |  |  |  |
| 40869 | CC: Set CC lane to 29/61 14-bit |  |  |  |  |
| 40870 | CC: Set CC lane to 30/62 14-bit |  |  |  |  |
| 40871 | CC: Set CC lane to 31/63 14-bit |  |  |  |  |
| 40872 | Navigate: Move edit cursor to start of selected events in active MIDI media item |  |  |  |  |
| 40873 | Navigate: Move edit cursor to end of selected events in active MIDI media item |  |  |  |  |
| 40874 | Options: Draw and edit CC events on all tracks |  |  |  |  |
| 40875 | Edit: Select all events in time selection (even if CC lane is hidden) |  |  |  |  |
| 40876 | Edit: Select all events in time selection (in all visible CC lanes) |  |  |  |  |
| 40877 | Edit: Select all notes starting in time selection |  |  |  |  |
| 40878 | Options: Edit CC events on all tracks |  |  |  |  |
| 40879 | Options: Show tooltips in MIDI track list |  |  |  |  |
| 40880 | Move cursor to start of time selection |  |  |  |  |
| 40881 | Move cursor to end of time selection |  |  |  |  |
| 40882 | Edit: Duplicate events | Ctrl+D |  |  |  |
| 40883 | Edit: Duplicate events within time selection |  |  |  |  |
| 40884 | Edit: Duplicate events one octave higher |  |  |  |  |
| 40885 | Edit: Duplicate events one octave lower |  |  |  |  |
| 40886 | Edit: Duplicate events within time selection, if any (smart duplicate) | Ctrl+Shift+D |  |  |  |
| 40887 | Edit: Duplicate events within time selection (do not trim notes) |  |  |  |  |
| 40888 | Edit: Duplicate events within time selection, if any (smart duplicate) (do not trim notes) |  |  |  |  |
| 40889 | Edit: Paste events into the active MIDI media item regardless of source MIDI media item |  |  |  |  |
| 40890 | Edit: Paste events preserving position in measure, into the active MIDI media item regardless of source MIDI media item |  |  |  |  |
| 40891 | Options: MIDI track list selection is linked to editability |  |  |  |  |
| 40892 | Options: MIDI track list selection is linked to visibility |  |  |  |  |
| 40893 | Options: Close MIDI editor when the active media item is deleted in the arrange view |  |  |  |  |
| 40901 | Options: Avoid setting MIDI items on other tracks editable |  |  |  |  |
| 40902 | Edit: Reverse selected events |  |  |  |  |
| 40903 | Options: Avoid setting MIDI items on non-playing track lanes visible |  |  |  |  |
| 40904 | Edit: Reverse selected events within time selection |  |  |  |  |
| 40905 | Edit: Invert (reverse vertically) all notes |  |  |  |  |
| 40906 | Edit: Invert (reverse vertically) selected notes |  |  |  |  |
| 40907 | Edit: Invert (reverse vertically) all note intervals |  |  |  |  |
| 40908 | Edit: Invert (reverse vertically) selected note intervals |  |  |  |  |
| 40909 | Edit: Invert voicing upwards for selected notes |  |  |  |  |
| 40910 | Edit: Invert voicing downwards for selected notes |  |  |  |  |
| 40911 | Edit: Invert voicing upwards for each selected chord |  |  |  |  |
| 40912 | Edit: Invert voicing downwards for each selected chord |  |  |  |  |
| 40913 | Filter: Toggle filter solo |  |  |  |  |
| 40914 | Filter: Invert filter |  |  |  |  |
| 40915 | Show menu of MIDI note/CC name files at mouse cursor |  |  |  |  |
| 40950 | Insert bank/program select event... |  |  |  |  |
| 40951 | Show project markers |  |  |  |  |
| 40952 | Show project regions |  |  |  |  |
| 40953 | Show tempo/time signature markers |  |  |  |  |
| 40954 | Mode: Notation | Alt+4 |  |  |  |
| 40955 | Options: Note name actions apply to the active channel only |  |  |  |  |
| 40956 | Options: Display note names and velocity only on the active media item |  |  |  |  |
| 40957 | Notation: Position dynamics below the staff by default |  |  |  |  |
| 40990 | CC: Set CC lane to 076 Sound Control 7 |  |  |  |  |
| 40991 | Toolbar: Open MIDI toolbar 5 |  |  |  |  |
| 40992 | Toolbar: Open MIDI toolbar 6 |  |  |  |  |
| 40993 | Toolbar: Open MIDI toolbar 7 |  |  |  |  |
| 40994 | Toolbar: Open MIDI toolbar 8 |  |  |  |  |
| 40995 | Toolbar: Open MIDI toolbar 5 at mouse cursor |  |  |  |  |
| 40996 | Toolbar: Open MIDI toolbar 6 at mouse cursor |  |  |  |  |
| 40997 | Toolbar: Open MIDI toolbar 7 at mouse cursor |  |  |  |  |
| 40998 | Toolbar: Open MIDI toolbar 8 at mouse cursor |  |  |  |  |
| 40999 | Toolbar: Switch to MIDI toolbar 5 |  |  |  |  |
| 41000 | Toolbar: Switch to MIDI toolbar 6 |  |  |  |  |
| 41001 | Toolbar: Switch to MIDI toolbar 7 |  |  |  |  |
| 41002 | Toolbar: Switch to MIDI toolbar 8 |  |  |  |  |
| 41003 | Grid: Set grid type to straight |  |  |  |  |
| 41004 | Grid: Set grid type to triplet |  |  |  |  |
| 41005 | Grid: Set grid type to dotted |  |  |  |  |
| 41006 | Grid: Set grid type to swing |  |  |  |  |
| 41007 | Grid: Adjust swing strength (MIDI CC/mousewheel) |  |  |  |  |
| 41008 | Grid: Set to 1/128 preserving grid type |  |  |  |  |
| 41009 | Grid: Set to 1/64 preserving grid type |  |  |  |  |
| 41010 | Grid: Set to 1/32 preserving grid type |  |  |  |  |
| 41011 | Grid: Set to 1/16 preserving grid type |  |  |  |  |
| 41012 | Grid: Set to 1/8 preserving grid type |  |  |  |  |
| 41013 | Grid: Set to 1/4 preserving grid type |  |  |  |  |
| 41014 | Grid: Set to 1/2 preserving grid type |  |  |  |  |
| 41015 | Grid: Set to 1 preserving grid type |  |  |  |  |
| 41016 | Grid: Set to 2 preserving grid type |  |  |  |  |
| 41017 | Grid: Set to 4 preserving grid type |  |  |  |  |
| 41018 | Grid: Set to 1/18 |  |  |  |  |
| 41019 | Grid: Set to 1/128 |  |  |  |  |
| 41020 | Grid: Set to 1/64 |  |  |  |  |
| 41021 | Grid: Set to 2/3 (whole note triplet) |  |  |  |  |
| 41022 | Grid: Use the same grid division in arrange view and MIDI editor |  |  |  |  |
| 41023 | Notation: Display all media item edges |  |  |  |  |
| 41024 | Notation: Display media item loop marks |  |  |  |  |
| 41025 | Options: Soft-snap notes to other notes |  |  |  |  |
| 41026 | Edit: Move notes up one semitone ignoring scale/key | Ctrl+Alt+NumPad 8, Ctrl+Alt+Shift+Up |  |  |  |
| 41027 | Edit: Move notes down one semitone ignoring scale/key | Ctrl+Alt+Shift+Down, Ctrl+Alt+NumPad 2 |  |  |  |
| 41028 | Notation: Set display quantization to 1/64 |  |  |  |  |
| 41029 | Notation: Set display quantization to 1/32 |  |  |  |  |
| 41030 | Notation: Set display quantization to 1/16 (default) |  |  |  |  |
| 41031 | Notation: Set display quantization to 1/8 |  |  |  |  |
| 41032 | Notation: Display accidentals as sharps in C major |  |  |  |  |
| 41033 | Notation: Display accidentals as flats in C major |  |  |  |  |
| 41034 | Notation: Notate as default |  |  |  |  |
| 41035 | Notation: Notate as natural |  |  |  |  |
| 41036 | Notation: Add grace note ornament |  |  |  |  |
| 41037 | Notation: Remove tuplet |  |  |  |  |
| 41038 | Notation: Create/edit tuplet... |  |  |  |  |
| 41039 | Notation: Default beaming for selected notes |  |  |  |  |
| 41040 | Notation: Do not beam selected notes |  |  |  |  |
| 41041 | Notation: Note stem direction up |  |  |  |  |
| 41042 | Notation: Note stem direction down |  |  |  |  |
| 41043 | Notation: Insert pppp dynamic |  |  |  |  |
| 41044 | Notation: Insert ffff dynamic |  |  |  |  |
| 41045 | Notation: Beam selected notes together |  |  |  |  |
| 41046 | Notation: Make phrase/slur |  |  |  |  |
| 41047 | Notation: Remove phrase/slur |  |  |  |  |
| 41048 | Notation: Select all notes in phrase/slur |  |  |  |  |
| 41049 | Notation: Set staff to first of pair |  |  |  |  |
| 41050 | Notation: Set staff to second of pair |  |  |  |  |
| 41051 | Notation: Delete note articulation |  |  |  |  |
| 41052 | Notation: Add accent articulation |  |  |  |  |
| 41053 | Notation: Add staccato articulation |  |  |  |  |
| 41054 | Notation: Add tenuto articulation |  |  |  |  |
| 41055 | Notation: Add staccatissimo articulation |  |  |  |  |
| 41056 | Notation: Add marcato articulation |  |  |  |  |
| 41057 | Notation: Add fermata articulation |  |  |  |  |
| 41058 | Notation: Set staff to default |  |  |  |  |
| 41059 | Notation: Bracket tracks by folder |  |  |  |  |
| 41060 | Notation: Display project tempo changes |  |  |  |  |
| 41061 | Notation: Default note stem direction |  |  |  |  |
| 41062 | Set length for next inserted note: 1/128 |  |  |  |  |
| 41063 | Set length for next inserted note: 1/128. |  |  |  |  |
| 41064 | Set length for next inserted note: 1/64 |  |  |  |  |
| 41065 | Set length for next inserted note: 1/64. |  |  |  |  |
| 41066 | Set length for next inserted note: 1/32T |  |  |  |  |
| 41067 | Set length for next inserted note: 1/32 |  |  |  |  |
| 41068 | Set length for next inserted note: 1/32. |  |  |  |  |
| 41069 | Set length for next inserted note: 1/16T |  |  |  |  |
| 41070 | Set length for next inserted note: 1/16 |  |  |  |  |
| 41071 | Set length for next inserted note: 1/16. |  |  |  |  |
| 41072 | Set length for next inserted note: 1/8T |  |  |  |  |
| 41073 | Set length for next inserted note: 1/8 |  |  |  |  |
| 41074 | Set length for next inserted note: 1/8. |  |  |  |  |
| 41075 | Set length for next inserted note: 1/4T |  |  |  |  |
| 41076 | Set length for next inserted note: 1/4 |  |  |  |  |
| 41077 | Set length for next inserted note: 1/4. |  |  |  |  |
| 41078 | Set length for next inserted note: 1/2T |  |  |  |  |
| 41079 | Set length for next inserted note: 1/2 |  |  |  |  |
| 41080 | Set length for next inserted note: 1/2. |  |  |  |  |
| 41081 | Set length for next inserted note: 1 |  |  |  |  |
| 41082 | Edit: Insert note at nearest C |  |  |  |  |
| 41083 | Edit: Insert note at nearest C#/Db |  |  |  |  |
| 41084 | Edit: Insert note at nearest D |  |  |  |  |
| 41085 | Edit: Insert note at nearest D#/Eb |  |  |  |  |
| 41086 | Edit: Insert note at nearest E |  |  |  |  |
| 41087 | Edit: Insert note at nearest F |  |  |  |  |
| 41088 | Edit: Insert note at nearest F#/Gb |  |  |  |  |
| 41089 | Edit: Insert note at nearest G |  |  |  |  |
| 41090 | Edit: Insert note at nearest G#/Ab |  |  |  |  |
| 41091 | Edit: Insert note at nearest A |  |  |  |  |
| 41092 | Edit: Insert note at nearest A#/Bb |  |  |  |  |
| 41093 | Edit: Insert note at nearest B |  |  |  |  |
| 41094 | Edit: Move pitch cursor to nearest C |  |  |  |  |
| 41095 | Edit: Move pitch cursor to nearest C#/Db |  |  |  |  |
| 41096 | Edit: Move pitch cursor to nearest D |  |  |  |  |
| 41097 | Edit: Move pitch cursor to nearest D#/Eb |  |  |  |  |
| 41098 | Edit: Move pitch cursor to nearest E |  |  |  |  |
| 41099 | Edit: Move pitch cursor to nearest F |  |  |  |  |
| 41100 | Edit: Move pitch cursor to nearest F#/Gb |  |  |  |  |
| 41102 | Edit: Move pitch cursor to nearest G#/Ab |  |  |  |  |
| 41103 | Edit: Move pitch cursor to nearest A |  |  |  |  |
| 41104 | Edit: Move pitch cursor to nearest A#/Bb |  |  |  |  |
| 41105 | Edit: Move pitch cursor to nearest B |  |  |  |  |
| 41106 | Notation: Set high voice |  |  |  |  |
| 41107 | Notation: Set low voice |  |  |  |  |
| 41110 | Notation: Set default voice |  |  |  |  |
| 41111 | Notation: Select all notes in high voice |  |  |  |  |
| 41112 | Notation: Select all notes in low voice |  |  |  |  |
| 41113 | Notation: Select all notes in default voice |  |  |  |  |
| 41114 | Color notes by voice |  |  |  |  |
| 41115 | Notation: Set tuplet note length to half |  |  |  |  |
| 41116 | Notation: Set tuplet note length to double |  |  |  |  |
| 41117 | Notation: Automatically detect triplets |  |  |  |  |
| 41118 | Notation: Insert crescendo dynamic |  |  |  |  |
| 41119 | Notation: Insert diminuendo dynamic |  |  |  |  |
| 41120 | Notation: Insert ppp dynamic |  |  |  |  |
| 41121 | Notation: Insert pp dynamic |  |  |  |  |
| 41122 | Notation: Insert p dynamic |  |  |  |  |
| 41123 | Notation: Insert mp dynamic |  |  |  |  |
| 41124 | Notation: Insert m dynamic |  |  |  |  |
| 41125 | Notation: Insert mf dynamic |  |  |  |  |
| 41126 | Notation: Insert f dynamic |  |  |  |  |
| 41127 | Notation: Insert ff dynamic |  |  |  |  |
| 41128 | Notation: Insert fff dynamic |  |  |  |  |
| 41129 | Notation: Insert text notation... |  |  |  |  |
| 41130 | Notation: Insert lyric |  |  |  |  |
| 41131 | Notation: Proportional (musical) note spacing |  |  |  |  |
| 41132 | Notation: Continuous view always, regardless of zoom level |  |  |  |  |
| 41133 | Notation: Notate as +1 octaves |  |  |  |  |
| 41134 | Notation: Notate as +3 octaves |  |  |  |  |
| 41135 | Notation: Notate as +2 octaves |  |  |  |  |
| 41136 | Notation: Remove octave notation |  |  |  |  |
| 41137 | Notation: Notate as -1 octaves |  |  |  |  |
| 41138 | Notation: Notate as -2 octaves |  |  |  |  |
| 41139 | Notation: Notate as -3 octaves |  |  |  |  |
| 41140 | Edit: Select all notes in measure |  |  |  |  |
| 41141 | Notation: Add trill ornament |  |  |  |  |
| 41142 | Notation: Add lower mordent ornament |  |  |  |  |
| 41143 | Notation: Add upper mordent ornament |  |  |  |  |
| 41144 | Notation: Delete note ornament |  |  |  |  |
| 41210 | Notation: Set minimum display quantization note length to 1/256 |  |  |  |  |
| 41211 | Notation: Set minimum display quantization note length to 1/128 |  |  |  |  |
| 41212 | Notation: Set minimum display quantization note length to 1/64 (default) |  |  |  |  |
| 41213 | Notation: Set minimum display quantization note length to 1/32 |  |  |  |  |
| 41214 | Notation: Set minimum display quantization note length to 1/16 |  |  |  |  |
| 41215 | Notation: Set minimum display quantization note length to 1/8 |  |  |  |  |
| 41281 | Notation: Identify chords on editor grid |  |  |  |  |
| 41282 | Notation: Add trill line ornament |  |  |  |  |
| 41283 | Notation: Slur |  |  |  |  |
| 41284 | Notation: Slide |  |  |  |  |
| 41285 | Notation: Bend |  |  |  |  |
| 41286 | Notation: Hammer/pull |  |  |  |  |
| 41287 | Notation: Add portato articulation |  |  |  |  |
| 41288 | Notation: Add vibrato ornament |  |  |  |  |
| 41289 | Notation: Add turn ornament |  |  |  |  |
| 41290 | Notation: Add open technique |  |  |  |  |
| 41291 | Notation: Add snap technique |  |  |  |  |
| 41292 | Notation: Add pluck technique |  |  |  |  |
| 41293 | Notation: Add up bow technique |  |  |  |  |
| 41294 | Notation: Add down bow technique |  |  |  |  |
| 41295 | Set length for next inserted note: grid |  |  |  |  |
| 41296 | Notation: Remove all chord notation |  |  |  |  |
| 41297 | Edit: Move pitch cursor to C60 |  |  |  |  |
| 41298 | Notation: Remove all notation for selected notes |  |  |  |  |
| 41300 | Options: Apply default CC shape to recorded events |  |  |  |  |
| 41613 | Notation: Unhide all notes |  |  |  |  |
| 41614 | Notation: Hide selected notes |  |  |  |  |
| 41615 | Notation: Transposing display also affects key signatures on the track |  |  |  |  |
| 41616 | Notation: Key signature changes affect all tracks |  |  |  |  |
| 41617 | Notation: Disable transposing display |  |  |  |  |
| 41618 | Edit: Set note length to 1/128 |  |  |  |  |
| 41619 | Edit: Set note length to 1/128. |  |  |  |  |
| 41620 | Edit: Set note length to 1/64 |  |  |  |  |
| 41621 | Edit: Set note length to 1/64. |  |  |  |  |
| 41622 | Edit: Set note length to 1/32T |  |  |  |  |
| 41623 | Edit: Set note length to 1/32 |  |  |  |  |
| 41624 | Edit: Set note length to 1/32. |  |  |  |  |
| 41625 | Edit: Set note length to 1/16T |  |  |  |  |
| 41626 | Edit: Set note length to 1/16 |  |  |  |  |
| 41627 | Edit: Set note length to 1/16. |  |  |  |  |
| 41628 | Edit: Set note length to 1/8T |  |  |  |  |
| 41629 | Edit: Set note length to 1/8 |  |  |  |  |
| 41630 | Edit: Set note length to 1/8. |  |  |  |  |
| 41631 | Edit: Set note length to 1/4T |  |  |  |  |
| 41632 | Edit: Set note length to 1/4 |  |  |  |  |
| 41633 | Edit: Set note length to 1/4. |  |  |  |  |
| 41634 | Edit: Set note length to 1/2T |  |  |  |  |
| 41635 | Edit: Set note length to 1/2 |  |  |  |  |
| 41636 | Edit: Set note length to 1/2. |  |  |  |  |
| 41637 | Edit: Set note length to 1 |  |  |  |  |
| 41703 | Set length for next inserted note: 1/128 preserving division type |  |  |  |  |
| 41704 | Set length for next inserted note: 1/64 preserving division type |  |  |  |  |
| 41705 | Set length for next inserted note: 1/32 preserving division type |  |  |  |  |
| 41706 | Set length for next inserted note: 1/16 preserving division type |  |  |  |  |
| 41707 | Set length for next inserted note: 1/8 preserving division type |  |  |  |  |
| 41708 | Set length for next inserted note: 1/4 preserving division type |  |  |  |  |
| 41709 | Set length for next inserted note: 1/2 preserving division type |  |  |  |  |
| 41710 | Set length for next inserted note: 1 preserving division type |  |  |  |  |
| 41711 | Set length for next inserted note: straight preserving division length |  |  |  |  |
| 41712 | Set length for next inserted note: dotted preserving division length |  |  |  |  |
| 41713 | Set length for next inserted note: triplet preserving division length |  |  |  |  |
| 41714 | Edit: Set note length to 1/128 using current note length division type |  |  |  |  |
| 41715 | Edit: Set note length to 1/64 using current note length division type |  |  |  |  |
| 41716 | Edit: Set note length to 1/32 using current note length division type |  |  |  |  |
| 41717 | Edit: Set note length to 1/16 using current note length division type |  |  |  |  |
| 41718 | Edit: Set note length to 1/8 using current note length division type |  |  |  |  |
| 41719 | Edit: Set note length to 1/4 using current note length division type |  |  |  |  |
| 41720 | Edit: Set note length to 1/2 using current note length division type |  |  |  |  |
| 41721 | Edit: Set note length to 1 using current note length division type |  |  |  |  |
| 41722 | Notation: Automatically voice overlapping notes |  |  |  |  |
| 41723 | Edit: Select all notes starting in measure |  |  |  |  |
| 41724 | Notation: Add tremolo ornament |  |  |  |  |
| 41725 | Insert note: 1/128 using current note length division type |  |  |  |  |
| 41726 | Insert note: 1/64 using current note length division type |  |  |  |  |
| 41727 | Insert note: 1/32 using current note length division type |  |  |  |  |
| 41728 | Insert note: 1/16 using current note length division type |  |  |  |  |
| 41729 | Insert note: 1/8 using current note length division type |  |  |  |  |
| 41730 | Insert note: 1/4 using current note length division type |  |  |  |  |
| 41731 | Insert note: 1/2 using current note length division type |  |  |  |  |
| 41732 | Insert note: 1 using current note length division type |  |  |  |  |
| 41733 | Notation: When transposing display, show transposed semitones below key signatures |  |  |  |  |
| 41734 | Notation: Select all notes in staff and item under mouse cursor |  |  |  |  |
| 41735 | Edit: Select all CC events under selected notes |  |  |  |  |
| 41736 | Cursor: Advance 1/128 using current note length division type |  |  |  |  |
| 41737 | Cursor: Advance 1/64 using current note length division type |  |  |  |  |
| 41738 | Cursor: Advance 1/32 using current note length division type |  |  |  |  |
| 41739 | Cursor: Advance 1/16 using current note length division type |  |  |  |  |
| 41740 | Cursor: Advance 1/8 using current note length division type |  |  |  |  |
| 41741 | Cursor: Advance 1/4 using current note length division type |  |  |  |  |
| 41742 | Cursor: Advance 1/2 using current note length division type |  |  |  |  |
| 41743 | Cursor: Advance 1 using current note length division type |  |  |  |  |
| 41744 | Notation: Color note heads |  |  |  |  |
| 41745 | Notation: Adjust display quantization... |  |  |  |  |
| 41746 | Edit: Select all notes at pitch cursor |  |  |  |  |
| 41747 | File/Notation: Export (PDF, MusicXML)... |  |  |  |  |
| 41748 | Notation: Minimize ties for all notes by default |  |  |  |  |
| 41749 | Notation: Toggle minimize ties for selected notes |  |  |  |  |
| 41750 | Notation: Notate as flat |  |  |  |  |
| 41751 | Notation: Notate as sharp |  |  |  |  |
| 41752 | Notation: Notate as double-flat |  |  |  |  |
| 41753 | Notation: Notate as double-sharp |  |  |  |  |
| 41754 | Notation: Display pedal events |  |  |  |  |
| 41755 | Notation: Engage/Re-engage pedal |  |  |  |  |
| 41756 | Notation: Release pedal |  |  |  |  |
| 41757 | Notation: Minimize ties for selected notes if possible |  |  |  |  |
| 41758 | Notation: Do not minimize ties for selected notes |  |  |  |  |
| 41759 | Notation: Clear display offset |  |  |  |  |
| 41760 | Notation: Nudge position display offset left |  |  |  |  |
| 41761 | Notation: Nudge position display offset right |  |  |  |  |
| 41762 | Notation: Nudge length display offset left |  |  |  |  |
| 41763 | Notation: Nudge length display offset right |  |  |  |  |
| 41764 | Select next note with higher pitch |  |  |  |  |
| 41765 | Select next note with lower pitch |  |  |  |  |
| 41766 | Add next note with higher pitch to selection |  |  |  |  |
| 41767 | Add next note with lower pitch to selection |  |  |  |  |
| 41768 | Quantize note positions to last quantize dialog settings |  |  |  |  |
| 41769 | Quantize note positions to 1/64 |  |  |  |  |
| 41770 | Quantize note positions to 1/32 |  |  |  |  |
| 41771 | Quantize note positions to 1/16 |  |  |  |  |
| 41772 | Quantize note positions to 1/8 |  |  |  |  |
| 41773 | Quantize note positions to 1/4 |  |  |  |  |
| 41774 | Options: All media items are editable in notation view |  |  |  |  |
| 41775 | Notation: Double dot note if possible |  |  |  |  |
| 41776 | Notation: Automatically double dot notes |  |  |  |  |
| 41777 | Notation: Triple dot note if possible |  |  |  |  |
| 41778 | Notation: Automatically triple dot notes |  |  |  |  |
| 41779 | Notation: Do not double or triple dot note |  |  |  |  |
| 41780 | Notation: Add text ornament... |  |  |  |  |
| 41781 | Options: Edit CC/velocity only when mouse is near event |  |  |  |  |
| 41988 | Notation: Delete |  |  |  |  |
| 41992 | Chase MIDI note-on/CC/PC/pitch in project playback |  |  |  |  |
| 41993 | Notation: Create custom track notation... |  |  |  |  |
| 41994 | Notation: Create custom note notation... |  |  |  |  |
| 41995 | Save CC/velocity lane preset... |  |  |  |  |
| 41996 | Load CC/velocity lane preset... |  |  |  |  |
| 41997 | Add CC/velocity lane preset... |  |  |  |  |
| 41998 | Select all notes at mouse time position |  |  |  |  |
| 42000 | Load CC/velocity lane preset 1 |  |  |  |  |
| 42001 | Load CC/velocity lane preset 2 |  |  |  |  |
| 42002 | Load CC/velocity lane preset 3 |  |  |  |  |
| 42003 | Load CC/velocity lane preset 4 |  |  |  |  |
| 42004 | Load CC/velocity lane preset 5 |  |  |  |  |
| 42005 | Load CC/velocity lane preset 6 |  |  |  |  |
| 42006 | Load CC/velocity lane preset 7 |  |  |  |  |
| 42007 | Load CC/velocity lane preset 8 |  |  |  |  |
| 42008 | Load CC/velocity lane preset 9 |  |  |  |  |
| 42009 | Load CC/velocity lane preset 10 |  |  |  |  |
| 42070 | Import track lyrics... |  |  |  |  |
| 42071 | Export track lyrics... |  |  |  |  |
| 42072 | Navigate: Select previous note with the same channel |  |  |  |  |
| 42073 | Navigate: Select next note with the same channel |  |  |  |  |
| 42074 | Navigate: Select previous note on the same staff (notation view) |  |  |  |  |
| 42075 | Navigate: Select next note on the same staff (notation view) |  |  |  |  |
| 42076 | Navigate: Select previous note with the same voice (notation view) |  |  |  |  |
| 42077 | Navigate: Select next note with the same voice (notation view) |  |  |  |  |
| 42078 | Navigate: Select previous note on the same staff with the same voice (notation view) |  |  |  |  |
| 42079 | Navigate: Select next note on the same staff with the same voice (notation view) |  |  |  |  |
| 42080 | Set CC shape to linear |  |  |  |  |
| 42081 | Set CC shape to square |  |  |  |  |
| 42082 | Set CC shape to slow start/end |  |  |  |  |
| 42083 | Set CC shape to fast start |  |  |  |  |
| 42084 | Set CC shape to fast end |  |  |  |  |
| 42085 | Set CC shape to bezier |  |  |  |  |
| 42086 | Set default CC shape to linear |  |  |  |  |
| 42087 | Set default CC shape to square |  |  |  |  |
| 42088 | Set default CC shape to slow start/end |  |  |  |  |
| 42089 | Set default CC shape to fast start |  |  |  |  |
| 42090 | Set default CC shape to fast end |  |  |  |  |
| 42091 | Set default CC shape to bezier |  |  |  |  |
| 42092 | Options: Bank/program change events follow note selection when CC selection follows note selection |  |  |  |  |
| 42093 | Options: Reduce CC events while drawing |  |  |  |  |
| 42094 | Apply LFO to last touched CC lane... |  |  |  |  |
| 42095 | Use theme color for selected note body when coloring by track or media item |  |  |  |  |
| 42096 | Use theme color for selected note border when coloring by track or media item |  |  |  |  |
| 42097 | Use theme color for unselected note body when coloring by track or media item |  |  |  |  |
| 42098 | Use theme color for unselected note border when coloring by track or media item |  |  |  |  |
| 42099 | Options: Prevent mouse edits of single CC events from moving past other CC events |  |  |  |  |
| 42100 | Options: Allow CC shape in bank, LSB lanes (CC0, CC32-CC63) |  |  |  |  |
| 42101 | View: Show notation text on notes |  |  |  |  |
| 42102 | Reload track support data (bank/program files, notation, etc) |  |  |  |  |
| 42173 | Notation: Delete note text or custom ornament |  |  |  |  |
| 42430 | Options: Make secondary items editable by default |  |  |  |  |
| 42431 | Load .ReaScale file... |  |  |  |  |
| 42432 | Unload .ReaScale file |  |  |  |  |
| 42433 | Options: Active MIDI item follows track selection changes in arrange view |  |  |  |  |
| 42434 | CC lane: Reset zoom/scroll |  |  |  |  |
| 42435 | CC lane: Zoom in |  |  |  |  |
| 42436 | CC lane: Zoom out |  |  |  |  |
| 42437 | CC lane: Scroll up |  |  |  |  |
| 42438 | CC lane: Scroll down |  |  |  |  |
| 42439 | Options: Allow CC shape in sustain lane (CC64) |  |  |  |  |
| 42440 | Toolbar: Open MIDI toolbar 9 |  |  |  |  |
| 42441 | Toolbar: Open MIDI toolbar 10 |  |  |  |  |
| 42442 | Toolbar: Open MIDI toolbar 11 |  |  |  |  |
| 42443 | Toolbar: Open MIDI toolbar 12 |  |  |  |  |
| 42444 | Toolbar: Open MIDI toolbar 13 |  |  |  |  |
| 42445 | Toolbar: Open MIDI toolbar 14 |  |  |  |  |
| 42446 | Toolbar: Open MIDI toolbar 15 |  |  |  |  |
| 42447 | Toolbar: Open MIDI toolbar 16 |  |  |  |  |
| 42448 | Toolbar: Open MIDI toolbar 9 at mouse cursor |  |  |  |  |
| 42449 | Toolbar: Open MIDI toolbar 10 at mouse cursor |  |  |  |  |
| 42450 | Toolbar: Open MIDI toolbar 11 at mouse cursor |  |  |  |  |
| 42451 | Toolbar: Open MIDI toolbar 12 at mouse cursor |  |  |  |  |
| 42452 | Toolbar: Open MIDI toolbar 13 at mouse cursor |  |  |  |  |
| 42453 | Toolbar: Open MIDI toolbar 14 at mouse cursor |  |  |  |  |
| 42454 | Toolbar: Open MIDI toolbar 15 at mouse cursor |  |  |  |  |
| 42455 | Toolbar: Open MIDI toolbar 16 at mouse cursor |  |  |  |  |
| 42456 | Toolbar: Switch to MIDI toolbar 9 |  |  |  |  |
| 42457 | Toolbar: Switch to MIDI toolbar 10 |  |  |  |  |
| 42458 | Toolbar: Switch to MIDI toolbar 11 |  |  |  |  |
| 42459 | Toolbar: Switch to MIDI toolbar 12 |  |  |  |  |
| 42460 | Toolbar: Switch to MIDI toolbar 13 |  |  |  |  |
| 42461 | Toolbar: Switch to MIDI toolbar 14 |  |  |  |  |
| 42462 | Toolbar: Switch to MIDI toolbar 15 |  |  |  |  |
| 42463 | Toolbar: Switch to MIDI toolbar 16 |  |  |  |  |
| 42464 | Set pitchwheel lane semitone snap (if pitchwheel range has been defined) |  |  |  |  |
| 42465 | Set pitchwheel lane semitone range |  |  |  |  |
| 42466 | Options: Selecting a single note sets the channel for new events |  |  |  |  |
| 42467 | Navigate: Move edit cursor to left edge of visible piano roll |  |  |  |  |
| 42468 | Options: Do not show CC events that are in non-editable contexts |  |  |  |  |
| 42469 | Edit: Insert CC event at edit cursor in current lane |  |  |  |  |
| 42470 | Grid: Set to measure |  |  |  |  |
| 42471 | Toggle snap to key signature |  |  |  |  |
| 42472 | Options: only show CCs on channels of selected notes (MPE mode) |  |  |  |  |
| 42473 | Options: Snap to visible grid |  |  |  |  |
| 42474 | Edit: Move pitch cursor to nearest G |  |  |  |  |
| 42475 | Options: Do not show CC events that are in secondary contexts |  |  |  |  |
| 42476 | Options: Draw CC events as gray |  |  |  |  |
| 43433 | Toolbar: show MIDI toolbar 1 as menu |  |  |  |  |
| 43434 | Toolbar: show MIDI toolbar 2 as menu |  |  |  |  |
| 43435 | Toolbar: show MIDI toolbar 3 as menu |  |  |  |  |
| 43436 | Toolbar: show MIDI toolbar 4 as menu |  |  |  |  |
| 43437 | Toolbar: show MIDI toolbar 5 as menu |  |  |  |  |
| 43438 | Toolbar: show MIDI toolbar 6 as menu |  |  |  |  |
| 43439 | Toolbar: show MIDI toolbar 7 as menu |  |  |  |  |
| 43440 | Toolbar: show MIDI toolbar 8 as menu |  |  |  |  |
| 43441 | Toolbar: show MIDI toolbar 9 as menu |  |  |  |  |
| 43442 | Toolbar: show MIDI toolbar 10 as menu |  |  |  |  |
| 43443 | Toolbar: show MIDI toolbar 11 as menu |  |  |  |  |
| 43444 | Toolbar: show MIDI toolbar 12 as menu |  |  |  |  |
| 43445 | Toolbar: show MIDI toolbar 13 as menu |  |  |  |  |
| 43446 | Toolbar: show MIDI toolbar 14 as menu |  |  |  |  |
| 43447 | Toolbar: show MIDI toolbar 15 as menu |  |  |  |  |
| 43448 | Toolbar: show MIDI toolbar 16 as menu |  |  |  |  |
| 43449 | Save default CC lanes (and disable auto-save default CC lanes) |  |  |  |  |
| 43450 | Auto-save default CC lanes on window close |  |  |  |  |
| 43451 | Save default configuration (and disable auto-save default configuration) |  |  |  |  |
| 43452 | Auto-save default configuration when changing options |  |  |  |  |
| 43454 | Edit: Lengthen notes to grid |  |  |  |  |
| 43455 | Edit: Shorten notes to grid |  |  |  |  |
| 43456 | Edit: Move notes left to grid |  |  |  |  |
| 43457 | Edit: Move notes right to grid |  |  |  |  |
| 43458 | Shrink item to last event |  |  |  |  |
| 43459 | Edit: Move CC events left to grid |  |  |  |  |
| 43460 | Edit: Move CC events right to grid |  |  |  |  |
| 43500 | Key snap root note: C |  |  |  |  |
| 43501 | Key snap root note: C# |  |  |  |  |
| 43502 | Key snap root note: Db |  |  |  |  |
| 43503 | Key snap root note: D |  |  |  |  |
| 43504 | Key snap root note: D# |  |  |  |  |
| 43505 | Key snap root note: Eb |  |  |  |  |
| 43506 | Key snap root note: E |  |  |  |  |
| 43507 | Key snap root note: F |  |  |  |  |
| 43508 | Key snap root note: F# |  |  |  |  |
| 43509 | Key snap root note: Gb |  |  |  |  |
| 43510 | Key snap root note: G |  |  |  |  |
| 43511 | Key snap root note: G# |  |  |  |  |
| 43512 | Key snap root note: Ab |  |  |  |  |
| 43513 | Key snap root note: A |  |  |  |  |
| 43514 | Key snap root note: A# |  |  |  |  |
| 43515 | Key snap root note: Bb |  |  |  |  |
| 43516 | Key snap root note: B |  |  |  |  |
| 43517 | Key snap root note: Cb |  |  |  |  |
| RS7d3c_1ee9bb229dabffe151848d7efa3c10f748e1a1cf | Script: lyrics.lua |  |  |  |  |
| 65535 | No-op (no action) |  |  |  |  |

## MIDI Editor: added by my installation

From SWS, my scripts and plug-ins. They do not exist in REAPER alone.

| ID | Action | Mine | My state |
|---|---|---|---|
| `_FNG_ME_SELECT_MUTED` | SWS/FNG: Select muted MIDI notes |  |  |
| `_FNG_ME_SELECT_NOTES_NEAR_EDIT_CURSOR` | SWS/FNG: Select notes nearest edit cursor |  |  |
| `_FNG_ME_APPLY_MIDI_GROOVE_16` | SWS/FNG: Apply groove to selected MIDI notes (within 16th) |  |  |
| `_FNG_ME_APPLY_MIDI_GROOVE_32` | SWS/FNG: Apply groove to selected MIDI notes (within 32nd) |  |  |
| `_FNG_ME_CYCLE_CC_LANE` | SWS/FNG: Cycle through CC lanes |  |  |
| `_FNG_ME_CYCLE_CC_LANE_KEEP_HEIGHT` | SWS/FNG: Cycle through CC lanes (keep lane heights constant) |  |  |
| `_FNG_ME_SHOW_USED_CC_LANES` | SWS/FNG: Show only used CC lanes |  |  |
| `_FNG_ME_HIDE_UNUSED_CC_LANES` | SWS/FNG: Hide unused CC lanes |  |  |
| `_FNG_ME_TOP_CC_LANE` | SWS/FNG: Show only top CC lane |  |  |
| `_BR_ME_CONTEXTUAL_TOOLBAR_01` | SWS/BR: Open/close contextual toolbar under mouse cursor, preset 1 |  |  |
| `_BR_ME_CONTEXTUAL_TOOLBAR_02` | SWS/BR: Open/close contextual toolbar under mouse cursor, preset 2 |  |  |
| `_BR_ME_CONTEXTUAL_TOOLBAR_03` | SWS/BR: Open/close contextual toolbar under mouse cursor, preset 3 |  |  |
| `_BR_ME_CONTEXTUAL_TOOLBAR_04` | SWS/BR: Open/close contextual toolbar under mouse cursor, preset 4 |  |  |
| `_BR_ME_CONTEXTUAL_TOOLBAR_05` | SWS/BR: Open/close contextual toolbar under mouse cursor, preset 5 |  |  |
| `_BR_ME_CONTEXTUAL_TOOLBAR_06` | SWS/BR: Open/close contextual toolbar under mouse cursor, preset 6 |  |  |
| `_BR_ME_CONTEXTUAL_TOOLBAR_07` | SWS/BR: Open/close contextual toolbar under mouse cursor, preset 7 |  |  |
| `_BR_ME_CONTEXTUAL_TOOLBAR_08` | SWS/BR: Open/close contextual toolbar under mouse cursor, preset 8 |  |  |
| `_BR_ME_EXC_CONTEXTUAL_TOOLBAR_01` | SWS/BR: Exclusive toggle contextual toolbar under mouse cursor, preset 1 |  |  |
| `_BR_ME_EXC_CONTEXTUAL_TOOLBAR_02` | SWS/BR: Exclusive toggle contextual toolbar under mouse cursor, preset 2 |  |  |
| `_BR_ME_EXC_CONTEXTUAL_TOOLBAR_03` | SWS/BR: Exclusive toggle contextual toolbar under mouse cursor, preset 3 |  |  |
| `_BR_ME_EXC_CONTEXTUAL_TOOLBAR_04` | SWS/BR: Exclusive toggle contextual toolbar under mouse cursor, preset 4 |  |  |
| `_BR_ME_EXC_CONTEXTUAL_TOOLBAR_05` | SWS/BR: Exclusive toggle contextual toolbar under mouse cursor, preset 5 |  |  |
| `_BR_ME_EXC_CONTEXTUAL_TOOLBAR_06` | SWS/BR: Exclusive toggle contextual toolbar under mouse cursor, preset 6 |  |  |
| `_BR_ME_EXC_CONTEXTUAL_TOOLBAR_07` | SWS/BR: Exclusive toggle contextual toolbar under mouse cursor, preset 7 |  |  |
| `_BR_ME_EXC_CONTEXTUAL_TOOLBAR_08` | SWS/BR: Exclusive toggle contextual toolbar under mouse cursor, preset 8 |  |  |
| `_BR_ME_STOP_PREV_ACT_ITEM` | SWS/BR: Stop media item preview |  |  |
| `_BR_ME_PREV_ACT_ITEM` | SWS/BR: Preview active media item through track |  |  |
| `_BR_ME_PREV_ACT_ITEM_POS` | SWS/BR: Preview active media item through track (start from mouse position) |  |  |
| `_BR_ME_PREV_ACT_ITEM_SYNC` | SWS/BR: Preview active media item through track (sync with next measure) |  |  |
| `_BR_ME_PREV_ACT_ITEM_PAUSE` | SWS/BR: Preview active media item through track and pause during preview |  |  |
| `_BR_ME_PREV_ACT_ITEM_PAUSE_POS` | SWS/BR: Preview active media item through track and pause during preview (start from mouse position) |  |  |
| `_BR_ME_PREV_ACT_ITEM_NOTES` | SWS/BR: Preview active media item (selected notes only) through track |  |  |
| `_BR_ME_PREV_ACT_ITEM_NOTES_POS` | SWS/BR: Preview active media item (selected notes only) through track (start from mouse position) |  |  |
| `_BR_ME_PREV_ACT_ITEM_NOTES_SYNC` | SWS/BR: Preview active media item (selected notes only) through track (sync with next measure) |  |  |
| `_BR_ME_PREV_ACT_ITEM_NOTES_PAUSE` | SWS/BR: Preview active media item (selected notes only) through track and pause during preview |  |  |
| `_BR_ME_PREV_ACT_ITEM_NOTES_PAUSE_POS` | SWS/BR: Preview active media item (selected notes only) through track and pause during preview (start from mouse position) |  |  |
| `_BR_ME_TPREV_ACT_ITEM` | SWS/BR: Toggle preview active media item through track |  |  |
| `_BR_ME_TPREV_ACT_ITEM_POS` | SWS/BR: Toggle preview active media item through track (start from mouse position) |  |  |
| `_BR_ME_TPREV_ACT_ITEM_SYNC` | SWS/BR: Toggle preview active media item through track (sync with next measure) |  |  |
| `_BR_ME_TPREV_ACT_ITEM_PAUSE` | SWS/BR: Toggle preview active media item through track and pause during preview |  |  |
| `_BR_ME_TPREV_ACT_ITEM_PAUSE_POS` | SWS/BR: Toggle preview active media item through track and pause during preview (start from mouse position) |  |  |
| `_BR_ME_TPREV_ACT_ITEM_NOTES` | SWS/BR: Toggle preview active media item (selected notes only) through track |  |  |
| `_BR_ME_TPREV_ACT_ITEM_NOTES_POS` | SWS/BR: Toggle preview active media item (selected notes only) through track (start from mouse position) |  |  |
| `_BR_ME_TPREV_ACT_ITEM_NOTES_SYNC` | SWS/BR: Toggle preview active media item (selected notes only) through track (sync with next measure) |  |  |
| `_BR_ME_TPREV_ACT_ITEM_NOTES_PAUSE` | SWS/BR: Toggle preview active media item (selected notes only) through track and pause during preview |  |  |
| `_BR_ME_TPREV_ACT_ITEM_NOTES_PAUSE_POS` | SWS/BR: Toggle preview active media item (selected notes only) through track and pause during preview (start from mouse position) |  |  |
| `_BR_ME_TOGGLE_PLAY_MOUSE` | SWS/BR: Toggle play from mouse cursor position |  |  |
| `_BR_ME_TOGGLE_PLAY_MOUSE_SOLO_TRACK` | SWS/BR: Toggle play from mouse cursor position and solo active item's track for the duration |  |  |
| `_BR_ME_TOGGLE_PLAY_MOUSE_SOLO_ITEM` | SWS/BR: Toggle play from mouse cursor position and solo active item for the duration |  |  |
| `_BR_ME_TOGGLE_PLAY_EDIT_SOLO_TRACK` | SWS/BR: Toggle play from edit cursor position and solo active item's track for the duration |  |  |
| `_BR_ME_TOGGLE_PLAY_EDIT_SOLO_ITEM` | SWS/BR: Toggle play from edit cursor position and solo active item for the duration |  |  |
| `_BR_ME_PLAY_MOUSECURSOR` | SWS/BR: Play from mouse cursor position |  |  |
| `_BR_ME_PLAY_PAUSE_MOUSECURSOR` | SWS/BR: Play/pause from mouse cursor position |  |  |
| `_BR_ME_PLAY_STOP_MOUSECURSOR` | SWS/BR: Play/stop from mouse cursor position |  |  |
| `_BR_ME_INSERT_CC_EDIT_CURSOR_MOUSE_LANE` | SWS/BR: Insert CC event at edit cursor in lane under mouse cursor |  |  |
| `_BR_ME_SHOW_USED_CC_14_BIT` | SWS/BR: Show only used CC lanes (detect 14-bit) |  |  |
| `_BR_ME_SHOW_USED_AND_SELECTED_CC_14_BIT` | SWS/BR: Show only used CC lanes with selected events (detect 14-bit) |  |  |
| `_BR_ME_CREATE_CC_LAST_CLICKED` | SWS/BR: Create CC lane and make it last clicked |  |  |
| `_BR_ME_MOVE_CC_LAST_CLICKED_UP` | SWS/BR: Move last clicked CC lane up |  |  |
| `_BR_ME_MOVE_CC_LAST_CLICKED_UP_CONST` | SWS/BR: Move last clicked CC lane up (keep lane height constant) |  |  |
| `_BR_ME_MOVE_CC_LAST_CLICKED_DOWN` | SWS/BR: Move last clicked CC lane down |  |  |
| `_BR_ME_MOVE_CC_LAST_CLICKED_DOWN_CONST` | SWS/BR: Move last clicked CC lane down (keep lane height constant) |  |  |
| `_BR_ME_MOVE_WINDOW_TO_MOUSE_H_L_V_B` | SWS/BR: Move active floating window to mouse cursor (horizontal: left, vertical: bottom) |  |  |
| `_BR_ME_MOVE_WINDOW_TO_MOUSE_H_L_V_M` | SWS/BR: Move active floating window to mouse cursor (horizontal: left, vertical: middle) |  |  |
| `_BR_ME_MOVE_WINDOW_TO_MOUSE_H_L_V_T` | SWS/BR: Move active floating window to mouse cursor (horizontal: left, vertical: top) |  |  |
| `_BR_ME_MOVE_WINDOW_TO_MOUSE_H_M_V_B` | SWS/BR: Move active floating window to mouse cursor (horizontal: middle, vertical: bottom) |  |  |
| `_BR_ME_MOVE_WINDOW_TO_MOUSE_H_M_V_M` | SWS/BR: Move active floating window to mouse cursor (horizontal: middle, vertical: middle) |  |  |
| `_BR_ME_MOVE_WINDOW_TO_MOUSE_H_M_V_T` | SWS/BR: Move active floating window to mouse cursor (horizontal: middle, vertical: top) |  |  |
| `_BR_ME_MOVE_WINDOW_TO_MOUSE_H_R_V_B` | SWS/BR: Move active floating window to mouse cursor (horizontal: right, vertical: bottom) |  |  |
| `_BR_ME_MOVE_WINDOW_TO_MOUSE_H_R_V_M` | SWS/BR: Move active floating window to mouse cursor (horizontal: right, vertical: middle) |  |  |
| `_BR_ME_MOVE_WINDOW_TO_MOUSE_H_R_V_T` | SWS/BR: Move active floating window to mouse cursor (horizontal: right, vertical: top) |  |  |
| `_BR_ME_SET_CC_LANES_HEIGHT_0` | SWS/BR: Set all CC lanes' height to 0 pixel |  |  |
| `_BR_ME_SET_CC_LANES_HEIGHT_10` | SWS/BR: Set all CC lanes' height to 010 pixel |  |  |
| `_BR_ME_SET_CC_LANES_HEIGHT_20` | SWS/BR: Set all CC lanes' height to 020 pixel |  |  |
| `_BR_ME_SET_CC_LANES_HEIGHT_30` | SWS/BR: Set all CC lanes' height to 030 pixel |  |  |
| `_BR_ME_SET_CC_LANES_HEIGHT_40` | SWS/BR: Set all CC lanes' height to 040 pixel |  |  |
| `_BR_ME_SET_CC_LANES_HEIGHT_50` | SWS/BR: Set all CC lanes' height to 050 pixel |  |  |
| `_BR_ME_SET_CC_LANES_HEIGHT_60` | SWS/BR: Set all CC lanes' height to 060 pixel |  |  |
| `_BR_ME_SET_CC_LANES_HEIGHT_70` | SWS/BR: Set all CC lanes' height to 070 pixel |  |  |
| `_BR_ME_SET_CC_LANES_HEIGHT_80` | SWS/BR: Set all CC lanes' height to 080 pixel |  |  |
| `_BR_ME_SET_CC_LANES_HEIGHT_90` | SWS/BR: Set all CC lanes' height to 090 pixel |  |  |
| `_BR_ME_SET_CC_LANES_HEIGHT_100` | SWS/BR: Set all CC lanes' height to 100 pixel |  |  |
| `_BR_ME_SET_CC_LANES_HEIGHT_110` | SWS/BR: Set all CC lanes' height to 110 pixel |  |  |
| `_BR_ME_SET_CC_LANES_HEIGHT_120` | SWS/BR: Set all CC lanes' height to 120 pixel |  |  |
| `_BR_ME_SET_CC_LANES_HEIGHT_130` | SWS/BR: Set all CC lanes' height to 130 pixel |  |  |
| `_BR_ME_SET_CC_LANES_HEIGHT_140` | SWS/BR: Set all CC lanes' height to 140 pixel |  |  |
| `_BR_ME_SET_CC_LANES_HEIGHT_150` | SWS/BR: Set all CC lanes' height to 150 pixel |  |  |
| `_BR_ME_SET_CC_LANES_HEIGHT_160` | SWS/BR: Set all CC lanes' height to 160 pixel |  |  |
| `_BR_ME_SET_CC_LANES_HEIGHT_170` | SWS/BR: Set all CC lanes' height to 170 pixel |  |  |
| `_BR_ME_SET_CC_LANES_HEIGHT_180` | SWS/BR: Set all CC lanes' height to 180 pixel |  |  |
| `_BR_ME_SET_CC_LANES_HEIGHT_190` | SWS/BR: Set all CC lanes' height to 190 pixel |  |  |
| `_BR_ME_SET_CC_LANES_HEIGHT_200` | SWS/BR: Set all CC lanes' height to 200 pixel |  |  |
| `_BR_ME_INC_CC_LANES_HEIGHT_1` | SWS/BR: Increase all CC lanes' height by 001 pixel |  |  |
| `_BR_ME_INC_CC_LANES_HEIGHT_2` | SWS/BR: Increase all CC lanes' height by 002 pixel |  |  |
| `_BR_ME_INC_CC_LANES_HEIGHT_3` | SWS/BR: Increase all CC lanes' height by 003 pixel |  |  |
| `_BR_ME_INC_CC_LANES_HEIGHT_4` | SWS/BR: Increase all CC lanes' height by 004 pixel |  |  |
| `_BR_ME_INC_CC_LANES_HEIGHT_5` | SWS/BR: Increase all CC lanes' height by 005 pixel |  |  |
| `_BR_ME_INC_CC_LANES_HEIGHT_10` | SWS/BR: Increase all CC lanes' height by 010 pixel |  |  |
| `_BR_ME_INC_CC_LANES_HEIGHT_20` | SWS/BR: Increase all CC lanes' height by 020 pixel |  |  |
| `_BR_ME_INC_CC_LANES_HEIGHT_30` | SWS/BR: Increase all CC lanes' height by 030 pixel |  |  |
| `_BR_ME_INC_CC_LANES_HEIGHT_40` | SWS/BR: Increase all CC lanes' height by 040 pixel |  |  |
| `_BR_ME_INC_CC_LANES_HEIGHT_50` | SWS/BR: Increase all CC lanes' height by 050 pixel |  |  |
| `_BR_ME_INC_CC_LANES_HEIGHT_100` | SWS/BR: Increase all CC lanes' height by 100 pixel |  |  |
| `_BR_ME_DEC_CC_LANES_HEIGHT_1` | SWS/BR: Decrease all CC lanes' height by 001 pixel |  |  |
| `_BR_ME_DEC_CC_LANES_HEIGHT_2` | SWS/BR: Decrease all CC lanes' height by 002 pixel |  |  |
| `_BR_ME_DEC_CC_LANES_HEIGHT_3` | SWS/BR: Decrease all CC lanes' height by 003 pixel |  |  |
| `_BR_ME_DEC_CC_LANES_HEIGHT_4` | SWS/BR: Decrease all CC lanes' height by 004 pixel |  |  |
| `_BR_ME_DEC_CC_LANES_HEIGHT_5` | SWS/BR: Decrease all CC lanes' height by 005 pixel |  |  |
| `_BR_ME_DEC_CC_LANES_HEIGHT_10` | SWS/BR: Decrease all CC lanes' height by 010 pixel |  |  |
| `_BR_ME_DEC_CC_LANES_HEIGHT_20` | SWS/BR: Decrease all CC lanes' height by 020 pixel |  |  |
| `_BR_ME_DEC_CC_LANES_HEIGHT_30` | SWS/BR: Decrease all CC lanes' height by 030 pixel |  |  |
| `_BR_ME_DEC_CC_LANES_HEIGHT_40` | SWS/BR: Decrease all CC lanes' height by 040 pixel |  |  |
| `_BR_ME_DEC_CC_LANES_HEIGHT_50` | SWS/BR: Decrease all CC lanes' height by 050 pixel |  |  |
| `_BR_ME_DEC_CC_LANES_HEIGHT_100` | SWS/BR: Decrease all CC lanes' height by 100 pixel |  |  |
| `_BR_ME_HIDE_LAST_CLICKED_LANE` | SWS/BR: Hide last clicked CC lane |  |  |
| `_BR_ME_HIDE_ALL_NO_LAST_CLICKED` | SWS/BR: Hide all CC lanes except last clicked lane |  |  |
| `_BR_ME_TOGGLE_HIDE_ALL_NO_LAST_CLICKED` | SWS/BR: Toggle hide all CC lanes except last clicked lane |  |  |
| `_BR_ME_TOGGLE_HIDE_ALL_NO_LAST_CLICKED_50_PX` | SWS/BR: Toggle hide all CC lanes except last clicked lane (set lane height to 50 pixel) |  |  |
| `_BR_ME_TOGGLE_HIDE_ALL_NO_LAST_CLICKED_100_PX` | SWS/BR: Toggle hide all CC lanes except last clicked lane (set lane height to 100 pixel) |  |  |
| `_BR_ME_TOGGLE_HIDE_ALL_NO_LAST_CLICKED_150_PX` | SWS/BR: Toggle hide all CC lanes except last clicked lane (set lane height to 150 pixel) |  |  |
| `_BR_ME_TOGGLE_HIDE_ALL_NO_LAST_CLICKED_200_PX` | SWS/BR: Toggle hide all CC lanes except last clicked lane (set lane height to 200 pixel) |  |  |
| `_BR_ME_TOGGLE_HIDE_ALL_NO_LAST_CLICKED_250_PX` | SWS/BR: Toggle hide all CC lanes except last clicked lane (set lane height to 250 pixel) |  |  |
| `_BR_ME_TOGGLE_HIDE_ALL_NO_LAST_CLICKED_300_PX` | SWS/BR: Toggle hide all CC lanes except last clicked lane (set lane height to 300 pixel) |  |  |
| `_BR_ME_TOGGLE_HIDE_ALL_NO_LAST_CLICKED_350_PX` | SWS/BR: Toggle hide all CC lanes except last clicked lane (set lane height to 350 pixel) |  |  |
| `_BR_ME_TOGGLE_HIDE_ALL_NO_LAST_CLICKED_400_PX` | SWS/BR: Toggle hide all CC lanes except last clicked lane (set lane height to 400 pixel) |  |  |
| `_BR_ME_TOGGLE_HIDE_ALL_NO_LAST_CLICKED_450_PX` | SWS/BR: Toggle hide all CC lanes except last clicked lane (set lane height to 450 pixel) |  |  |
| `_BR_ME_TOGGLE_HIDE_ALL_NO_LAST_CLICKED_500_PX` | SWS/BR: Toggle hide all CC lanes except last clicked lane (set lane height to 500 pixel) |  |  |
| `_BR_ME_HIDE_MOUSE_LANE` | SWS/BR: Hide CC lane under mouse cursor |  |  |
| `_BR_ME_HIDE_ALL_NO_MOUSE_LANE` | SWS/BR: Hide all CC lanes except lane under mouse cursor |  |  |
| `_BR_ME_TOGGLE_HIDE_ALL_NO_MOUSE_LANE` | SWS/BR: Toggle hide all CC lanes except lane under mouse cursor |  |  |
| `_BR_ME_TOGGLE_HIDE_ALL_NO_MOUSE_LANE_50_PX` | SWS/BR: Toggle hide all CC lanes except lane under mouse cursor (set lane height to 50 pixel) |  |  |
| `_BR_ME_TOGGLE_HIDE_ALL_NO_MOUSE_LANE_100_PX` | SWS/BR: Toggle hide all CC lanes except lane under mouse cursor (set lane height to 100 pixel) |  |  |
| `_BR_ME_TOGGLE_HIDE_ALL_NO_MOUSE_LANE_150_PX` | SWS/BR: Toggle hide all CC lanes except lane under mouse cursor (set lane height to 150 pixel) |  |  |
| `_BR_ME_TOGGLE_HIDE_ALL_NO_MOUSE_LANE_200_PX` | SWS/BR: Toggle hide all CC lanes except lane under mouse cursor (set lane height to 200 pixel) |  |  |
| `_BR_ME_TOGGLE_HIDE_ALL_NO_MOUSE_LANE_250_PX` | SWS/BR: Toggle hide all CC lanes except lane under mouse cursor (set lane height to 250 pixel) |  |  |
| `_BR_ME_TOGGLE_HIDE_ALL_NO_MOUSE_LANE_300_PX` | SWS/BR: Toggle hide all CC lanes except lane under mouse cursor (set lane height to 300 pixel) |  |  |
| `_BR_ME_TOGGLE_HIDE_ALL_NO_MOUSE_LANE_350_PX` | SWS/BR: Toggle hide all CC lanes except lane under mouse cursor (set lane height to 350 pixel) |  |  |
| `_BR_ME_TOGGLE_HIDE_ALL_NO_MOUSE_LANE_400_PX` | SWS/BR: Toggle hide all CC lanes except lane under mouse cursor (set lane height to 400 pixel) |  |  |
| `_BR_ME_TOGGLE_HIDE_ALL_NO_MOUSE_LANE_450_PX` | SWS/BR: Toggle hide all CC lanes except lane under mouse cursor (set lane height to 450 pixel) |  |  |
| `_BR_ME_TOGGLE_HIDE_ALL_NO_MOUSE_LANE_500_PX` | SWS/BR: Toggle hide all CC lanes except lane under mouse cursor (set lane height to 500 pixel) |  |  |
| `_BR_ME_CC_TO_ENV_SQUARE` | SWS/BR: Convert selected CC events in active item to square envelope points in selected envelope |  |  |
| `_BR_ME_CC_TO_ENV_LINEAR` | SWS/BR: Convert selected CC events in active item to linear envelope points in selected envelope |  |  |
| `_BR_ME_CC_TO_ENV_SQUARE_CLEAR` | SWS/BR: Convert selected CC events in active item to square envelope points in selected envelope (clear existing envelope points) |  |  |
| `_BR_ME_CC_TO_ENV_LINEAR_CLEAR` | SWS/BR: Convert selected CC events in active item to linear envelope points in selected envelope (clear existing envelope points) |  |  |
| `_BR_ME_ENV_TO_CC` | SWS/BR: Convert selected points in selected envelope to CC events in last clicked CC lane |  |  |
| `_BR_ME_ENV_TO_CC_CLEAR` | SWS/BR: Convert selected points in selected envelope to CC events in last clicked CC lane (clear existing events) |  |  |
| `_BR_ME_ENV_TO_CC_MOUSE` | SWS/BR: Convert selected points in selected envelope to CC events in CC lane at mouse cursor |  |  |
| `_BR_ME_ENV_TO_CC_MOUSE_CLEAR` | SWS/BR: Convert selected points in selected envelope to CC events in CC lane at mouse cursor (clear existing events) |  |  |
| `_BR_ME_ENV_CURVE_TO_CC` | SWS/BR: Convert selected envelope's curve in time selection to CC events in last clicked CC lane |  |  |
| `_BR_ME_ENV_CURVE_TO_CC_CLEAR` | SWS/BR: Convert selected envelope's curve in time selection to CC events in last clicked CC lane (clear existing events) |  |  |
| `_BR_ME_ENV_CURVE_TO_CC_MOUSE` | SWS/BR: Convert selected envelope's curve in time selection to CC events in CC lane at mouse cursor |  |  |
| `_BR_ME_ENV_CURVE_TO_CC_MOUSE_CLEAR` | SWS/BR: Convert selected envelope's curve in time selection to CC events in CC lane at mouse cursor (clear existing events) |  |  |
| `_BR_ME_SEL_CC_TO_LAST_CLICKED_LANE` | SWS/BR: Copy selected CC events in active item to last clicked lane |  |  |
| `_BR_ME_SEL_CC_TO_LANE_UNDER_MOUSE` | SWS/BR: Copy selected CC events in active item to lane under mouse cursor |  |  |
| `_BR_ME_DEL_EVENTS_LAST_LANE` | SWS/BR: Delete all events in last clicked lane |  |  |
| `_BR_ME_DEL_SE_EVENTS_LAST_LANE` | SWS/BR: Delete selected events in last clicked lane |  |  |
| `_BR_ME_SAVE_CURSOR_POS_SLOT_1` | SWS/BR: Save edit cursor position, slot 01 |  |  |
| `_BR_ME_SAVE_CURSOR_POS_SLOT_2` | SWS/BR: Save edit cursor position, slot 02 |  |  |
| `_BR_ME_SAVE_CURSOR_POS_SLOT_3` | SWS/BR: Save edit cursor position, slot 03 |  |  |
| `_BR_ME_SAVE_CURSOR_POS_SLOT_4` | SWS/BR: Save edit cursor position, slot 04 |  |  |
| `_BR_ME_SAVE_CURSOR_POS_SLOT_5` | SWS/BR: Save edit cursor position, slot 05 |  |  |
| `_BR_ME_SAVE_CURSOR_POS_SLOT_6` | SWS/BR: Save edit cursor position, slot 06 |  |  |
| `_BR_ME_SAVE_CURSOR_POS_SLOT_7` | SWS/BR: Save edit cursor position, slot 07 |  |  |
| `_BR_ME_SAVE_CURSOR_POS_SLOT_8` | SWS/BR: Save edit cursor position, slot 08 |  |  |
| `_BR_ME_SAVE_CURSOR_POS_SLOT_9` | SWS/BR: Save edit cursor position, slot 09 |  |  |
| `_BR_ME_SAVE_CURSOR_POS_SLOT_10` | SWS/BR: Save edit cursor position, slot 10 |  |  |
| `_BR_ME_SAVE_CURSOR_POS_SLOT_11` | SWS/BR: Save edit cursor position, slot 11 |  |  |
| `_BR_ME_SAVE_CURSOR_POS_SLOT_12` | SWS/BR: Save edit cursor position, slot 12 |  |  |
| `_BR_ME_SAVE_CURSOR_POS_SLOT_13` | SWS/BR: Save edit cursor position, slot 13 |  |  |
| `_BR_ME_SAVE_CURSOR_POS_SLOT_14` | SWS/BR: Save edit cursor position, slot 14 |  |  |
| `_BR_ME_SAVE_CURSOR_POS_SLOT_15` | SWS/BR: Save edit cursor position, slot 15 |  |  |
| `_BR_ME_SAVE_CURSOR_POS_SLOT_16` | SWS/BR: Save edit cursor position, slot 16 |  |  |
| `_BR_ME_RESTORE_CURSOR_POS_SLOT_1` | SWS/BR: Restore edit cursor position, slot 01 |  |  |
| `_BR_ME_RESTORE_CURSOR_POS_SLOT_2` | SWS/BR: Restore edit cursor position, slot 02 |  |  |
| `_BR_ME_RESTORE_CURSOR_POS_SLOT_3` | SWS/BR: Restore edit cursor position, slot 03 |  |  |
| `_BR_ME_RESTORE_CURSOR_POS_SLOT_4` | SWS/BR: Restore edit cursor position, slot 04 |  |  |
| `_BR_ME_RESTORE_CURSOR_POS_SLOT_5` | SWS/BR: Restore edit cursor position, slot 05 |  |  |
| `_BR_ME_RESTORE_CURSOR_POS_SLOT_6` | SWS/BR: Restore edit cursor position, slot 06 |  |  |
| `_BR_ME_RESTORE_CURSOR_POS_SLOT_7` | SWS/BR: Restore edit cursor position, slot 07 |  |  |
| `_BR_ME_RESTORE_CURSOR_POS_SLOT_8` | SWS/BR: Restore edit cursor position, slot 08 |  |  |
| `_BR_ME_RESTORE_CURSOR_POS_SLOT_9` | SWS/BR: Restore edit cursor position, slot 09 |  |  |
| `_BR_ME_RESTORE_CURSOR_POS_SLOT_10` | SWS/BR: Restore edit cursor position, slot 10 |  |  |
| `_BR_ME_RESTORE_CURSOR_POS_SLOT_11` | SWS/BR: Restore edit cursor position, slot 11 |  |  |
| `_BR_ME_RESTORE_CURSOR_POS_SLOT_12` | SWS/BR: Restore edit cursor position, slot 12 |  |  |
| `_BR_ME_RESTORE_CURSOR_POS_SLOT_13` | SWS/BR: Restore edit cursor position, slot 13 |  |  |
| `_BR_ME_RESTORE_CURSOR_POS_SLOT_14` | SWS/BR: Restore edit cursor position, slot 14 |  |  |
| `_BR_ME_RESTORE_CURSOR_POS_SLOT_15` | SWS/BR: Restore edit cursor position, slot 15 |  |  |
| `_BR_ME_RESTORE_CURSOR_POS_SLOT_16` | SWS/BR: Restore edit cursor position, slot 16 |  |  |
| `_BR_ME_SAVE_NOTE_SEL_SLOT_1` | SWS/BR: Save note selection from active item, slot 01 |  |  |
| `_BR_ME_SAVE_NOTE_SEL_SLOT_2` | SWS/BR: Save note selection from active item, slot 02 |  |  |
| `_BR_ME_SAVE_NOTE_SEL_SLOT_3` | SWS/BR: Save note selection from active item, slot 03 |  |  |
| `_BR_ME_SAVE_NOTE_SEL_SLOT_4` | SWS/BR: Save note selection from active item, slot 04 |  |  |
| `_BR_ME_SAVE_NOTE_SEL_SLOT_5` | SWS/BR: Save note selection from active item, slot 05 |  |  |
| `_BR_ME_SAVE_NOTE_SEL_SLOT_6` | SWS/BR: Save note selection from active item, slot 06 |  |  |
| `_BR_ME_SAVE_NOTE_SEL_SLOT_7` | SWS/BR: Save note selection from active item, slot 07 |  |  |
| `_BR_ME_SAVE_NOTE_SEL_SLOT_8` | SWS/BR: Save note selection from active item, slot 08 |  |  |
| `_BR_ME_SAVE_NOTE_SEL_SLOT_9` | SWS/BR: Save note selection from active item, slot 09 |  |  |
| `_BR_ME_SAVE_NOTE_SEL_SLOT_10` | SWS/BR: Save note selection from active item, slot 10 |  |  |
| `_BR_ME_SAVE_NOTE_SEL_SLOT_11` | SWS/BR: Save note selection from active item, slot 11 |  |  |
| `_BR_ME_SAVE_NOTE_SEL_SLOT_12` | SWS/BR: Save note selection from active item, slot 12 |  |  |
| `_BR_ME_SAVE_NOTE_SEL_SLOT_13` | SWS/BR: Save note selection from active item, slot 13 |  |  |
| `_BR_ME_SAVE_NOTE_SEL_SLOT_14` | SWS/BR: Save note selection from active item, slot 14 |  |  |
| `_BR_ME_SAVE_NOTE_SEL_SLOT_15` | SWS/BR: Save note selection from active item, slot 15 |  |  |
| `_BR_ME_SAVE_NOTE_SEL_SLOT_16` | SWS/BR: Save note selection from active item, slot 16 |  |  |
| `_BR_ME_RESTORE_NOTE_SEL_SLOT_1` | SWS/BR: Restore note selection to active item, slot 01 |  |  |
| `_BR_ME_RESTORE_NOTE_SEL_SLOT_2` | SWS/BR: Restore note selection to active item, slot 02 |  |  |
| `_BR_ME_RESTORE_NOTE_SEL_SLOT_3` | SWS/BR: Restore note selection to active item, slot 03 |  |  |
| `_BR_ME_RESTORE_NOTE_SEL_SLOT_4` | SWS/BR: Restore note selection to active item, slot 04 |  |  |
| `_BR_ME_RESTORE_NOTE_SEL_SLOT_5` | SWS/BR: Restore note selection to active item, slot 05 |  |  |
| `_BR_ME_RESTORE_NOTE_SEL_SLOT_6` | SWS/BR: Restore note selection to active item, slot 06 |  |  |
| `_BR_ME_RESTORE_NOTE_SEL_SLOT_7` | SWS/BR: Restore note selection to active item, slot 07 |  |  |
| `_BR_ME_RESTORE_NOTE_SEL_SLOT_8` | SWS/BR: Restore note selection to active item, slot 08 |  |  |
| `_BR_ME_RESTORE_NOTE_SEL_SLOT_9` | SWS/BR: Restore note selection to active item, slot 09 |  |  |
| `_BR_ME_RESTORE_NOTE_SEL_SLOT_10` | SWS/BR: Restore note selection to active item, slot 10 |  |  |
| `_BR_ME_RESTORE_NOTE_SEL_SLOT_11` | SWS/BR: Restore note selection to active item, slot 11 |  |  |
| `_BR_ME_RESTORE_NOTE_SEL_SLOT_12` | SWS/BR: Restore note selection to active item, slot 12 |  |  |
| `_BR_ME_RESTORE_NOTE_SEL_SLOT_13` | SWS/BR: Restore note selection to active item, slot 13 |  |  |
| `_BR_ME_RESTORE_NOTE_SEL_SLOT_14` | SWS/BR: Restore note selection to active item, slot 14 |  |  |
| `_BR_ME_RESTORE_NOTE_SEL_SLOT_15` | SWS/BR: Restore note selection to active item, slot 15 |  |  |
| `_BR_ME_RESTORE_NOTE_SEL_SLOT_16` | SWS/BR: Restore note selection to active item, slot 16 |  |  |
| `_BR_ME_SAVE_CC_SLOT_1` | SWS/BR: Save selected events in last clicked CC lane, slot 01 |  |  |
| `_BR_ME_SAVE_CC_SLOT_2` | SWS/BR: Save selected events in last clicked CC lane, slot 02 |  |  |
| `_BR_ME_SAVE_CC_SLOT_3` | SWS/BR: Save selected events in last clicked CC lane, slot 03 |  |  |
| `_BR_ME_SAVE_CC_SLOT_4` | SWS/BR: Save selected events in last clicked CC lane, slot 04 |  |  |
| `_BR_ME_SAVE_CC_SLOT_5` | SWS/BR: Save selected events in last clicked CC lane, slot 05 |  |  |
| `_BR_ME_SAVE_CC_SLOT_6` | SWS/BR: Save selected events in last clicked CC lane, slot 06 |  |  |
| `_BR_ME_SAVE_CC_SLOT_7` | SWS/BR: Save selected events in last clicked CC lane, slot 07 |  |  |
| `_BR_ME_SAVE_CC_SLOT_8` | SWS/BR: Save selected events in last clicked CC lane, slot 08 |  |  |
| `_BR_ME_SAVE_CC_SLOT_9` | SWS/BR: Save selected events in last clicked CC lane, slot 09 |  |  |
| `_BR_ME_SAVE_CC_SLOT_10` | SWS/BR: Save selected events in last clicked CC lane, slot 10 |  |  |
| `_BR_ME_SAVE_CC_SLOT_11` | SWS/BR: Save selected events in last clicked CC lane, slot 11 |  |  |
| `_BR_ME_SAVE_CC_SLOT_12` | SWS/BR: Save selected events in last clicked CC lane, slot 12 |  |  |
| `_BR_ME_SAVE_CC_SLOT_13` | SWS/BR: Save selected events in last clicked CC lane, slot 13 |  |  |
| `_BR_ME_SAVE_CC_SLOT_14` | SWS/BR: Save selected events in last clicked CC lane, slot 14 |  |  |
| `_BR_ME_SAVE_CC_SLOT_15` | SWS/BR: Save selected events in last clicked CC lane, slot 15 |  |  |
| `_BR_ME_SAVE_CC_SLOT_16` | SWS/BR: Save selected events in last clicked CC lane, slot 16 |  |  |
| `_BR_ME_SAVE_MOUSE_CC_SLOT_1` | SWS/BR: Save selected events in CC lane under mouse cursor, slot 01 |  |  |
| `_BR_ME_SAVE_MOUSE_CC_SLOT_2` | SWS/BR: Save selected events in CC lane under mouse cursor, slot 02 |  |  |
| `_BR_ME_SAVE_MOUSE_CC_SLOT_3` | SWS/BR: Save selected events in CC lane under mouse cursor, slot 03 |  |  |
| `_BR_ME_SAVE_MOUSE_CC_SLOT_4` | SWS/BR: Save selected events in CC lane under mouse cursor, slot 04 |  |  |
| `_BR_ME_SAVE_MOUSE_CC_SLOT_5` | SWS/BR: Save selected events in CC lane under mouse cursor, slot 05 |  |  |
| `_BR_ME_SAVE_MOUSE_CC_SLOT_6` | SWS/BR: Save selected events in CC lane under mouse cursor, slot 06 |  |  |
| `_BR_ME_SAVE_MOUSE_CC_SLOT_7` | SWS/BR: Save selected events in CC lane under mouse cursor, slot 07 |  |  |
| `_BR_ME_SAVE_MOUSE_CC_SLOT_8` | SWS/BR: Save selected events in CC lane under mouse cursor, slot 08 |  |  |
| `_BR_ME_SAVE_MOUSE_CC_SLOT_9` | SWS/BR: Save selected events in CC lane under mouse cursor, slot 09 |  |  |
| `_BR_ME_SAVE_MOUSE_CC_SLOT_10` | SWS/BR: Save selected events in CC lane under mouse cursor, slot 10 |  |  |
| `_BR_ME_SAVE_MOUSE_CC_SLOT_11` | SWS/BR: Save selected events in CC lane under mouse cursor, slot 11 |  |  |
| `_BR_ME_SAVE_MOUSE_CC_SLOT_12` | SWS/BR: Save selected events in CC lane under mouse cursor, slot 12 |  |  |
| `_BR_ME_SAVE_MOUSE_CC_SLOT_13` | SWS/BR: Save selected events in CC lane under mouse cursor, slot 13 |  |  |
| `_BR_ME_SAVE_MOUSE_CC_SLOT_14` | SWS/BR: Save selected events in CC lane under mouse cursor, slot 14 |  |  |
| `_BR_ME_SAVE_MOUSE_CC_SLOT_15` | SWS/BR: Save selected events in CC lane under mouse cursor, slot 15 |  |  |
| `_BR_ME_SAVE_MOUSE_CC_SLOT_16` | SWS/BR: Save selected events in CC lane under mouse cursor, slot 16 |  |  |
| `_BR_ME_RESTORE_CC_LAST_CL_SLOT_1` | SWS/BR: Restore events to last clicked CC lane, slot 01 |  |  |
| `_BR_ME_RESTORE_CC_LAST_CL_SLOT_2` | SWS/BR: Restore events to last clicked CC lane, slot 02 |  |  |
| `_BR_ME_RESTORE_CC_LAST_CL_SLOT_3` | SWS/BR: Restore events to last clicked CC lane, slot 03 |  |  |
| `_BR_ME_RESTORE_CC_LAST_CL_SLOT_4` | SWS/BR: Restore events to last clicked CC lane, slot 04 |  |  |
| `_BR_ME_RESTORE_CC_LAST_CL_SLOT_5` | SWS/BR: Restore events to last clicked CC lane, slot 05 |  |  |
| `_BR_ME_RESTORE_CC_LAST_CL_SLOT_6` | SWS/BR: Restore events to last clicked CC lane, slot 06 |  |  |
| `_BR_ME_RESTORE_CC_LAST_CL_SLOT_7` | SWS/BR: Restore events to last clicked CC lane, slot 07 |  |  |
| `_BR_ME_RESTORE_CC_LAST_CL_SLOT_8` | SWS/BR: Restore events to last clicked CC lane, slot 08 |  |  |
| `_BR_ME_RESTORE_CC_LAST_CL_SLOT_9` | SWS/BR: Restore events to last clicked CC lane, slot 09 |  |  |
| `_BR_ME_RESTORE_CC_LAST_CL_SLOT_10` | SWS/BR: Restore events to last clicked CC lane, slot 10 |  |  |
| `_BR_ME_RESTORE_CC_LAST_CL_SLOT_11` | SWS/BR: Restore events to last clicked CC lane, slot 11 |  |  |
| `_BR_ME_RESTORE_CC_LAST_CL_SLOT_12` | SWS/BR: Restore events to last clicked CC lane, slot 12 |  |  |
| `_BR_ME_RESTORE_CC_LAST_CL_SLOT_13` | SWS/BR: Restore events to last clicked CC lane, slot 13 |  |  |
| `_BR_ME_RESTORE_CC_LAST_CL_SLOT_14` | SWS/BR: Restore events to last clicked CC lane, slot 14 |  |  |
| `_BR_ME_RESTORE_CC_LAST_CL_SLOT_15` | SWS/BR: Restore events to last clicked CC lane, slot 15 |  |  |
| `_BR_ME_RESTORE_CC_LAST_CL_SLOT_16` | SWS/BR: Restore events to last clicked CC lane, slot 16 |  |  |
| `_BR_ME_RESTORE_CC_MOUSE_SLOT_1` | SWS/BR: Restore events to CC lane under mouse cursor, slot 01 |  |  |
| `_BR_ME_RESTORE_CC_MOUSE_SLOT_2` | SWS/BR: Restore events to CC lane under mouse cursor, slot 02 |  |  |
| `_BR_ME_RESTORE_CC_MOUSE_SLOT_3` | SWS/BR: Restore events to CC lane under mouse cursor, slot 03 |  |  |
| `_BR_ME_RESTORE_CC_MOUSE_SLOT_4` | SWS/BR: Restore events to CC lane under mouse cursor, slot 04 |  |  |
| `_BR_ME_RESTORE_CC_MOUSE_SLOT_5` | SWS/BR: Restore events to CC lane under mouse cursor, slot 05 |  |  |
| `_BR_ME_RESTORE_CC_MOUSE_SLOT_6` | SWS/BR: Restore events to CC lane under mouse cursor, slot 06 |  |  |
| `_BR_ME_RESTORE_CC_MOUSE_SLOT_7` | SWS/BR: Restore events to CC lane under mouse cursor, slot 07 |  |  |
| `_BR_ME_RESTORE_CC_MOUSE_SLOT_8` | SWS/BR: Restore events to CC lane under mouse cursor, slot 08 |  |  |
| `_BR_ME_RESTORE_CC_MOUSE_SLOT_9` | SWS/BR: Restore events to CC lane under mouse cursor, slot 09 |  |  |
| `_BR_ME_RESTORE_CC_MOUSE_SLOT_10` | SWS/BR: Restore events to CC lane under mouse cursor, slot 10 |  |  |
| `_BR_ME_RESTORE_CC_MOUSE_SLOT_11` | SWS/BR: Restore events to CC lane under mouse cursor, slot 11 |  |  |
| `_BR_ME_RESTORE_CC_MOUSE_SLOT_12` | SWS/BR: Restore events to CC lane under mouse cursor, slot 12 |  |  |
| `_BR_ME_RESTORE_CC_MOUSE_SLOT_13` | SWS/BR: Restore events to CC lane under mouse cursor, slot 13 |  |  |
| `_BR_ME_RESTORE_CC_MOUSE_SLOT_14` | SWS/BR: Restore events to CC lane under mouse cursor, slot 14 |  |  |
| `_BR_ME_RESTORE_CC_MOUSE_SLOT_15` | SWS/BR: Restore events to CC lane under mouse cursor, slot 15 |  |  |
| `_BR_ME_RESTORE_CC_MOUSE_SLOT_16` | SWS/BR: Restore events to CC lane under mouse cursor, slot 16 |  |  |
| `_BR_ME_RESTORE_CC_ALL_VIS_SLOT_1` | SWS/BR: Restore events to all visible CC lanes, slot 01 |  |  |
| `_BR_ME_RESTORE_CC_ALL_VIS_SLOT_2` | SWS/BR: Restore events to all visible CC lanes, slot 02 |  |  |
| `_BR_ME_RESTORE_CC_ALL_VIS_SLOT_3` | SWS/BR: Restore events to all visible CC lanes, slot 03 |  |  |
| `_BR_ME_RESTORE_CC_ALL_VIS_SLOT_4` | SWS/BR: Restore events to all visible CC lanes, slot 04 |  |  |
| `_BR_ME_RESTORE_CC_ALL_VIS_SLOT_5` | SWS/BR: Restore events to all visible CC lanes, slot 05 |  |  |
| `_BR_ME_RESTORE_CC_ALL_VIS_SLOT_6` | SWS/BR: Restore events to all visible CC lanes, slot 06 |  |  |
| `_BR_ME_RESTORE_CC_ALL_VIS_SLOT_7` | SWS/BR: Restore events to all visible CC lanes, slot 07 |  |  |
| `_BR_ME_RESTORE_CC_ALL_VIS_SLOT_8` | SWS/BR: Restore events to all visible CC lanes, slot 08 |  |  |
| `_BR_ME_RESTORE_CC_ALL_VIS_SLOT_9` | SWS/BR: Restore events to all visible CC lanes, slot 09 |  |  |
| `_BR_ME_RESTORE_CC_ALL_VIS_SLOT_10` | SWS/BR: Restore events to all visible CC lanes, slot 10 |  |  |
| `_BR_ME_RESTORE_CC_ALL_VIS_SLOT_11` | SWS/BR: Restore events to all visible CC lanes, slot 11 |  |  |
| `_BR_ME_RESTORE_CC_ALL_VIS_SLOT_12` | SWS/BR: Restore events to all visible CC lanes, slot 12 |  |  |
| `_BR_ME_RESTORE_CC_ALL_VIS_SLOT_13` | SWS/BR: Restore events to all visible CC lanes, slot 13 |  |  |
| `_BR_ME_RESTORE_CC_ALL_VIS_SLOT_14` | SWS/BR: Restore events to all visible CC lanes, slot 14 |  |  |
| `_BR_ME_RESTORE_CC_ALL_VIS_SLOT_15` | SWS/BR: Restore events to all visible CC lanes, slot 15 |  |  |
| `_BR_ME_RESTORE_CC_ALL_VIS_SLOT_16` | SWS/BR: Restore events to all visible CC lanes, slot 16 |  |  |
| `_BR_ME_CONT_PLAY_MOUSE` | SWS/BR: Play from mouse cursor position (perform until shortcut released) |  |  |
| `_BR_ME_CONT_PLAY_MOUSE_SOLO_TRACK` | SWS/BR: Play from mouse cursor position and solo active item's track for the duration (perform until shortcut released) |  |  |
| `_BR_ME_CONT_PLAY_MOUSE_SOLO_ITEM` | SWS/BR: Play from mouse cursor position and solo active item for the duration (perform until shortcut released) |  |  |
| `_BR_ME_CONT_PLAY_EDIT` | SWS/BR: Play from edit cursor position (perform until shortcut released) |  |  |
| `_BR_ME_CONT_PLAY_EDIT_SOLO_TRACK` | SWS/BR: Play from edit cursor position and solo active item's track for the duration (perform until shortcut released) |  |  |
| `_BR_ME_CONT_PLAY_EDIT_SOLO_ITEM` | SWS/BR: Play from edit cursor position and solo active item for the duration (perform until shortcut released) |  |  |
| `_NF_ME_TOGGLETRIPLET` | SWS/NF: Toggle triplet grid |  |  |
| `_NF_ME_TOGGLEDOTTED` | SWS/NF: Toggle dotted grid |  |  |
| `_NF_ME_TOGGLESWING` | SWS/NF: Toggle swing grid |  |  |
| `_NF_ME_CYCLE_MIDI_RECORD_MODES` | SWS/NF: Cycle through MIDI recording modes |  |  |
| `_S&M_HIDECCLANES_ME` | SWS/S&M: Hide all CC lanes |  |  |
| `_S&M_CREATECCLANE_ME` | SWS/S&M: Create CC lane |  |  |
| `_S&M_SETCCLANES_ME1` | SWS/S&M: Restore displayed CC lanes, slot 1 |  |  |
| `_S&M_SETCCLANES_ME2` | SWS/S&M: Restore displayed CC lanes, slot 2 |  |  |
| `_S&M_SETCCLANES_ME3` | SWS/S&M: Restore displayed CC lanes, slot 3 |  |  |
| `_S&M_SETCCLANES_ME4` | SWS/S&M: Restore displayed CC lanes, slot 4 |  |  |
| `_S&M_SETCCLANES_ME5` | SWS/S&M: Restore displayed CC lanes, slot 5 |  |  |
| `_S&M_SETCCLANES_ME6` | SWS/S&M: Restore displayed CC lanes, slot 6 |  |  |
| `_S&M_SETCCLANES_ME7` | SWS/S&M: Restore displayed CC lanes, slot 7 |  |  |
| `_S&M_SETCCLANES_ME8` | SWS/S&M: Restore displayed CC lanes, slot 8 |  |  |
| `_S&M_SAVECCLANES_ME1` | SWS/S&M: Save displayed CC lanes, slot 1 |  |  |
| `_S&M_SAVECCLANES_ME2` | SWS/S&M: Save displayed CC lanes, slot 2 |  |  |
| `_S&M_SAVECCLANES_ME3` | SWS/S&M: Save displayed CC lanes, slot 3 |  |  |
| `_S&M_SAVECCLANES_ME4` | SWS/S&M: Save displayed CC lanes, slot 4 |  |  |
| `_S&M_SAVECCLANES_ME5` | SWS/S&M: Save displayed CC lanes, slot 5 |  |  |
| `_S&M_SAVECCLANES_ME6` | SWS/S&M: Save displayed CC lanes, slot 6 |  |  |
| `_S&M_SAVECCLANES_ME7` | SWS/S&M: Save displayed CC lanes, slot 7 |  |  |
| `_S&M_SAVECCLANES_ME8` | SWS/S&M: Save displayed CC lanes, slot 8 |  |  |
| `_RS7d3c_ffdf2aba95900b4125edea48fe44f4963f240ce8` | Script: play.lua | **Space** |  |
| `_RS7d3c_eda7a4652aa32e6358f2a4e6b7d1378ba9344f3f` | Script: start.lua | **Enter** |  |
