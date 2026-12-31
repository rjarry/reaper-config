# Options menu

[Index](README.md)

- [Options > Overlapping recording behavior](#options--overlapping-recording-behavior)
- [Options > Take behavior](#options--take-behavior)
- [Options > Ripple edit settings](#options--ripple-edit-settings)
- [Options > Item and track media/razor edit grouping](#options--item-and-track-mediarazor-edit-grouping)
- [Options > Snap/grid](#options--snapgrid)
  - [Snap/grid settings](#snapgrid-settings)
- [Options > Locking](#options--locking)
  - [Lock settings](#lock-settings)
- [Options > Envelope points](#options--envelope-points)
- [Options > Automation items](#options--automation-items)
- [Options > Razor edits](#options--razor-edits)
- [Options > Peaks display mode](#options--peaks-display-mode)
  - [Peaks display settings](#peaks-display-settings)
- [Options > External Timecode Synchronization](#options--external-timecode-synchronization)
  - [External timecode synchronization](#external-timecode-synchronization)
- [Options > Themes](#options--themes)
- [Options > Layouts](#options--layouts)
- [Items at the top level of the menu](#items-at-the-top-level-of-the-menu)
  - [Metronome and pre-roll settings](#metronome-and-pre-roll-settings)

The menu in its order, followed by the windows it opens. Numbers are action IDs. "My shortcut" is only given when it differs.

## Options > Overlapping recording behavior

| Option | Action | Default | Mine | Shortcut | My shortcut | Description |
|---|---|---|---|---|---|---|
| Do not add lanes | 43153 | on |  |  |  | New takes go in the lanes that exist. |
| Add lanes (new lanes play exclusively) | 43152 | off |  |  |  | Each recording adds a lane, only the newest one is heard. |
| Add lanes in layers (multiple lanes play at once) | 43151 | off |  |  |  | Each recording adds a lane, all of them are heard. |
| Split existing items and add takes (default) | 41330 | on |  |  |  | Splits the items that are there and adds the recording as a new take. |
| Trim existing items (tape mode) | 41186 | off |  |  |  | Erases what is under the recording, like a tape. |
| Add media items in layers | 42677 | off |  |  |  | Puts the recording over what is there, both are heard. |
| Loop recording always adds takes | 40114 | off |  |  |  | Loop recording makes takes even in the other two modes. |

## Options > Take behavior

| Option | Action | Default | Mine | Shortcut | My shortcut | Description |
|---|---|---|---|---|---|---|
| Display empty takes | 41346 | on |  |  |  | Shows takes without content, for example recordings that started late. |
| Allow selecting empty takes | 41355 | on |  |  |  | These empty takes can be chosen. |
| Select takes for all selected items when clicking take | 40249 | off |  |  |  | A click on a take also changes the take of the other selected items. |

## Options > Ripple edit settings

| Option | Action | Default | Mine | Shortcut | My shortcut | Description |
|---|---|---|---|---|---|---|
| Ripple when editing media item edges | 43475 | off |  |  |  | Changing the edge of an item also shifts what follows. |
| Ripple per-track affects each track lane separately | 43467 | off |  |  |  | Each fixed lane of a track is shifted on its own. |
| Ripple all affects tempo map | 42011 | off |  |  |  | Tempo changes move with ripple edits on all tracks. |
| Ripple all affects regions/markers | 43690 | on |  |  |  | Regions and markers move with ripple edits on all tracks. |
| Ripple all affects envelopes on all tracks | 43567 | on |  |  |  | Envelopes of tracks without items move too. |
| Add envelope edge points when ripple editing or inserting time | 40649 | on |  |  |  | Adds points at the edges, to keep the values around the edit. |

## Options > Item and track media/razor edit grouping

| Option | Action | Default | Mine | Shortcut | My shortcut | Description |
|---|---|---|---|---|---|---|
| Enable item and track media/razor edit grouping | 1156 | on |  | Alt+Shift+G |  | Edits of an item or track apply to its group. |
| Selecting one item selects group | 41156 | on |  |  |  | A click on an item selects its whole group. |
| Track media/razor edit grouping affects items that are enclosed by the edited item | 43639 | off |  |  |  | Group edits apply to items of other tracks that are inside of the edited item. |
| Track media/razor edit grouping affects items that start and end at the same time | 42788 | on |  |  |  | Group edits apply to items of other tracks with the same start and end. |
| Track media/razor edit grouping affects items that start or end at the same time | 43638 | off |  |  |  | Group edits apply to items of other tracks with the same start or the same end. |
| Automatically group all tracks for media/razor editing | 42580 | off |  |  |  | All tracks behave as one group for edits. |
| Automatically group selected tracks for media/razor editing | 42581 | off |  |  |  | The selected tracks behave as one group for edits. |
| Automatically group folder/child tracks for media/razor editing | 43725 | off |  |  |  | A folder and its tracks behave as one group for edits. |
| Automatically group folder sibling tracks for media/razor editing | 43734 | off |  |  |  | The tracks of a same folder behave as one group for edits. |
| Track Group Manager... | 40327 | off |  |  |  | Window with the list of track groups. |
| Track Grouping Matrix... | 40768 | off |  | Ctrl+Alt+G |  | Window with the parameters shared by each group: volume, mute, solo, edits... |

## Options > Snap/grid

| Option | Action | Default | Mine | Shortcut | My shortcut | Description |
|---|---|---|---|---|---|---|
| Enable snapping | 1157 | on |  | Alt+S |  | What is moved sticks to the grid, items or markers. |
| Show grid | 40145 | on |  | Alt+G |  | Shows the lines of the grid. |
| Snap/grid settings... | 40071 |  |  | Alt+L |  | Opens the window described below. |

### Snap/grid settings

| Setting | Default | Mine | Description |
|---|---|---|---|
| Show grid | on |  | Shows the lines of the grid. |
| Grid line spacing | 1/4 |  | Length between two lines, in notes, frames or measures. Choices: Frame; Measure; Metronome; 1/128; 1/64; 1/32T; 1/32; 1/16T; 1/16; 1/8T; 1/8; 1/4T; 1/4; 1/2; 1; 2; 4. |
| Grid lines: minimum (pixels) | 8 | **18** | Lines that would be closer are hidden. |
| Swing grid | off |  | Moves every other line, for a shuffle feel. |
| Swing grid (%) | 0 |  | Strength of the swing, from -100 to 100. |
| Adjust items when changing swing | off |  | Moves items along with the grid. |
| Adjust items when changing swing: which | all |  | All the items or only the selected ones. Choices: all; selected. |
| Enable snapping | on |  | What is moved sticks to the targets below. |
| Snap relative to grid | off |  | Moves by steps of the grid and keeps the offset of items. |
| Snap distance (pixels) | 4 |  | Distance from which a target attracts. |
| Snap to selection/markers/cursor: media items | on |  | Items stick to markers, cursor and selection. |
| Snap to selection/markers/cursor: selection | on |  | The time selection sticks to markers and cursor. |
| Snap to selection/markers/cursor: cursor | on |  | The edit cursor sticks to markers and selection. |
| Snap to grid: media items | on |  | Items stick to the grid. |
| Snap to grid: selection | on |  | The time selection sticks to the grid. |
| Snap to grid: cursor | on |  | The edit cursor sticks to the grid. |
| Grid snap settings follow grid visibility | on |  | Only the lines that are visible attract. |
| Snap to grid at any distance | on |  | Positions are always on the grid. Off: only when closer than the snap distance. |
| Grid snap spacing | 1/4 |  | Spacing used to snap, when it does not follow the visible grid. Choices: Frame; Measure; 1/128; 1/64; 1/32T; 1/32; 1/16T; 1/16; 1/8T; 1/8; 1/4T; 1/4; 1/2; 1; 2; 4. |
| Grid snap spacing: minimum (pixels) | 8 |  | Lines that would be closer do not attract. |
| Snap to media items, take markers: cursor | off |  | The edit cursor sticks to the edges of items. |
| Snap to media items, take markers: selection | off |  | The time selection sticks to the edges of items. |
| Media items snap at | Only snap at start/snap offset |  | Part of the item that sticks: the closest to the mouse, its start, or both ends. Choices: Mouse-position dependent; Only snap at start/snap offset; Snap both start/end. |
| Snap media items to nearby media items | on |  | Items stick to the edges of items on the tracks around. |
| Snap to nearby media items: tracks away | 0 |  | Number of tracks above and below. 0: only the same track. |
| Snap media items to media items in other fixed lanes | off |  | Also uses the items of the other lanes. |
| Snap media items apart | off |  | Keeps a fixed gap between items. |
| Snap media items apart by | 0:02.000 |  | Length of this gap. |
| Snap fixed lane comp areas to media items | on |  | Comp areas stick to the edges of the takes. |
| Snap automation items to: media items | on |  | Automation items stick to items. |
| Snap automation items to: automation items | on |  | Automation items stick to each other. |
| Snap razor edits to: media items | off |  | Razor edit areas stick to items. |
| Snap razor edits to: automation items | off |  | Razor edit areas stick to automation items. |
| Snap to project sample rate | off |  | Positions are whole samples. |
| Snap media item edges to source media start/end | on |  | The edge of an item sticks to the end of its file. |
| Force selections to be multiples of | off |  | The length of time selections is rounded. |
| Force selections to be multiples of: length | 1 |  | Unit of this rounding. Choices: Frame; 1/128; 1/64; 1/32T; 1/32; 1/16T; 1/16; 1/8T; 1/8; 1/4T; 1/4; 1/2; 1; 2; 4. |
| Use the same grid division in arrange view and MIDI editor | off |  | Changing one changes the other. |

## Options > Locking

| Option | Action | Default | Mine | Shortcut | My shortcut | Description |
|---|---|---|---|---|---|---|
| Locking enabled | 1135 | off |  | L | **none** | Protects the elements chosen in the locking settings. |
| Locking settings... | 40277 |  |  | Shift+L |  | Opens the window described below. |

### Lock settings

| Setting | Default | Mine | Description |
|---|---|---|---|
| Enable locking | off |  | Turns on the protections that are checked below. |
| Time selection | on |  | The time selection cannot be changed. |
| Loop points | off |  | The loop region cannot be changed. |
| Items (full) | off |  | Items cannot be changed at all. |
| Items (prevent left/right movement) | off |  | Items keep their position but can change track. |
| Items (prevent up/down movement) | off |  | Items keep their track but can move in time. |
| Item edges | off |  | Items keep their length. |
| Item fade/volume handles | off |  | Fades and volumes of items cannot be changed. |
| Item stretch markers | off |  | Stretch markers cannot be moved. |
| Take envelopes | off |  | Envelopes of takes cannot be changed. |
| Track envelopes | off |  | Envelopes of tracks cannot be changed. |
| Regions | off |  | Regions cannot be moved. |
| Markers | off |  | Markers cannot be moved. |
| Time signature markers | off |  | Tempo and time signature markers cannot be moved. |

## Options > Envelope points

| Option | Action | Default | Mine | Shortcut | My shortcut | Description |
|---|---|---|---|---|---|---|
| Move envelope points with media items | 40070 | on |  |  |  | Track envelopes move with the items above them. |
| Move take envelope points when moving media item contents | 43636 | on |  |  |  | Envelopes of a take move with its content. |
| Envelope point selection follows time selection | 41576 | off |  |  |  | A time selection selects the envelope points inside of it. |
| Add edge points when moving envelope points with items | 40648 | on |  |  |  | Adds points at the edges of moved items, to keep the values around them. |
| Add edge points when ripple editing or inserting time | 40649 | on |  |  |  | Adds points at the edges, to keep the values around the edit. |
| Add edge points when moving multiple envelope points | 42030 | off |  |  |  | Does the same when several points are moved. |
| Preserve trailing values when recording automation | 42640 | on |  |  |  | Keeps the value that follows the end of a recorded automation. |
| Reduce envelope point data when recording or drawing automation | 40650 | on |  |  |  | Removes the points that are not needed. |

## Options > Automation items

| Option | Action | Default | Mine | Shortcut | My shortcut | Description |
|---|---|---|---|---|---|---|
| Bypass underlying envelopes outside of automation items | 42213 | off |  |  |  | The envelope has no effect outside of its automation items. |
| Automation items do not attach to the underlying envelope | 42203 | on |  |  |  | There can be a jump between an item and the envelope. |
| Automation items attach to the underlying envelope on the right side | 42204 | off |  |  |  | The envelope continues from the last value of the item. |
| Automation items attach to the underlying envelope on both sides | 42205 | off |  |  |  | The envelope is joined to both ends of the item. |
| Chase non-FX envelopes to automation items when underlying envelope is bypassed | 42344 | on |  |  |  | Between items, keeps the value of the last one. Only used when the envelope is bypassed. |

## Options > Razor edits

| Option | Action | Default | Mine | Shortcut | My shortcut | Description |
|---|---|---|---|---|---|---|
| Razor edits in media item lane affect all track envelopes | 42459 | off |  |  |  | An area drawn on items also includes the envelopes of the track. |
| Razor edits on collapsed fixed lane tracks affect all lanes | 42601 | on |  |  |  | An area includes all the lanes when the track only shows one. |
| Razor edits on small fixed lane tracks affect all lanes | 43097 | off |  |  |  | An area includes all the lanes when the track is small. |

## Options > Peaks display mode

| Option | Action | Default | Mine | Shortcut | My shortcut | Description |
|---|---|---|---|---|---|---|
| Normal peaks | 42301 | on |  |  |  | Simple waveform. |
| Spectral peaks | 42073 | off |  |  |  | Waveform colored by frequency. |
| LUFS-M peaks (momentary loudness) | 43145 | off |  |  |  | Waveform replaced by the loudness over 0.4 s. |
| LUFS-S peaks (short-term loudness) | 43147 | off |  |  |  | Waveform replaced by the loudness over 3 s. |
| Normal peaks + LUFS-M graph | 43146 | off |  |  |  | Waveform with a curve of the loudness over 0.4 s. |
| Normal peaks + LUFS-S graph | 43148 | off |  |  |  | Waveform with a curve of the loudness over 3 s. |
| Spectral peaks + LUFS-M graph | 43207 | off |  |  |  | Colored waveform with a curve of the loudness over 0.4 s. |
| Spectral peaks + LUFS-S graph | 43208 | off |  |  |  | Colored waveform with a curve of the loudness over 3 s. |
| Spectrogram | 42294 | off |  |  |  | Frequencies over time, for spectral edits. |
| Normal peaks + spectrogram | 42295 | off |  |  |  | Waveform and spectrogram. |
| Spectral peaks + spectrogram | 43209 | off |  |  |  | Colored waveform and spectrogram. |
| Scale peaks by square root (half of range is 12dB rather than 6dB) | 42306 | off |  |  |  | Enlarges low levels. |
| Rectify peaks | 42307 | off |  |  |  | Only draws the upper half of the waveform. |
| Force mono peaks | 42626 | off |  |  |  | Draws one waveform for stereo files. |
| Peaks Display Settings | 42074 | off |  |  |  | Opens the window described below. |

### Peaks display settings

| Setting | Default | Mine | Description |
|---|---|---|---|
| Display zoom (dB) | 0.0 |  | Enlarges waveforms without changing the sound. |
| Display mode | Normal peaks |  | The same choices as in the menu. Choices: Normal peaks; Spectral peaks; LUFS-M peaks (momentary loudness); LUFS-S peaks (short-term loudness); Normal peaks + LUFS-M graph; Normal peaks + LUFS-S graph; Spectral peaks + LUFS-M graph; Spectral peaks + LUFS-S graph; Spectrogram; Normal peaks + spectrogram; Spectral peaks + spectrogram. |

## Options > External Timecode Synchronization

| Option | Action | Default | Mine | Shortcut | My shortcut | Description |
|---|---|---|---|---|---|---|
| Synchronization enabled | 40620 | off |  |  |  | Playback follows a timecode received from another device. |
| Synchronization settings... | 40619 |  |  |  |  | Opens the window described below. |

### External timecode synchronization

| Setting | Default | Mine | Description |
|---|---|---|---|
| Enable synchronization to timecode | off |  | Follows the timecode received on the input below. |
| Synchronize: playback | on |  | Applies it when playing. |
| Synchronize: recording | on |  | Applies it when recording. |
| Use input | (empty) |  | Audio or MIDI input that receives LTC, MTC, SPP or MIDI clock. The list is empty in the sandbox, which has no devices. |
| Start playback on valid timecode when stopped | off |  | REAPER starts by itself when timecode arrives. |
| Freewheel on missing time code for up to (ms) | 300 |  | Keeps playing during short interruptions. 0: forever. |
| Synchronize by seeking ahead (ms) | 1000 |  | Time taken to prepare the start. |
| Re-synchronize if drift exceeds (ms) | 100 |  | Jumps to the right position when the difference is larger. |
| Skip/drop frames if drift exceeds (ms) | 40 |  | Corrects smaller differences. |
| Offset incoming timecode by (ms) | 0.00 |  | Constant added to the timecode. |
| Display flashing notification window when waiting for sync | on |  | Shows that a recording is waiting for timecode. |
| Recording: lack of time code after (ms) | 0 |  | Time without timecode before the action on its right. 0: never. |
| Recording: action on lack of time code | Stop recording |  | What to do then. Choices: Stop recording; Re-sync recording. |
| Recording: drift exceeds (ms) | 0 |  | Difference that starts the action on its right. 0: never. |
| Recording: action on drift | Stop recording |  | What to do then. Choices: Stop recording; Re-sync recording. |

## Options > Themes

| Option | Action | Default | Mine | Shortcut | My shortcut | Description |
|---|---|---|---|---|---|---|
| Theme Adjuster / Color Controls | 42234 | off |  |  |  | Opens the script that changes the parameters of the theme, see [Themes](README.md#themes). |
| Default | 45501 | on | **off** |  |  | Theme of REAPER 7. |
| Default_6.0 | 45502 |  |  |  |  | Theme of REAPER 6. |
| Classic_1.x | 45500 |  |  |  |  | Theme of REAPER 1. |
| Logic |  | not installed | **on** |  |  | My theme, see [Themes](README.md#themes). |

## Options > Layouts

| Option | Action | Default | Mine | Shortcut | My shortcut | Description |
|---|---|---|---|---|---|---|
| Default Layout | 48500 | on |  |  |  | Layout of tracks for screens of any resolution. |
| Transport | 48501+ | Layout default |  |  |  | Layout of this part of the window for all the project. Choices: Layout default, 150%_A, 200%_A, 50%_A, 75%_A, A. The ones with a percentage have a fixed size for screens of this scale. |
| Envelope Panel | 48501+ | Layout default |  |  |  | Layout of this part of the window for all the project. Choices: Layout default, 150%_A, 200%_A, 50%_A, 75%_A, A. The ones with a percentage have a fixed size for screens of this scale. |
| Master Mixer Panel | 48501+ | Layout default |  |  |  | Layout of this part of the window for all the project. Choices: Layout default, 150%_A, 200%_A, 50%_A, 75%_A, A. The ones with a percentage have a fixed size for screens of this scale. |
| Mixer Panel | 48501+ | Layout default |  |  |  | Layout of this part of the window for all the project. Choices: Layout default, 150%_A, 150%_B, 150%_C, 200%_A, 200%_B, 200%_C, 50%_A, 50%_B, 50%_C, 75%_A, 75%_B, 75%_C, A, B, C. The ones with a percentage have a fixed size for screens of this scale. |
| Master Track Panel | 48501+ | Layout default |  |  |  | Layout of this part of the window for all the project. Choices: Layout default, 150%_A, 200%_A, 50%_A, 75%_A, A. The ones with a percentage have a fixed size for screens of this scale. |
| Track Panel | 48501+ | Layout default |  |  |  | Layout of this part of the window for all the project. Choices: Layout default, 150%_A, 150%_B, 150%_C, 200%_A, 200%_B, 200%_C, 50%_A, 50%_B, 50%_C, 75%_A, 75%_B, 75%_C, A, B, C. The ones with a percentage have a fixed size for screens of this scale. |

## Items at the top level of the menu

| Option | Action | Default | Mine | Shortcut | My shortcut | Description |
|---|---|---|---|---|---|---|
| Record mode: normal | 40252 | on |  |  |  | Records normally until playback stops. |
| Record mode: time selection auto punch | 40076 | off |  |  |  | Only records inside of the time selection. |
| Record mode: auto-punch selected items | 40253 | off |  |  |  | Only records over the selected items. |
| Offset overlapping media items vertically | 40507 | off |  |  |  | Shifts items that overlap, so that all of them are visible. |
| Auto-crossfade media items when editing | 40041 | on |  | Alt+X |  | Makes a crossfade when items overlap. |
| Trim content behind media items when editing | 41117 | off | **on** |  |  | Moving an item over another one removes the part that is covered, as in Logic. |
| Always trim content behind razor edits | 42421 | on |  |  |  | Does the same when a razor edit area is moved. |
| Show all takes (when room) | 40435 | on |  | Ctrl+L |  | Shows all takes of an item one above the other instead of only the active one. |
| Ripple edit per-track | 41990 | off |  |  |  | Deleting, moving or inserting shifts what follows on the same track. |
| Ripple edit all tracks | 41991 | off |  |  |  | Deleting, moving or inserting shifts what follows on all tracks. |
| Loop points linked to time selection | 40621 | on | **off** |  |  | The loop region and the time selection are always the same. |
| Metronome enabled | 40364 | off |  |  | **K** | Clicks during playback and recording. |
| Metronome/pre-roll settings... | 40363 |  |  |  |  | Opens the window described below. |
| Solo in front | 40745 | off |  |  |  | Solo lowers the other tracks instead of muting them. |
| Pre-fader track metering | 42076 | off |  |  |  | Meters show the level before the fader. |
| Show FX inserts in TCP (when size permits) | 40302 | off |  |  |  | Lists the effects on the track panels. |
| Show sends in TCP (when size permits) | 40677 | off |  |  |  | Lists the sends on the track panels. |
| Allow empty slots in TCP/MCP FX lists | 40147 | off |  |  |  | Effects can be moved to any slot of the lists, leaving holes. |
| Allow reordering/empty slots in TCP/MCP send lists | 42803 | on |  |  |  | Sends can be moved to any slot of the lists. |
| Automatically scroll view during playback | 40036 | on |  |  |  | The view follows the play cursor. |
| Continuous scrolling | 41817 | off |  |  |  | The play cursor stays in the center and the tracks move under it. |
| Smooth seeking (seeks at end of measure) | 40390 | off |  |  |  | Playback finishes the measure before it jumps. |
| Chase MIDI note-on/CC/PC/pitch in project playback | 41992 | on |  |  |  | Notes and controllers that started before the play position are sent when playback starts. |
| Show REAPER resource path in explorer/finder... | 40027 |  |  |  |  | Opens the folder of the settings of REAPER. |
| Customize menus/toolbars... | 1528 |  |  |  |  | Opens the editor of menus and toolbars, see [Menus and toolbars](menus-toolbars.md). |
| Preferences... | 40016 |  |  | Ctrl+P |  | Opens the preferences, see [Preferences](README.md#preferences). |

### Metronome and pre-roll settings

| Setting | Default | Mine | Description |
|---|---|---|---|
| Enable metronome | off |  | The same as the option of the menu. |
| Run metronome during playback | on |  | Clicks when playing. |
| Count-in before playback | off |  | Counts some measures before playing. |
| Run metronome during recording | on |  | Clicks when recording. |
| Count-in before recording | off | **on** | Counts some measures before recording. |
| Count-in measures | 2 | **1** | Length of the count-in. |
| Start count-in at start of measure | off |  | Counts whole measures when the cursor is in the middle of one. |
| Beat multiplier | 1x |  | Clicks more or less often than the beats. Choices: 0.5x; 1x; 2x; 4x. |
| Click pattern | ABBB |  | Sound of each beat: A for the accent, B, C and D for others, and dots for silence. |
| Project grid follows metronome click pattern | off |  | The strong lines of the grid follow the accents. |
| Metronome volume (dB) | -12.0 |  | Level of the click. |
| Relative gain of click BCD (dB) | -6.0 |  | Level of the other beats compared to the accent. |
| Sample A | (empty) |  | Audio file of the sound A. |
| Frequency A (Hz) | 1760 |  | Pitch of the sound A when it has no file. |
| Source of A | frequency |  | Plays the audio file or a tone made by REAPER. Choices: audio file; frequency. |
| Sample B | (empty) |  | Audio file of the sound B. |
| Frequency B (Hz) | 880 |  | Pitch of the sound B when it has no file. |
| Source of B | frequency |  | Plays the audio file or a tone made by REAPER. Choices: audio file; frequency. |
| Sample C | (empty) |  | Audio file of the sound C. |
| Frequency C (Hz) | 660 |  | Pitch of the sound C when it has no file. |
| Source of C | frequency |  | Plays the audio file or a tone made by REAPER. Choices: audio file; frequency. |
| Sample D | (empty) |  | Audio file of the sound D. |
| Frequency D (Hz) | 440 |  | Pitch of the sound D when it has no file. |
| Source of D | frequency |  | Plays the audio file or a tone made by REAPER. Choices: audio file; frequency. |
| Shape when not using samples | Sine |  | Wave of the clicks made by REAPER. Choices: Sine; Triangle; Square; Sine + Square. |
| Length when not using samples (ms) | 4 |  | Length of these clicks. |
| Pre-roll measures | 2 |  | Length of what is played before the start position. |
| Pre-roll before playback | off |  | Starts earlier when playing. |
| Pre-roll before recording | off |  | Starts earlier when recording. |
| Start pre-roll at start of measure | on |  | Rounds the pre-roll to whole measures. |
