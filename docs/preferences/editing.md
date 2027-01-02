# Preferences: Editing Behavior

[Index](../README.md)

- [Editing Behavior](#editing-behavior)
  - [Transient detection](#transient-detection)
- [Editing Behavior > Envelope Display](#editing-behavior--envelope-display)
- [Editing Behavior > Automation](#editing-behavior--automation)
- [Editing Behavior > Media Item Locking](#editing-behavior--media-item-locking)
- [Editing Behavior > Automation Items](#editing-behavior--automation-items)
- [Editing Behavior > Fixed Lane Comping](#editing-behavior--fixed-lane-comping)
- [Editing Behavior > Mouse](#editing-behavior--mouse)
- [Editing Behavior > Mouse Modifiers](#editing-behavior--mouse-modifiers)
- [Editing Behavior > MIDI Editor](#editing-behavior--midi-editor)
- [Editing Behavior > Spectral Edits](#editing-behavior--spectral-edits)

## Editing Behavior

| Setting | Default | Mine | Key (bit) | Description |
|---|---|---|---|---|
| Move edit cursor on: time selection change | off | **on** | `itemclickmovecurs` (4) | The edit cursor (where playback will begin) moves to the start of the time selection when you change the time selection. |
| Move edit cursor on: razor edit change | off |  | `itemclickmovecurs` (512) | The edit cursor (where playback will begin) moves to the start of the razor edit when you create the razor edit or move it without contents. |
| Move edit cursor on: pasting/inserting media | on |  | `itemclickmovecurs` (8) | The edit cursor (where playback will begin) moves to the mouse when pasting or inserting media items. |
| Move edit cursor on: clicking fixed lane comp area | off |  | `itemclickmovecurs` (1024) | The edit cursor (where playback will begin) moves to start of the fixed lane comp area when you click the area. |
| Move edit cursor to end of recorded items on record stop | off |  | `itemclickmovecurs` (16) | The edit cursor (where playback will begin) moves to the end of newly recorded items when recording stops. |
| Link loop points to time selection | on | **off** | `locklooptotime` (1) | Time selection and loop points can be linked, or unlinked so that they can be set or cleared independently. |
| Clear loop points on click in ruler | off |  | `itemclickmovecurs` (32) | Loop points are cleared using the escape key, or optionally by single-clicking in the ruler/timeline area. |
| Clear time selection when edit cursor moves on click in arrange view | off | **on** | `itemclickmovecurs` (64) | The time selection is cleared using the escape key, or optionally whenever a mouse click in the arrange view moves the edit cursor. |
| Minimum time selection/loop/razor edit length (pixels) | 0 |  | `minlooppx` | Constrain the mouse-edited time selection, loop, and razor edit length to a minimum pixel size. |
| Tab through MIDI notes | off |  | `tabtotransflag` (1) | Tab-to-transient can ignore MIDI items, or consider MIDI notes as transients. |
| Treat media item edges as transients | off |  | `tabtotransflag` (16) | Tab-to-transient can tab past media item edges, or consider media item edges as transients. |
| Clear existing media item/envelope selection when creating razor edit area | off |  | `areasel` (4) | When creating a razor edit area, existing media item and envelope selection can be cleared, or preserved. |
| Allow dual trim (edit shared media item edges) only if both items are selected | off |  | `relativeedges` (32) | Media item edges between adjacent items can trim both items at once. This behavior can be restricted so both items are edited only if both are selected. |
| Crossfades stay together during fade edits when trim content behind media items is enabled | off |  | `splitautoxfade` (4) | When auto-crossfades (toolbar button) are disabled, normally editing a crossfade will cause the fade-in and fade-out to separate. |
| Automatically delete empty tracks created by dragging items below the last track and back | on |  | `itemclickmovecurs` (128) | Tracks that are automatically created when dragging media into empty space below the last track can be automatically deleted if not used. |
| Dragging the source start offset of the active take adjusts the offset for all takes | off |  | `relativeedges` (128) | When using mouse modifiers like "Move item contents", the edit can be applied to only the take being edited, or to all takes in the same media item. |
| If no items are selected, some split/trim/delete actions affect all items at the edit cursor | on |  | `relativeedges` (256) | Actions to split, trim, or delete media items can affect all media items that intersect the edit cursor, if no media items are selected. |
| Stretching razor edit area adds stretch markers to audio items | on |  | `areasel` (1) | When stretching a razor edit area edge that falls within an audio media item, either stretch markers can be added, or the item can be split. |
| Normalize actions affect all takes within a media item | off |  | `relativeedges` (16384) | Actions to normalize media items affect only the active take by default, but can affect all takes within the media item. |
| Automatically zoom to time selection when running sample edit actions | off |  | `relativeedges` (262144) | Actions like "Sample edits: Set sample values to zero" can automatically zoom in, to enable sample editing with the mouse if needed. |
| Automatically select regions/markers when navigating via action or Jump To Time dialog | off |  | `rulerlayout` (2) | Actions like "Go to next marker" or jumping via Jump To Time dialog can automatically select the region/marker that is navigated to. |
| Take marker ranking levels | 3 up, 1 down |  | `itemranks` | Take markers can be up-ranked or down-ranked. The maximum number of ranking levels is set here. Choices: 5 up, 1 down; 4 up, 1 down; 3 up, 1 down; 2 up, 1 down; 1 up, 1 down; 5 up, 0 down; 4 up, 0 down; 3 up, 0 down; 2 up, 0 down; 1 up, 0 down. |
| Up/down/cycle actions skip 'no ranking' | on |  | `itemranks` (256) | Actions to up-rank, down-rank, or cycle through rankings can either include or skip setting the take to have no ranking. |

### Transient detection

Window of the "Adjust sensitivity..." button of this page.

| Setting | Default | Mine | Key (bit) | Description |
|---|---|---|---|---|
| Sensitivity (%) | 50.0 |  | `transientsensitivity` | *How easily a change of level counts as an attack.* |
| Threshold (dB) | -24.0 |  | `transientthreshold` | *Attacks below this level are ignored.* |
| Use zero crossings | off |  |  | *Moves positions to where the waveform is at zero.* |
| Display threshold in media items while this window is open | off |  |  | *Shows the threshold over waveforms.* |
| Media item selection follows tab-to-transient | off |  |  | *Tab selects the item it goes to.* |
| Move by at least 1 pixel when navigating by transients | off |  |  | *Tab never stays in place when zoomed out.* |

## Editing Behavior > Envelope Display

| Setting | Default | Mine | Key (bit) | Description |
|---|---|---|---|---|
| Volume envelope range | -inf..+6dB |  | `volenvrange` | Decibel range of volume envelopes, from the bottom to the top of the envelope. Choices: -inf..+0dB; -inf..+6dB; -inf..+12dB; -inf..+24dB. |
| Default pitch envelope range (semitones) | 3 |  | `pitchenvrange` | The default display range of per-take pitch envelopes. A value of 3 means the envelope range is -3 to +3 semitones. This can be overridden per-project. |
| Default pitch envelope snap | Off |  | `pitchenvrange` | Per-take pitch envelope points can be snapped to semitones, or fractional semitones. Choices: Off; 1 semitone; 50 cents; 25 cents; 10 cents; 5 cents; 1 cents. |
| Default tempo envelope range: minimum (bpm) | 40 |  | `tempoenvmin` | The default display range for the tempo map envelope. This can be overridden per-project. |
| Default tempo envelope range: maximum (bpm) | 280 |  | `tempoenvmax` | The default display range for the tempo map envelope. This can be overridden per-project. |
| Default tempo envelope snap | Off |  | `tempoenvsnap` | The tempo map envelope points can be snapped to whole beats per minute, or fractional beats per minute. Choices: Off; 1 bpm; 0.5 bpm; 0.25 bpm; 0.1 bpm. |
| Show new envelopes in separate envelope lanes | on |  | `envlanes` (1) | Display newly created automation envelopes in separate lanes, as opposed to drawing the envelope over the media lane. |
| When drawn over media, overlap envelopes if small | off |  | `env_ol_minh` | Envelopes are not normally drawn overlaid over one another. When drawing envelopes over media, overlay them if they would otherwise be too small. |
| Overlap envelopes if each is less than (pixels high) | 40 |  | `env_ol_minh` | Envelopes are not normally drawn overlaid over one another. When drawing envelopes over media, overlay them if they would otherwise be too small. |
| When adding envelopes or setting visible, set the focus to the envelope | off |  | `env_deffoc` (1) | When activating an envelope in the track envelopes dialog or via menu selection, select the envelope after activation. |
| Envelope point selection follows time selection for the active envelope | off |  | `envclicksegmode` (64) | Envelope point selection can follow time selection for the currently active envelope. |
| First click on unselected envelope can insert a point (depends on mouse modifier settings) | off |  | `envclicksegmode` (8) | When mouse modifier preferences are set to insert an envelope point, clicking an inactive envelope can just select the envelope, or insert a point. |
| Prevent mouse edits of single envelope points from moving past other envelope points | on |  | `env_reduce` (1024) | When editing a single envelope point with the mouse, the edit can be constrained to the the space between adjacent envelope points. |
| Moving envelope points through other envelope points deletes the other points | off |  | `env_reduce` (256) | When editing envelope points with the mouse, other envelope points that are passed through can be deleted, or preserved. |
| Automatically show affected envelopes when moving media items across tracks | on |  | `envclicksegmode` (128) | When moving media items across tracks, make sure all envelopes that are modified are made visible so that you are aware of the changes being made. |
| Changing envelope in lane | Hides old envelope |  | `envlanes` | Selecting a different envelope via the envelope lane control panel menu will either hide the old envelope or move it to the media lane. Choices: Hides old envelope; Moves old envelope to media lane. |
| Automatically add edge points when editing: media items | on |  | `env_reduce` (2) | Moving or copying items can automatically create edge points for envelopes, preserving the existing envelope shape around the edits. |
| Automatically add edge points when editing: multiple points | off |  | `env_reduce` (512) | Moving or copying multiple envelope points can automatically create edge points, to preserve the existing envelope shape around the edits. |
| Automatically add edge points when: ripple editing or inserting time | on |  | `env_reduce` (4) | Ripple editing or inserting time can automatically create edge points, to preserve the existing envelope shape. |
| Transition time for automatic edge points (ms) | 0.5 |  | `envtranstime` | Transition time between envelope points that are automatically added when moving the lane slider with a time selection, moving media items, etc. |
| Use relative mouse edits for: fader-scaled volume envelopes | on |  | `env_reduce` (32) | When editing fader-scaled volume envelopes, one vertical pixel of mouse movement translates to 0.2dB of gain (or 1dB when below -60dB). |
| Use relative mouse edits for: other envelopes | on |  | `env_reduce` (64) | When editing envelopes that are not fader-scaled volume envelopes, one vertical pixel of mouse movement translates to 0.5% of value adjustment. |

## Editing Behavior > Automation

| Setting | Default | Mine | Key (bit) | Description |
|---|---|---|---|---|
| Automation recording return speed (ms) | 100 |  | `autoreturntime` | The time it takes for the envelope to return to its previous or default value after the end of recording an automation pass. |
| Action transition time (ms) | 100 |  | `autoreturntime_action` | The transition time applied when writing envelope ranges via actions. |
| Automatically add envelopes in automation write modes | on |  | `env_autoadd` (1) | When the track automation mode is touch, latch, or write, moving any track control or FX knob will create an automation envelope for it. |
| Allow for mute | off |  | `env_autoadd` (32) | Allow automatically creating mute envelopes when toggling mute in touch/latch/write mode (off by default). |
| Hidden envelopes: display read automation feedback | on |  | `env_autoadd` (2) | If (default) enabled, hidden envelopes in read mode will update their relevant track controls. |
| Hidden envelopes: allow writing automation | off |  | `env_autoadd` (4) | If enabled, allows writing automation to armed but hidden envelopes (which is otherwise not supported). |
| Reduce envelope point data when recording or drawing automation | on |  | `env_reduce` (1) | Automatically reduce (prune) redundant points when recording or drawing automation. To reduce points afterwards, use the envelope right-click menu. |
| When recording automation and stopped | Add additional point before edit position |  | `env_reduce` | When recording automation while playback is stopped, choose whether to add points before/after edit position. Choices: Add additional point before edit position; Do not add additional points; Add points before and after edit position. |
| When recording automation in playback | Record at processing position (what you hear) |  | `env_reduce` | When recording automation, choose whether to record at the processing position (the default, what you hear), or the playback position. Choices: Record at processing position (what you hear); Record at playback position. |
| When adding volume/pan envelopes, apply trim to envelope and reset trim | Always |  | `envtrimadjmode` | If a track fader is at -X dB, the track volume envelopes can be created at -X dB or +0 dB. In both cases the track output will be automatically adjusted. Choices: Always; In read/write; Never. |
| Automatically remove envelopes when hiding and only containing a single point | on |  | `env_autoadd` (16) | If hiding an envelope and the envelope only has a single point, apply that value back to the trim/parameter and clear the envelope contents. |
| If both pre-fx and post-fx envelopes armed, target | Both envelopes |  | `env_options` | If recording automation and multiple matching envelopes are armed, control which envelope is modified. Choices: Both envelopes; Pre-FX envelope; Post-FX envelope. |
| After recording automation in write mode, on repeat/seek/stop | Remain in write mode |  | `envwritepasschg` | After recording an automation write pass, automation can automatically switch to a different mode (to avoid overwriting just-written automation). Choices: Remain in write mode; Switch to touch mode; Switch to latch mode; Switch to trim/read mode; Switch to read mode. |
| Reset latch state when looping | on |  | `env_options` (1) | If enabled, latches will be reset on looped playback/recording. |
| Do not automatically reset latches when in latch/write modes | off |  | `env_options` (128) | If enabled, latches will not be automatically reset when in latch/write modes, and will need to be manually reset. |
| Unselect all track envelope points on arrange view click | off |  | `env_options` (16) | Causes all track envelope points to be deselected when clicking an empty area of the arrange view. |
| Unselect all take envelope points on arrange view click | off |  | `env_options` (8) | Causes all take envelope points to be deselected when clicking an empty area of the arrange view. |
| Unselect all take envelope points on that item click | off |  | `env_options` (4) | Causes all take envelope points to be deselected for a given item when an area of that item is clicked. |

## Editing Behavior > Media Item Locking

| Setting | Default | Mine | Key (bit) | Description |
|---|---|---|---|---|
| Actions and Media Item Properties edits apply to locked items | on |  | `itemlock` (1) | By default, "Item properties:" actions and user edits in Media Item Properties dialog are applied to locked media items. |
| Allow copying locked items | on |  | `itemlock` (2) | By default, locked media items can be copied during mouse edits or when running actions. |
| Region editing and inserting/removing time affects locked items | on |  | `itemlock` (4) | By default, locked media items are affected by region editing and inserting/removing project time. |
| Locked item ripple editing behavior | Locked items interrupt ripple |  | `ripplelockmode` | How locked items behave in "ripple edit all tracks" and "ripple edit per-track" modes. Choices: Locked items interrupt ripple; Locked items interrupt ripple per-track; Locked items do not ripple (lock respected); Locked items ripple (lock ignored). |

## Editing Behavior > Automation Items

| Setting | Default | Mine | Key (bit) | Description |
|---|---|---|---|---|
| Always record to automation items | off |  | `pooledenvs` (4) | Create new automation items rather than recording directly to the envelopes. |
| Record to existing non-selected automation items | off |  | `pooledenvs` (2048) | Record to existing non-selected automation items rather than creating new items. |
| Loop new automation items by default | on |  | `pooledenvs` (2) | Like media items, automation items can be looped or unlooped by default. |
| Editing baseline/amplitude in properties dialog affects pooled copies | off |  | `pooledenvs` (1) | By default, each instance of a pooled automation item has a separate baseline and amplitude setting. |
| Pool source data when pasting automation items | off |  | `pooledenvs` (32) | By default, copy/pasting automation items will not create pooled copies. |
| Pool source data when edit: copies automation items | on |  | `pooledenvs` (64) | By default, when automation items are copied or split because of a track/media item/razor edit, pooled copies of the automation items will be created. |
| Pool source data when edit: splits automation items | on |  | `pooledenvs` (1024) | By default, when automation items are copied or split because of a track/media item/razor edit, pooled copies of the automation items will be created. |
| Trim content behind automation items when editing or writing automation | off |  | `pooledenvs` (256) | Editing automation item position or edges to overlap existing automation items can either play both items together, or trim content from the existing items. |
| Default edge transition time for new automation items (ms) | 12 |  | `pooledenvtranstime` | Automation items can transition at the start and end to avoid abrupt changes in envelope value. |
| Automatically append envelope name to automation item label | on |  | `pooledenvs` (16) | Automation items will be automatically assigned a user-editable label. The envelope name can be automatically appended to this label. |

## Editing Behavior > Fixed Lane Comping

| Setting | Default | Mine | Key (bit) | Description |
|---|---|---|---|---|
| Media item edge edits in comping lane can expand media items in source lane | on |  | `takelanes` (1024) | Editing item edges in the comping lane can force the corresponding source lane items to expand, to ensure the comp area stays in sync. |
| Allow comping empty track space when: clicking source lane | off |  | `takelanes` (256) | Clicking empty track space in source lanes can either create an empty comp area, or do nothing. |
| Allow comping empty track space when: editing comp area edge | on |  | `takelanes` (512) | Comp area edge edits in source lanes can be constrained to the edges of media items, to prevent comping empty space. |
| Allow comping empty track space when: changing source lane via action | off |  | `takelanes` (2) | Changing the source lane for a comp area using an action like "Fixed lane comp area: Move up" can skip empty lanes, or not. |
| Comping MIDI items creates pooled copies | on |  | `takelanes` (4096) | Comping MIDI items can create pooled copies, so that edits to the MIDI notes/data in the source media items affect the comping lane. |

## Editing Behavior > Mouse

| Setting | Default | Mine | Key (bit) | Description |
|---|---|---|---|---|
| Mousewheel targets | Window under cursor |  | `mousewheelmode` | Mousewheel messages are passed to the window under the mouse cursor (default), or the currently focused/active window. Choices: Window under cursor; Window with focus. |
| Ignore mousewheel on all faders | on |  | `mousewheelmode` (2) | Check to prevent the mousewheel from moving any fader. If not checked, mouse modifiers can be customized for faders. |
| Ignore mouse click unless directly on fader handle | off |  | `mousewheelmode` (1024) | By default, a mouse click anywhere in the fader area will move the fader handle directly to the mouse position. |
| Ignore mousewheel on all track control panel controls | off |  | `mousewheelmode` (4) | Check to prevent the mousewheel from affecting TCP send controls, embedded FX, volume/pan faders, etc. |
| Ignore mousewheel on transport edit fields | off |  | `mousewheelmode` (32) | Disable mousewheel editing of project playrate, project tempo, and time selection start/end/length fields in the transport area. |
| Mousewheel moves transport time selection by beats (alt toggles) | off |  | `transflags` (64) | Mousewheel editing of the time selection fields in the transport can change the time selection by a small amount, or by the project beat grid. |
| Treat scroll messages from some laptop trackpads as mousewheel | off |  | `mousewheelmode` (8) | Some trackpads can send scroll messages. Reaper can try to convert these to mousewheel messages. |
| Use pen/tablet-safe mode -- do not reposition mouse cursor while adjusting knobs/etc | off |  | `mousewheelmode` (64) | If you use a pen or tablet or other absolute pointing device as a mouse, this will improve behavior when adjusting REAPER's knobs |
| Reordering tracks via mouse drag, create folder if | Over middle/right, or over folder icon |  | `tcpalign` | When drag/dropping track panels, controls when destination track is converted to a folder to contain the source track. Choices: Over middle/right, or over folder icon; Over left side, or over folder icon; Over folder icon; Shift key is pressed. |
| Edit track names on single click (otherwise doubleclick required) | off |  | `scnameedit` (1) | Enable editing track names with a single mouse click (default requires double click). |
| Mouse click on volume/pan faders and track controls changes track selection | off |  | `trackselonmouse` (2) | Clicking faders and controls can select the track, otherwise only clicking empty track control panel space or lane buttons will select. |
| Mouse click/edit in arrange view: selects track | on |  | `trackselonmouse` (1) | Clicking in the arrange view can select that track, otherwise tracks can only be selected by clicking the track control panel. |
| Mouse click/edit in arrange view: sets target track for insert/paste | on |  | `trackselonmouse` (8) | Clicking in the arrange view can select that track, otherwise tracks can only be selected by clicking the track control panel. |
| Allow modifying edges of time selection over items in tracks | off |  | `loopclickmode` (2) | Allow editing the time selection where the selection edge passes through a media item, otherwise dragging will move the media item. |
| Allow resizing ruler by dragging bottom edge (otherwise drag below toolbar) | off |  | `loopclickmode` (8) | Allow resizing the ruler height by dragging the bottom of the ruler. Otherwise the ruler can be resized by dragging below the toolbar. |
| Control+left-click emulates right-click (control key will be unavailable as a modifier) | off |  | `rightclickemulate` (1) | Control+click can be used for one-button mice to emulate right-click behavior, but then the control key will not be available as a mouse modifier. |

## Editing Behavior > Mouse Modifiers

| Setting | Default | Mine | Key (bit) | Description |
|---|---|---|---|---|
| Context | Media item |  |  | *Thing under the mouse whose gestures are listed. See the complete tables below.* Choices: Arrange view; Arrange view override A; Arrange view override B; Arrange view override C; Arrange view override D; Automation item; Automation item edge; Edit cursor handle; Envelope control panel; Envelope lane; Envelope point; Envelope segment; Fader (misc window/plug-in); Fader (mixer control panel); Fader (track control panel); Fixed lane comp area; Fixed lane header button; MIDI CC event; MIDI CC lane; MIDI CC segment; MIDI editor; MIDI note; MIDI note edge; MIDI piano roll; and 26 more. |
| Gesture | left drag |  |  | *Button and movement whose modifiers are listed.* Choices: left drag; left click; double click. |
| When drawn above media items, treat item label area the same as empty track space | on |  | `itemclickmovecurs` (256) | *Envelopes drawn over items do not take the clicks on the labels.* |

All contexts and gestures are in [Mouse modifiers](../mouse-modifiers.md).

## Editing Behavior > MIDI Editor

| Setting | Default | Mine | Key (bit) | Description |
|---|---|---|---|---|
| Flash MIDI editor keys on track input | off |  | `midivu` (4) | Show a brief color flash on the MIDI editor keyboard when the track receives MIDI note-on input. |
| Horizontal grid lines in CC lanes | on |  | `midivu` (8) | Show horizontal grid lines in CC lanes in the MIDI editor, height permitting. |
| Events per quarter note when drawing in CC lanes | 32 |  | `midiccdensity` | Set the MIDI event density when drawing in CC lanes with the mouse. |
| Events per quarter note: zoom dependent | off |  | `midiccdensity` | CC event drawing density will be greater when the view is zoomed in, and lower when zoomed out. |
| Default shape for CC segments | Square |  | `midiccenv` | When adding a new segment to a CC lane, use this segment shape. Choices: Square; Linear; Slow start/end; Fast start; Fast end; Bezier. |
| Reduce CC events when drawing | on |  | `midiccenv` (16) | Automatically reduce events when drawing, if the segment shape is square or linear. |
| Display empty space at top/bottom of CC lanes | on |  | `midivu` (128) | Add some empty space at the top and bottom of CC lanes, to make it easier to edit values close to the minimum/maximum. |
| Prevent mouse edits of single CC events from moving past other events | off |  | `midiccenv` (32) | When editing a single CC event with the mouse, the edit can be constrained to the the space between adjacent CC events. |
| One MIDI editor per | project |  | `midieditor` | Set the default behavior when double-clicking a MIDI media item. Choices: media item; track; project. |
| Behavior for "open items in built-in MIDI editor" | Open all selected MIDI items |  | `midieditor` | Set the default behavior when double-clicking a MIDI media item. Choices: Open the clicked MIDI item only; Open all selected MIDI items; Open all MIDI on the same track; Open all MIDI in the project. |
| Active MIDI item follows selection changes in arrange view | off | **on** |  | The active MIDI item in the MIDI editor can follow the media item or track selection in the arrange view, or neither. |
| Active MIDI item follows selection: scope | Media item |  | `midieditor` | The active MIDI item in the MIDI editor can follow the media item or track selection in the arrange view, or neither. Choices: Media item; Track. |
| Selection is linked to visibility | off | **on** |  | Media item selection in the arrange view can determine whether a MIDI item is visible in the MIDI editor. |
| Selection is linked to editability | off | **on** |  | Media item selection in the arrange view can determine whether a MIDI item is editable in the MIDI editor. |
| Close editor when the active item is deleted in the arrange view | on |  |  | When displaying multiple MIDI media items in a single editor, the editor can be set to remain open if the active media item is deleted. |
| Make all MIDI items editable by default if they are visible in the editor | off |  | `midieditor` (4096) | *All the visible items can be edited, not only the active one.* |
| Avoid: setting items on other tracks editable | on |  | `midieditor` (256) | By default all displayed MIDI items can be editable, or only those on the same track. |
| Avoid: setting items on non-playing lanes visible | off |  | `midieditor` (16384) | By default MIDI items on non-playing track fixed lanes can be visible, or only those on lanes that are playing back. |
| Double-click outside the bounds of any media item to extend the nearest media item | off |  | `midivu` (256) | When displaying multiple MIDI media items at once, choose how to switch the active media item within the MIDI editor. |
| Opacity of inactive secondary items | 0.25 |  | `midivu` | MIDI notes/CC in inactive media items can be drawn more or less faintly (0-1, default is 0.25). |
| Opacity of editable secondary items | 0.75 |  | `midivu` | MIDI notes/CC in secondary editable media items can be drawn more or less faintly (0-1, default is 0.75). |
| Default note color map | (empty) |  | `mididefcolormap` | Colormap image to use for drawing notes in the MIDI editor. If no colormap is specified here, the colormap in the current color theme will be used. |

## Editing Behavior > Spectral Edits

| Setting | Default | Mine | Key (bit) | Description |
|---|---|---|---|---|
| Fade-in (%) | 0 |  | `specedit_fadein` | Default fade-in for new spectral edits, 100% is the first half of the edit region. The default is 0, no fade. |
| Fade-out (%) | 0 |  | `specedit_fadeout` | Default fade-out for new spectral edits, 100% is the second half of the edit region. The default is 0, no fade. |
| Low frequency fade (%) | 0 |  | `specedit_fadelow` | Default low-frequency fade for new spectral edits, 100% is lowest half of the frequency range. The default is 0, no fade. |
| High frequency fade (%) | 0 |  | `specedit_fadehi` | Default high-frequency fade for new spectral edits, 100% is highest half of the frequency range. The default is 0, no fade. |
| Gain (dB) | 0.0 |  | `specedit_gain` | Default gain for new spectral edits. The default is +0 dB (which does nothing). |
| Compression threshold (dB) | 0.0 |  | `specedit_compthresh` | Default compression threshold for new spectral edits. If the compression ratio is set to 1:1, this threshold will have no effect. |
| Compression ratio | 1.00 |  | `specedit_compratio` | Default compression ratio for new spectral edits. The default is 1:1, which disables the per-band compressor. |
| Gate threshold (dB) | -inf |  |  | Default gate threshold for new spectral edits. The default is -inf, which disables the per-band gate. |
| Gate floor (dB) | -inf |  |  | Default gate floor for new spectral edits. This allows an attenuated signal through when the gate is closed. The default is -inf. |
| Solo new spectral edits | off |  | `specedit_flags` (2) | If checked, new spectral edits will be soloed by default (which is often used to audition the area you have selected) |
| Default FFT size for take processors | 1024 (default) |  | `specedit_fftsize` | Sets the default FFT size for take spectral processors. The default is 1024, which offers a balance between temporal and frequency precision. Choices: 16; 32; 64; 128; 256; 512; 1024 (default); 2048; 4096; 8192. |
