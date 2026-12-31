# Extension actions: others

[Index](../../README.md)

- [SWS/AW](#swsaw)
- [SWS/AW/NF](#swsawnf)
- [SWS/BR/NF](#swsbrnf)
- [SWS/FNG](#swsfng)
- [SWS/IX](#swsix)
- [SWS/NF](#swsnf)
- [SWS/PADRE](#swspadre)
- [SWS/SN](#swssn)
- [SWS/Shane](#swsshane)
- [SWS/gofer](#swsgofer)
- [SWS/wol](#swswol)
- [Script](#script)

From SWS, my scripts and plug-ins. They do not exist in REAPER alone.

## SWS/AW

| ID | Action | Mine | My state |
|---|---|---|---|
| `_SWS_AWFILLGAPSADV` | SWS/AW: Fill gaps between selected items (advanced) |  |  |
| `_SWS_AWFILLGAPSADVLASTSETTINGS` | SWS/AW: Fill gaps between selected items (advanced, use last settings) |  |  |
| `_SWS_AWFILLGAPSQUICK` | SWS/AW: Fill gaps between selected items (quick, no crossfade) |  |  |
| `_SWS_AWFILLGAPSQUICKXFADE` | SWS/AW: Fill gaps between selected items (quick, crossfade using default fade length) |  |  |
| `_SWS_AWFIXOVERLAPS` | SWS/AW: Remove overlaps in selected items preserving item starts |  |  |
| `_SWS_AWRECORDCOND` | SWS/AW: Record Conditional (normal or time selection only) |  |  |
| `_SWS_AWRECORDCOND2` | SWS/AW: Record Conditional (normal, time selection or item selection) |  |  |
| `_SWS_AWAUTOGROUPTOG` | SWS/AW: Toggle auto group newly recorded items |  | off |
| `_SWS_AWRECORDGROUP` | SWS/AW: Record (automatically group simultaneously recorded items) (deprecated) |  |  |
| `_SWS_AWRECORDCONDGROUP` | SWS/AW: Record Conditional (normal or time selection only, automatically group simultaneously recorded items) (deprecated) |  |  |
| `_SWS_AWRECORDCONDGROUP2` | SWS/AW: Record Conditional (normal/time selection/item selection, automatically group simultaneously recorded items) (deprecated) |  |  |
| `_SWS_AWPLAYSTOPGRP` | SWS/AW: Play/Stop (automatically group simultaneously recorded items) (deprecated) |  |  |
| `_SWS_AWSELTOEND` | SWS/AW: Select from cursor to end of project (items and time selection) |  |  |
| `_SWS_AWFADESEL` | SWS/AW: Fade in/out/crossfade selected area of selected items |  |  |
| `_SWS_AWTRIMCROP` | SWS/AW: Trim selected items to selection or cursor (crop) |  |  |
| `_SWS_AWTRIMFILL` | SWS/AW: Trim selected items to fill selection |  |  |
| `_SWS_AWSTRETCHFILL` | SWS/AW: Stretch selected items to fill selection |  |  |
| `_SWS_AWCONSOLSEL` | SWS/AW: Consolidate Selection |  |  |
| `_SWS_AWMPLAYON` | SWS/AW: Enable metronome during playback |  |  |
| `_SWS_AWMPLAYOFF` | SWS/AW: Disable metronome during playback |  |  |
| `_SWS_AWMPLAYTOG` | SWS/AW: Toggle metronome during playback |  | on |
| `_SWS_AWMRECON` | SWS/AW: Enable metronome during recording |  |  |
| `_SWS_AWMRECOFF` | SWS/AW: Disable metronome during recording |  |  |
| `_SWS_AWMRECTOG` | SWS/AW: Toggle metronome during recording |  | on |
| `_SWS_AWCOUNTPLAYON` | SWS/AW: Enable count-in before playback |  |  |
| `_SWS_AWCOUNTPLAYOFF` | SWS/AW: Disable count-in before playback |  |  |
| `_SWS_AWCOUNTPLAYTOG` | SWS/AW: Toggle count-in before playback |  | off |
| `_SWS_AWCOUNTRECON` | SWS/AW: Enable count-in before recording |  |  |
| `_SWS_AWCOUNTRECOFF` | SWS/AW: Disable count-in before recording |  |  |
| `_SWS_AWCOUNTRECTOG` | SWS/AW: Toggle count-in before recording |  | on |
| `_SWS_AWCLRTIMESELCLKON` | SWS/AW: Enable 'link time selection and edit cursor' |  |  |
| `_SWS_AWCLRTIMESELCLKOFF` | SWS/AW: Disable 'link time selection and edit cursor' |  |  |
| `_SWS_AWCLRTIMESELCLKTOG` | SWS/AW: Toggle 'link time selection and edit cursor' |  | off |
| `_SWS_AWCLRLOOPCLKON` | SWS/AW: Enable clear loop points on click in ruler |  |  |
| `_SWS_AWCLRLOOPCLKOFF` | SWS/AW: Disable clear loop points on click in ruler |  |  |
| `_SWS_AWCLRLOOPCLKTOG` | SWS/AW: Toggle clear loop points on click in ruler |  | off |
| `_SWS_AWTBASETIME` | SWS/AW: Set project timebase to time |  | off |
| `_SWS_AWTBASEBEATPOS` | SWS/AW: Set project timebase to beats (position only) |  | off |
| `_SWS_AWTBASEBEATALL` | SWS/AW: Set project timebase to beats (position, length, rate) |  | on |
| `_SWS_AWTRACKTBASEPROJ` | SWS/AW: Set selected tracks timebase to project default |  | off |
| `_SWS_AWTRACKTBASETIME` | SWS/AW: Set selected tracks timebase to time |  | off |
| `_SWS_AWTRACKTBASEBEATPOS` | SWS/AW: Set selected tracks timebase to beats (position only) |  | off |
| `_SWS_AWTRACKTBASEBEATALL` | SWS/AW: Set selected tracks timebase to beats (position, length, rate) |  | off |
| `_SWS_AWITEMTBASEPROJ` | SWS/AW: Set selected items timebase to project/track default |  | off |
| `_SWS_AWITEMTBASETIME` | SWS/AW: Set selected items timebase to time |  | off |
| `_SWS_AWITEMTBASEBEATPOS` | SWS/AW: Set selected items timebase to beats (position only) |  | off |
| `_SWS_AWITEMTBASEBEATALL` | SWS/AW: Set selected items timebase to beats (position, length, rate) |  | off |
| `_SWS_AWTOGGLETRIPLET` | SWS/AW: Toggle triplet grid |  | off |
| `_SWS_AWTOGGLEDOTTED` | SWS/AW: Toggle dotted grid |  | off |
| `_SWS_AWTOGGLESWING` | SWS/AW: Toggle swing grid |  | off |
| `_SWS_SETGRID_PRESERVE_TYPE_4` | SWS/AW: Set grid to 4 preserving grid type |  | off |
| `_SWS_SETGRID_PRESERVE_TYPE_2` | SWS/AW: Set grid to 2 preserving grid type |  | off |
| `_SWS_SETGRID_PRESERVE_TYPE_1` | SWS/AW: Set grid to 1 preserving grid type |  | off |
| `_SWS_SETGRID_PRESERVE_TYPE_1_2` | SWS/AW: Set grid to 1/2 preserving grid type |  | off |
| `_SWS_SETGRID_PRESERVE_TYPE_1_4` | SWS/AW: Set grid to 1/4 preserving grid type |  | on |
| `_SWS_SETGRID_PRESERVE_TYPE_1_8` | SWS/AW: Set grid to 1/8 preserving grid type |  | off |
| `_SWS_SETGRID_PRESERVE_TYPE_1_16` | SWS/AW: Set grid to 1/16 preserving grid type |  | off |
| `_SWS_SETGRID_PRESERVE_TYPE_1_32` | SWS/AW: Set grid to 1/32 preserving grid type |  | off |
| `_SWS_SETGRID_PRESERVE_TYPE_1_64` | SWS/AW: Set grid to 1/64 preserving grid type |  | off |
| `_SWS_SETGRID_PRESERVE_TYPE_1_128` | SWS/AW: Set grid to 1/128 preserving grid type |  | off |
| `_SWS_AWPASTE` | SWS/AW: Paste |  |  |
| `_SWS_AWBUSDELETE` | SWS/AW: Remove tracks/items/env, obeying time selection and leaving children |  |  |
| `_SWS_AWINSERTCLICKTRK` | SWS/AW: Insert click track |  |  |
| `_SWS_AWTOGGLECLICKTRACK` | SWS/AW: Toggle click track mute |  | off |
| `_SWS_AWRENDERSTEREOSMART` | SWS/AW: Render tracks to stereo stem tracks, obeying time selection |  |  |
| `_SWS_AWRENDERMONOSMART` | SWS/AW: Render tracks to mono stem tracks, obeying time selection |  |  |
| `_SWS_AWCSCINP` | SWS/AW: Cascade selected track inputs |  |  |
| `_SWS_AWSELGROUPIFGROUP` | SWS/AW: Select all items in group if grouping is enabled |  |  |
| `_SWS_AWSPLITXFADELEFT` | SWS/AW: Split selected items at edit cursor w/crossfade on left |  |  |
| `_SWS_AWPANBALANCENEW` | SWS/AW: Set selected tracks pan mode to stereo balance |  |  |
| `_SWS_AWPANBALANCEOLD` | SWS/AW: Set selected tracks pan mode to 3.x balance |  |  |
| `_SWS_AWPANSTEREOPAN` | SWS/AW: Set selected tracks pan mode to stereo pan |  |  |
| `_SWS_AWPANDUALPAN` | SWS/AW: Set selected tracks pan mode to dual pan |  |  |
| `_SWS_AWITEMTBASEBEATSTRETCH` | SWS/AW: Set selected items timebase to beats (auto-stretch at tempo changes) |  | off |

## SWS/AW/NF

| ID | Action | Mine | My state |
|---|---|---|---|
| `_SWS_AWNFAUTOGROUPCOLORSTOG` | SWS/AW/NF: Toggle assign random colors if auto group newly recorded items is enabled |  | off |

## SWS/BR/NF

| ID | Action | Mine | My state |
|---|---|---|---|
| `_BR_NF_TOGGLE_LOUDNESS_HIGH_PREC` | SWS/BR/NF: Toggle use high precision mode for loudness analyzing |  | off |
| `_BR_NF_TOGGLE_LOUDNESS_DUAL_MONO` | SWS/BR/NF: Toggle use dual mono mode (for mono takes/channel modes) for loudness analyzing |  | off |

## SWS/FNG

| ID | Action | Mine | My state |
|---|---|---|---|
| `_FNG_ENVRIGHT_16` | SWS/FNG: Move selected envelope points right (16th) |  |  |
| `_FNG_ENVLEFT_16` | SWS/FNG: Move selected envelope points left (16th) |  |  |
| `_FNG_ENVRIGHT_32` | SWS/FNG: Move selected envelope points right (32nd) |  |  |
| `_FNG_ENVLEFT_32` | SWS/FNG: Move selected envelope points left (32nd) |  |  |
| `_FNG_ENVUP` | SWS/FNG: Move selected envelope points up |  |  |
| `_FNG_ENVDOWN` | SWS/FNG: Move selected envelope points down |  |  |
| `_FNG_ENV_LINEARADD` | SWS/FNG: Shift selected envelope points up on right |  |  |
| `_FNG_ENV_LINEARSUB` | SWS/FNG: Shift selected envelope points down on right |  |  |
| `_FNG_ENV_LINEARADD_REV` | SWS/FNG: Shift selected envelope points up on left |  |  |
| `_FNG_ENV_LINEARSUB_REV` | SWS/FNG: Shift selected envelope points down on left |  |  |
| `_FNG_ENV_EXP_MID` | SWS/FNG: Expand amplitude of selected envelope points around midpoint |  |  |
| `_FNG_ENV_COMPR_MID` | SWS/FNG: Compress amplitude of selected envelope points around midpoint |  |  |
| `_FNG_ENV_TIME_COMP` | SWS/FNG: Time compress selected envelope points |  |  |
| `_FNG_ENV_TIME_STRETCH` | SWS/FNG: Time stretch selected envelope points |  |  |
| `_FNG_EXPAND` | SWS/FNG: Expand selected media items |  |  |
| `_FNG_CONTRACT` | SWS/FNG: Contract selected media items |  |  |
| `_FNG_EXPAND_F` | SWS/FNG: Expand selected media items (fine) |  |  |
| `_FNG_CONTRACT_F` | SWS/FNG: Contract selected media items (fine) |  |  |
| `_FNG_EXPAND_BAR1` | SWS/FNG: Expand/contract selected media items to bar |  |  |
| `_FNG_EXPAND_BY2` | SWS/FNG: Expand selected media items by 2 |  |  |
| `_FNG_CONTRACT_BY_HALF` | SWS/FNG: Contract selected media items by 1/2 |  |  |
| `_FNG_CLEAN_OVERLAP` | SWS/FNG: Clean selected overlapping media items on same track |  |  |
| `_FNG_LEGATO_LENGTH` | SWS/FNG: Legato selected media items on same track |  |  |
| `_FNG_LEGATO_RATE` | SWS/FNG: Legato selected media items on same track (change rate) |  |  |
| `_FNG_ROTATE_POS` | SWS/FNG: Rotate selected media items positions |  |  |
| `_FNG_ROTATE_POSLEN` | SWS/FNG: Rotate selected media items positions and lengths |  |  |
| `_FNG_ROTATE_POS_REV` | SWS/FNG: Rotate selected media items positions (reverse) |  |  |
| `_FNG_ROTATE_POSLEN_REV` | SWS/FNG: Rotate selected media items positions and lengths (reverse) |  |  |
| `_FNG_MIDI_BASIC` | SWS/FNG: Insert MIDI item with note C4 of size 32nd |  |  |
| `_FNG_MIDI_UP_SEMI` | SWS/FNG: Transpose selected MIDI items up a semitone |  |  |
| `_FNG_MIDI_DN_SEMI` | SWS/FNG: Transpose selected MIDI items down a semitone |  |  |
| `_FNG_MIDI_UP_OCT` | SWS/FNG: Transpose selected MIDI items up an octave |  |  |
| `_FNG_MIDI_DN_OCT` | SWS/FNG: Transpose selected MIDI items down an octave |  |  |
| `_FNG_MIDI_NAME` | SWS/FNG: Set selected MIDI items name to first note |  |  |
| `_FNG_MIDI_UP_VEL1` | SWS/FNG: Increase selected MIDI items velocity by 1 |  |  |
| `_FNG_MIDI_UP_VELM1` | SWS/FNG: Decrease selected MIDI items velocity by 1 |  |  |
| `_FNG_MIDI_UP_VEL10` | SWS/FNG: Increase selected MIDI items velocity by 10 |  |  |
| `_FNG_MIDI_UP_VELM10` | SWS/FNG: Decrease selected MIDI items velocity by 10 |  |  |
| `_FNG_RATE_1_2` | SWS/FNG: Time stretch selected items by 2 |  |  |
| `_FNG_RATE_2` | SWS/FNG: Time compress selected items by 1/2 |  |  |
| `_FNG_RATE_1_101` | SWS/FNG: Time stretch selected items (fine) |  |  |
| `_FNG_RATE_101` | SWS/FNG: Time compress selected items (fine) |  |  |
| `_FNG_MOVE_TO_EDIT` | SWS/FNG: Move selected items to edit cursor |  |  |
| `_FNG_TIME_SEL_NOT_START` | SWS/FNG: Unselect items that do not start in time selection |  |  |
| `_FNG_MIDI_HW_EMULATION_APPLY` | SWS/FNG: Apply MIDI hardware emulation to selected midi takes |  |  |
| `_FNG_MIDI_HW_EMULATION_SETTINGS` | SWS/FNG: MIDI hardware emulation settings |  |  |
| `_FNG_SELECT_MUTED` | SWS/FNG: Select muted MIDI notes in active MIDI editor |  |  |
| `_FNG_QUANTIZE_TO_GRID` | SWS/FNG: Quantize item positions and MIDI note positions to grid |  |  |
| `_FNG_SELECT_NOTES_NEAR_EDIT_CURSOR` | SWS/FNG: Select notes nearest edit cursor in active MIDI editor |  |  |
| `_FNG_APPLY_GROOVE` | SWS/FNG: Apply groove to selected media items (within 16th) |  |  |
| `_FNG_APPLY_GROOVE_32` | SWS/FNG: Apply groove to selected media items (within 32nd) |  |  |
| `_FNG_APPLY_MIDI_GROOVE_16` | SWS/FNG: Apply groove to selected MIDI notes in active MIDI editor (within 16th) |  |  |
| `_FNG_APPLY_MIDI_GROOVE_32` | SWS/FNG: Apply groove to selected MIDI notes in active MIDI editor (within 32nd) |  |  |
| `_FNG_GET_GROOVE` | SWS/FNG: Get groove from selected media items |  |  |
| `_FNG_GET_GROOVE_MIDI` | SWS/FNG: Get groove from selected MIDI notes in active MIDI editor |  |  |
| `_FNG_SAVE_GROOVE` | SWS/FNG: Save groove template to file |  |  |
| `_FNG_LOAD_GROOVE` | SWS/FNG: Load groove template from file |  |  |
| `_FNG_SHOW_GROOVE` | SWS/FNG: Show current groove template |  |  |
| `_FNG_GROOVE_MARKERS` | SWS/FNG: Toggle groove markers |  |  |
| `_FNG_GROOVE_MARKERS_2` | SWS/FNG: Toggle groove markers 2x |  |  |
| `_FNG_GROOVE_MARKERS_4` | SWS/FNG: Toggle groove markers 4x |  |  |
| `_FNG_GROOVE_MARKERS_8` | SWS/FNG: Toggle groove markers 8x |  |  |
| `_FNG_GROOVE_MARKER_START_CUR` | SWS/FNG: Set groove marker start to edit cursor |  |  |
| `_FNG_GROOVE_MARKER_START_BAR` | SWS/FNG: Set groove marker start to current bar |  |  |
| `_FNG_GROOVE_TOOL` | SWS/FNG: Show groove tool |  | off |
| `_FNG_APPLY_SEL_GROOVE` | SWS/FNG: Apply selected groove (use curent settings from opened groove tool) |  |  |
| `_FNG_CYCLE_CC_LANE` | SWS/FNG: Cycle through CC lanes in active MIDI editor |  |  |
| `_FNG_CYCLE_CC_LANE_KEEP_HEIGHT` | SWS/FNG: Cycle through CC lanes in active MIDI editor (keep lane heights constant) |  |  |
| `_FNG_SHOW_USED_CC_LANES` | SWS/FNG: Show only used CC lanes in active MIDI editor |  |  |
| `_FNG_HIDE_UNUSED_CC_LANES` | SWS/FNG: Hide unused CC lanes in active MIDI editor |  |  |
| `_FNG_TOP_CC_LANE` | SWS/FNG: Show only top CC lane in active MIDI editor |  |  |

## SWS/IX

| ID | Action | Mine | My state |
|---|---|---|---|
| `_IX_LABEL_PROC` | SWS/IX: Label processor |  |  |
| `_IX_PLAYLIST_IMPORT` | SWS/IX: Import m3u/pls playlist |  |  |

## SWS/NF

| ID | Action | Mine | My state |
|---|---|---|---|
| `_NF_ERASER_TOOL_NOSNAP` | SWS/NF: Eraser tool (marquee sel. items and time ignoring snap, cut on shortcut release) |  |  |
| `_NF_ERASER_TOOL` | SWS/NF: Eraser tool (marquee sel. items and time, cut on shortcut release) |  |  |
| `_NF_BYPASS_FX_EXCEPT_VSTI_FOR_SEL_TRACKS` | SWS/NF: Bypass FX (except VSTi) for selected tracks |  |  |
| `_NF_DISABLE_MULTICHAN_MTR_ALL` | SWS/NF: Disable multichannel metering (all tracks) |  |  |
| `_NF_DISABLE_MULTICHAN_MTR_SEL` | SWS/NF: Disable multichannel metering (selected tracks) |  |  |
| `_NF_ENABLE_MULTICHAN_MTR_ALL` | SWS/NF: Enable multichannel metering (all tracks) |  |  |
| `_NF_ENABLE_MULTICHAN_MTR_SEL` | SWS/NF: Enable multichannel metering (selected tracks) |  |  |
| `_NF_CYCLE_MIDI_RECORD_MODES` | SWS/NF: Cycle through MIDI recording modes |  |  |
| `_NF_CYCLE_TRACK_AUTOMATION_MODES` | SWS/NF: Cycle through track automation modes |  |  |
| `_NF_TOGGLERENDERSPEED_RT_NL` | SWS/NF: Toggle render speed (apply FX/render stems) realtime/not limited |  | off |
| `_NF_TOGGLE_OBEY_TRACK_HEIGHT_LOCK` | SWS/NF: Toggle obey track height lock in vertical zoom and track height actions |  | off |
| `_NF_TOGGLE_PLAY_STOP_PLAY_PAUSE` | SWS/NF: Toggle Play/stop (off) or Play/pause (on) |  | off |
| `_NF_PLAY_STOP_PLAY_PAUSE` | SWS/NF: Play/stop or Play/pause (obey 'SWS/NF: Toggle Play/stop or Play/pause' toggle state) |  |  |

## SWS/PADRE

| ID | Action | Mine | My state |
|---|---|---|---|
| `_PADRE_ENVLFO` | SWS/PADRE: Envelope LFO generator |  |  |
| `_PADRE_ENVPROC` | SWS/PADRE: Envelope processor |  |  |
| `_PADRE_SHRINK_128` | SWS/PADRE: Shrink selected items: -128 samples |  |  |
| `_PADRE_SHRINK_256` | SWS/PADRE: Shrink selected items: -256 samples |  |  |
| `_PADRE_SHRINK_512` | SWS/PADRE: Shrink selected items: -512 samples |  |  |
| `_PADRE_SHRINK_1024` | SWS/PADRE: Shrink selected items: -1024 samples |  |  |
| `_PADRE_SHRINK_2048` | SWS/PADRE: Shrink selected items: -2048 samples |  |  |

## SWS/SN

| ID | Action | Mine | My state |
|---|---|---|---|
| `_SN_FOCUS_MIDI_EDITOR` | SWS/SN: Focus MIDI editor |  |  |

## SWS/Shane

| ID | Action | Mine | My state |
|---|---|---|---|
| `_AUTORENDER` | SWS/Shane: Batch Render Regions |  |  |
| `_AUTORENDER_METADATA` | SWS/Shane: Autorender: Edit Project Metadata |  |  |
| `_AUTORENDER_OPEN_RENDER_PATH` | SWS/Shane: Autorender: Open Render Path |  |  |
| `_AUTORENDER_HELP` | SWS/Shane: Autorender: Show Instructions |  |  |
| `_AUTORENDER_PREFERENCES` | SWS/Shane: Autorender: Global Preferences |  |  |

## SWS/gofer

| ID | Action | Mine | My state |
|---|---|---|---|
| `_S&M_SPLIT10` | SWS/gofer: Split selected items at mouse cursor (obey snapping) |  |  |

## SWS/wol

| ID | Action | Mine | My state |
|---|---|---|---|
| `_WOL_SETVZOOMC_TRACKCVIEW` | SWS/wol: Options - Set "Vertical zoom center" to "Track at center of view" |  |  |
| `_WOL_SETVZOOMC_TOPVISTRACK` | SWS/wol: Options - Set "Vertical zoom center" to "Top visible track" |  |  |
| `_WOL_SETVZOOMC_LASTSELTRACK` | SWS/wol: Options - Set "Vertical zoom center" to "Last selected track" |  |  |
| `_WOL_SETVZOOMC_TRACKMOUSECUR` | SWS/wol: Options - Set "Vertical zoom center" to "Track under mouse cursor" |  |  |
| `_WOL_SETHZOOMC_EDITPLAYCUR` | SWS/wol: Options - Set "Horizontal zoom center" to "Edit cursor or play cursor (default)" |  |  |
| `_WOL_SETHZOOMC_EDITCUR` | SWS/wol: Options - Set "Horizontal zoom center" to "Edit cursor" |  |  |
| `_WOL_SETHZOOMC_CENTERVIEW` | SWS/wol: Options - Set "Horizontal zoom center" to "Center of view" |  |  |
| `_WOL_SETHZOOMC_MOUSECUR` | SWS/wol: Options - Set "Horizontal zoom center" to "Mouse cursor" |  |  |
| `_WOL_SETSELENVHDEF` | SWS/wol: Set selected envelope height to default |  |  |
| `_WOL_SETSELENVHMIN` | SWS/wol: Set selected envelope height to minimum |  |  |
| `_WOL_SETSELENVHMAX` | SWS/wol: Set selected envelope height to maximum |  |  |
| `_WOL_ADJSELENVH` | SWS/wol: Adjust selected envelope height (MIDI CC relative/mousewheel) |  |  |
| `_WOL_ADJSELENVHZCMA` | SWS/wol: Adjust selected envelope height, zoom center to middle arrange (MIDI CC relative/mousewheel) |  |  |
| `_WOL_ADJSELENVHZCMC` | SWS/wol: Adjust selected envelope height, zoom center to mouse cursor (MIDI CC relative/mousewheel) |  |  |
| `_WOL_ADJSELENVTRH` | SWS/wol: Adjust selected envelope or last touched track height (MIDI CC relative/mousewheel) |  |  |
| `_WOL_ADJSELENVTRHZCMA` | SWS/wol: Adjust selected envelope or last touched track height, zoom center to middle arrange (MIDI CC relative/mousewheel) |  |  |
| `_WOL_ADJSELENVTRHZCMC` | SWS/wol: Adjust selected envelope or last touched track height, zoom center to mouse cursor (MIDI CC relative/mousewheel) |  |  |
| `_WOL_ADJENVTRHMOUSE` | SWS/wol: Adjust envelope or track height under mouse cursor (MIDI CC relative/mousewheel) |  |  |
| `_WOL_ADJENVTRHMOUSEZCMC` | SWS/wol: Adjust envelope or track height under mouse cursor, zoom center to mouse cursor (MIDI CC relative/mousewheel) |  |  |
| `_WOL_TENEXTZENVTRL` | SWS/wol: Toggle enable extended zoom for envelopes in track lane |  | off |
| `_WOL_TENENVOLENVTRL` | SWS/wol: Toggle enable envelope overlap for envelopes in track lane |  | off |
| `_WOL_FENVOL` | SWS/wol: Force overlap for selected envelope in track lane in its track height |  |  |
| `_WOL_RESENVOLSET` | SWS/wol: Restore previous envelope overlap settings |  |  |
| `_WOL_HZOOMSELENVTIMESEL` | SWS/wol: Horizontal zoom selected envelope in time selection |  |  |
| `_WOL_FZOOMSELENVTIMESEL` | SWS/wol: Full zoom selected envelope in time selection |  |  |
| `_WOL_FZOOMSELENVUPHTIMESEL` | SWS/wol: Full zoom selected envelope (in media lane only) to upper half in time selection |  |  |
| `_WOL_FZOOMSELENVLOHTIMESEL` | SWS/wol: Full zoom selected envelope (in media lane only) to lower half in time selection |  |  |
| `_WOL_VZOOMSELENVUPH` | SWS/wol: Vertical zoom selected envelope (in media lane only) to upper half |  |  |
| `_WOL_VZOOMSELENVLOH` | SWS/wol: Vertical zoom selected envelope (in media lane only) to lower half |  |  |
| `_WOL_SAVEHSELENVSLOT1` | SWS/wol: Save height of selected envelope, slot 1 |  |  |
| `_WOL_SAVEHSELENVSLOT2` | SWS/wol: Save height of selected envelope, slot 2 |  |  |
| `_WOL_SAVEHSELENVSLOT3` | SWS/wol: Save height of selected envelope, slot 3 |  |  |
| `_WOL_SAVEHSELENVSLOT4` | SWS/wol: Save height of selected envelope, slot 4 |  |  |
| `_WOL_SAVEHSELENVSLOT5` | SWS/wol: Save height of selected envelope, slot 5 |  |  |
| `_WOL_SAVEHSELENVSLOT6` | SWS/wol: Save height of selected envelope, slot 6 |  |  |
| `_WOL_SAVEHSELENVSLOT7` | SWS/wol: Save height of selected envelope, slot 7 |  |  |
| `_WOL_SAVEHSELENVSLOT8` | SWS/wol: Save height of selected envelope, slot 8 |  |  |
| `_WOL_APPHSELENVSLOT1` | SWS/wol: Apply height to selected envelope, slot 1 |  |  |
| `_WOL_APPHSELENVSLOT2` | SWS/wol: Apply height to selected envelope, slot 2 |  |  |
| `_WOL_APPHSELENVSLOT3` | SWS/wol: Apply height to selected envelope, slot 3 |  |  |
| `_WOL_APPHSELENVSLOT4` | SWS/wol: Apply height to selected envelope, slot 4 |  |  |
| `_WOL_APPHSELENVSLOT5` | SWS/wol: Apply height to selected envelope, slot 5 |  |  |
| `_WOL_APPHSELENVSLOT6` | SWS/wol: Apply height to selected envelope, slot 6 |  |  |
| `_WOL_APPHSELENVSLOT7` | SWS/wol: Apply height to selected envelope, slot 7 |  |  |
| `_WOL_APPHSELENVSLOT8` | SWS/wol: Apply height to selected envelope, slot 8 |  |  |
| `_WOL_SELTREXCFOLDPAR` | SWS/wol: Select all tracks except folder parents |  |  |
| `_WOL_PUTSELENVINMEDIALANE` | SWS/wol: Put selected envelope in media lane |  |  |
| `_WOL_PUTSELENVINENVLANE` | SWS/wol: Put selected envelope in envelope lane |  |  |

## Script

| ID | Action | Mine | My state |
|---|---|---|---|
| `_RSffdf2aba95900b4125edea48fe44f4963f240ce8` | Script: play.lua | **Space** |  |
| `_RS00e84f626e98ffb26e45a746e86de746e2935b18` | Script: mute.lua | **M** |  |
| `_RS89cd89870caf1c4a05a153b97aadbcd9e40db89d` | Script: solo.lua | **S** |  |
| `_RS9ee8565f2e9e91adf8138bac862092c91c681f91` | Script: new-track.lua | **Ctrl+T** |  |
