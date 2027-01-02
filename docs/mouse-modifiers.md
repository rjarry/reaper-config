# Mouse modifiers

[Index](README.md)

- [Arrange view](#arrange-view)
- [Arrange view override A](#arrange-view-override-a)
- [Arrange view override B](#arrange-view-override-b)
- [Arrange view override C](#arrange-view-override-c)
- [Arrange view override D](#arrange-view-override-d)
- [Automation item](#automation-item)
- [Automation item edge](#automation-item-edge)
- [Edit cursor handle](#edit-cursor-handle)
- [Envelope control panel](#envelope-control-panel)
- [Envelope lane](#envelope-lane)
- [Envelope point](#envelope-point)
- [Envelope segment](#envelope-segment)
- [Fader (misc window/plug-in)](#fader-misc-windowplug-in)
- [Fader (mixer control panel)](#fader-mixer-control-panel)
- [Fader (track control panel)](#fader-track-control-panel)
- [Fixed lane comp area](#fixed-lane-comp-area)
- [Fixed lane header button](#fixed-lane-header-button)
- [MIDI CC event](#midi-cc-event)
- [MIDI CC lane](#midi-cc-lane)
- [MIDI CC segment](#midi-cc-segment)
- [MIDI editor](#midi-editor)
- [MIDI note](#midi-note)
- [MIDI note edge](#midi-note-edge)
- [MIDI piano roll](#midi-piano-roll)
- [MIDI ruler](#midi-ruler)
- [MIDI ruler lanes](#midi-ruler-lanes)
- [MIDI source loop end marker](#midi-source-loop-end-marker)
- [Marker](#marker)
- [Media item](#media-item)
- [Media item bottom half](#media-item-bottom-half)
- [Media item edge](#media-item-edge)
- [Media item fade intersection](#media-item-fade-intersection)
- [Media item fade/autocrossfade](#media-item-fadeautocrossfade)
- [Media item stretch marker](#media-item-stretch-marker)
- [Media item stretch marker rate](#media-item-stretch-marker-rate)
- [Media item take marker](#media-item-take-marker)
- [Mixer control panel](#mixer-control-panel)
- [Razor edit area](#razor-edit-area)
- [Razor edit edge](#razor-edit-edge)
- [Razor edit envelope area](#razor-edit-envelope-area)
- [Region](#region)
- [Region edge](#region-edge)
- [Region/marker](#regionmarker)
- [Ruler](#ruler)
- [Ruler lane](#ruler-lane)
- [Ruler lane header](#ruler-lane-header)
- [Sample edit](#sample-edit)
- [Tempo/time signature marker](#tempotime-signature-marker)
- [Track](#track)
- [Track control panel](#track-control-panel)

Preferences > Editing Behavior > Mouse Modifiers. 90 gestures, each with up to 16 combinations of modifiers. Combinations that are not listed have no behavior assigned. My changes are in `mouse.ini`.

## Arrange view

### Arrange view: right drag

| Modifier | Default | Mine |
|---|---|---|
| Default action | Marquee select items | **Marquee select items and time** |
| Shift | Marquee add to item selection |  |
| Ctrl | Select time |  |
| Shift+Ctrl | Create fixed lane comp area |  |
| Alt | Select razor edit area |  |
| Shift+Alt | Add to razor edit area |  |
| Ctrl+Alt | Marquee zoom |  |
| Shift+Ctrl+Alt | Hand scroll |  |

Available: No action; Marquee select items > Just select; Marquee select items > Ignoring snap; Marquee select items > Set time selection; Marquee select items > Toggle selection; Marquee select items > Add to selection; Select razor edit area > Just select; Select razor edit area > Ignoring snap; Select razor edit area > Set time selection; Select razor edit area > Add to selection; Select razor edit area > Remove from selection; Select razor edit area > From cursor; Create fixed lane comp area > Just create; Create fixed lane comp area > Ignoring snap; Hand scroll and horizontal zoom > Hand scroll; Hand scroll and horizontal zoom > Horizontal zoom; Hand scroll and horizontal zoom > Move edit cursor; Hand scroll and horizontal zoom > Invert; Select time; Select time ignoring snap; Scroll browser-style; Marquee zoom; Scrub audio; Jog audio; Scrub audio (looped-segment mode); Jog audio (looped-segment mode).

### Arrange view: middle drag

| Modifier | Default | Mine |
|---|---|---|
| Default action | Jog audio |  |
| Shift | Hand scroll |  |
| Ctrl | Scrub audio |  |
| Alt | Jog audio (looped-segment mode) |  |
| Shift+Alt | Move edit cursor without scrub/jog |  |
| Ctrl+Alt | Scrub audio (looped-segment mode) |  |

Available: No action; Hand scroll and horizontal zoom > Hand scroll; Hand scroll and horizontal zoom > Horizontal zoom; Hand scroll and horizontal zoom > Move edit cursor; Hand scroll and horizontal zoom > Invert; Scroll browser-style; Marquee zoom; Move edit cursor without scrub/jog; Scrub audio; Jog audio; Scrub audio (looped-segment mode); Jog audio (looped-segment mode).

### Arrange view: middle click

| Modifier | Default | Mine |
|---|---|---|
| Default action | Move edit cursor ignoring snap |  |
| Ctrl | Restore previous zoom level |  |

Available: No action; Move edit cursor ignoring snap; Restore previous zoom/scroll; Restore previous zoom level.

## Arrange view override A

### Arrange view override A: left drag

| Modifier | Default | Mine |
|---|---|---|
| Default action | Marquee select items |  |
| Shift | Marquee add to item selection |  |
| Ctrl | Marquee toggle item selection |  |
| Alt | Marquee select items and time |  |
| Shift+Alt | Marquee select items and time ignoring snap |  |

Available: No action; Marquee select items > Just select; Marquee select items > Ignoring snap; Marquee select items > Set time selection; Marquee select items > Toggle selection; Marquee select items > Add to selection; Select razor edit area > Just select; Select razor edit area > Ignoring snap; Select razor edit area > Set time selection; Select razor edit area > Add to selection; Select razor edit area > Remove from selection; Select razor edit area > From cursor; Create fixed lane comp area > Just create; Create fixed lane comp area > Ignoring snap; Hand scroll and horizontal zoom > Hand scroll; Hand scroll and horizontal zoom > Horizontal zoom; Hand scroll and horizontal zoom > Move edit cursor; Hand scroll and horizontal zoom > Invert; Select time; Select time ignoring snap; Scroll browser-style; Marquee zoom; Scrub audio; Jog audio; Scrub audio (looped-segment mode); Jog audio (looped-segment mode).

## Arrange view override B

### Arrange view override B: left drag

| Modifier | Default | Mine |
|---|---|---|
| Default action | Select razor edit area |  |
| Shift | Select razor edit area ignoring snap |  |
| Alt | Select razor edit area and time |  |
| Shift+Alt | Select razor edit area and time ignoring snap |  |

Available: No action; Marquee select items > Just select; Marquee select items > Ignoring snap; Marquee select items > Set time selection; Marquee select items > Toggle selection; Marquee select items > Add to selection; Select razor edit area > Just select; Select razor edit area > Ignoring snap; Select razor edit area > Set time selection; Select razor edit area > Add to selection; Select razor edit area > Remove from selection; Select razor edit area > From cursor; Create fixed lane comp area > Just create; Create fixed lane comp area > Ignoring snap; Hand scroll and horizontal zoom > Hand scroll; Hand scroll and horizontal zoom > Horizontal zoom; Hand scroll and horizontal zoom > Move edit cursor; Hand scroll and horizontal zoom > Invert; Select time; Select time ignoring snap; Scroll browser-style; Marquee zoom; Scrub audio; Jog audio; Scrub audio (looped-segment mode); Jog audio (looped-segment mode).

## Arrange view override C

### Arrange view override C: left drag

| Modifier | Default | Mine |
|---|---|---|
| Default action | Create fixed lane comp area |  |
| Shift | Create fixed lane comp area ignoring snap |  |

Available: No action; Marquee select items > Just select; Marquee select items > Ignoring snap; Marquee select items > Set time selection; Marquee select items > Toggle selection; Marquee select items > Add to selection; Select razor edit area > Just select; Select razor edit area > Ignoring snap; Select razor edit area > Set time selection; Select razor edit area > Add to selection; Select razor edit area > Remove from selection; Select razor edit area > From cursor; Create fixed lane comp area > Just create; Create fixed lane comp area > Ignoring snap; Hand scroll and horizontal zoom > Hand scroll; Hand scroll and horizontal zoom > Horizontal zoom; Hand scroll and horizontal zoom > Move edit cursor; Hand scroll and horizontal zoom > Invert; Select time; Select time ignoring snap; Scroll browser-style; Marquee zoom; Scrub audio; Jog audio; Scrub audio (looped-segment mode); Jog audio (looped-segment mode).

## Arrange view override D

### Arrange view override D: left drag

| Modifier | Default | Mine |
|---|---|---|
| Default action | Select time |  |
| Shift | Select time ignoring snap |  |

Available: No action; Marquee select items > Just select; Marquee select items > Ignoring snap; Marquee select items > Set time selection; Marquee select items > Toggle selection; Marquee select items > Add to selection; Select razor edit area > Just select; Select razor edit area > Ignoring snap; Select razor edit area > Set time selection; Select razor edit area > Add to selection; Select razor edit area > Remove from selection; Select razor edit area > From cursor; Create fixed lane comp area > Just create; Create fixed lane comp area > Ignoring snap; Hand scroll and horizontal zoom > Hand scroll; Hand scroll and horizontal zoom > Horizontal zoom; Hand scroll and horizontal zoom > Move edit cursor; Hand scroll and horizontal zoom > Invert; Select time; Select time ignoring snap; Scroll browser-style; Marquee zoom; Scrub audio; Jog audio; Scrub audio (looped-segment mode); Jog audio (looped-segment mode).

## Automation item

### Automation item: left drag

| Modifier | Default | Mine |
|---|---|---|
| Default action | Move automation item |  |
| Shift | Move automation item ignoring snap |  |
| Ctrl | Copy automation item |  |
| Shift+Ctrl | Copy automation item ignoring snap |  |
| Alt | Move automation item contents |  |
| Ctrl+Alt | Copy and pool automation item |  |
| Shift+Ctrl+Alt | Copy and pool automation item ignoring snap |  |

Available: No action; Move item > Just move; Move item > Ignoring snap; Copy item > Just copy; Copy item > Ignoring snap; Copy item > Ignoring time selection; Copy item > Pool source data; Move automation item contents.

### Automation item: double click

| Modifier | Default | Mine |
|---|---|---|
| Default action | Show automation item properties |  |
| Shift | Set time selection to item |  |
| Ctrl | Set loop points to item |  |
| Shift+Ctrl | Load automation item |  |

Available: No action; Show automation item properties; Load automation item; Set time selection to item; Set loop points to item.

## Automation item edge

### Automation item edge: left drag

| Modifier | Default | Mine |
|---|---|---|
| Default action | Move automation item edge |  |
| Shift | Move automation item edge ignoring snap |  |
| Ctrl | Collect points into automation item |  |
| Shift+Ctrl | Collect points into automation item ignoring snap |  |
| Alt | Stretch automation items relative to other selected items |  |
| Shift+Alt | Stretch automation item relative to other selected items ignoring snap |  |

Available: No action; Move edge > Just move; Move edge > Ignoring snap; Move edge > Relative to other selected items; Stretch item > Just stretch; Stretch item > Ignoring snap; Stretch item > Relative to other selected items; Collect points > Just collect; Collect points > Ignoring snap.

## Edit cursor handle

### Edit cursor handle: left drag

| Modifier | Default | Mine |
|---|---|---|
| Default action | Jog audio |  |
| Ctrl | Scrub audio |  |
| Alt | Jog audio (looped-segment mode) |  |
| Ctrl+Alt | Scrub audio (looped-segment mode) |  |

Available: No action; Scrub audio; Jog audio; Scrub audio (looped-segment mode); Jog audio (looped-segment mode); Move edit cursor (no scrub/jog).

## Envelope control panel

### Envelope control panel: double click

| Modifier | Default | Mine |
|---|---|---|
| Default action | Select/unselect all envelope points |  |

Available: No action; Select/unselect all envelope points.

## Envelope lane

### Envelope lane: left drag

| Modifier | Default | Mine |
|---|---|---|
| Default action | No action |  |
| Shift | Insert envelope point |  |
| Ctrl | Freehand draw envelope ignoring snap |  |
| Alt | Draw a pooled copy of the selected automation item |  |
| Shift+Alt | Draw a pooled copy of the selected automation item ignoring snap |  |

Available: No action; Insert envelope point; Insert envelope point ignoring snap; Freehand draw envelope; Freehand draw envelope ignoring snap; Draw a copy of the selected automation item > Just draw; Draw a copy of the selected automation item > Ignoring snap; Draw a copy of the selected automation item > Pool source data; Draw a new automation item > Just draw; Draw a new automation item > Ignoring snap.

### Envelope lane: double click

| Modifier | Default | Mine |
|---|---|---|
| Default action | No action |  |

Available: No action; Insert envelope point; Create automation item.

## Envelope point

### Envelope point: left drag

| Modifier | Default | Mine |
|---|---|---|
| Default action | Move envelope point |  |
| Shift | Move envelope point ignoring snap |  |
| Ctrl | Freehand draw envelope ignoring snap |  |
| Shift+Ctrl | Move envelope point on one axis only |  |
| Alt | Delete envelope point |  |
| Shift+Alt | Reset envelope point to default value |  |
| Ctrl+Alt | Move envelope point vertically (fine) |  |
| Shift+Ctrl+Alt | Copy envelope point ignoring snap |  |

Available: No action; Move envelope point > Just move; Move envelope point > Ignoring snap; Move envelope point > Vertically, fine adjustment; Move envelope point > On one axis only; Move envelope point > Horizontally; Move envelope point > Vertically; Copy envelope point > Ignoring snap; Copy envelope point > On one axis only; Copy envelope point > Horizontally; Freehand draw envelope; Freehand draw envelope ignoring snap; Delete envelope point; Reset envelope point to default value.

### Envelope point: double click

| Modifier | Default | Mine |
|---|---|---|
| Default action | Reset envelope point to default value |  |
| Ctrl | Open envelope point editor |  |

Available: No action; Reset envelope point to default value; Open envelope point editor.

## Envelope segment

### Envelope segment: left drag

| Modifier | Default | Mine |
|---|---|---|
| Default action | Move envelope segment ignoring time selection |  |
| Shift | Insert envelope point |  |
| Ctrl | Freehand draw envelope ignoring snap |  |
| Shift+Ctrl | Move envelope segment |  |
| Alt | Edit envelope segment curvature |  |
| Shift+Alt | Move envelope segment preserving edge points |  |
| Ctrl+Alt | Move envelope segment (fine) |  |

Available: No action; Move envelope segment; Move envelope segment ignoring time selection; Move envelope segment (fine); Move envelope segment preserving edge points; Insert envelope point; Insert envelope point ignoring snap; Freehand draw envelope; Freehand draw envelope ignoring snap; Edit envelope segment curvature; Edit envelope segment curvature (gang selected points).

### Envelope segment: double click

| Modifier | Default | Mine |
|---|---|---|
| Default action | No action |  |
| Alt | Reset envelope segment curvature |  |

Available: No action; Add envelope point; Add envelope point ignoring snap; Reset envelope segment curvature.

## Fader (misc window/plug-in)

### Fader (misc window/plug-in): mouse wheel

| Modifier | Default | Mine |
|---|---|---|
| Default action | Adjust |  |
| Ctrl | Adjust fine |  |

Available: No action; Passthrough; Adjust; Adjust (reverse); Adjust fine; Adjust fine (reverse); Adjust extra fine; Adjust extra fine (reverse); Adjust coarse; Adjust coarse (reverse).

## Fader (mixer control panel)

### Fader (mixer control panel): mouse wheel

| Modifier | Default | Mine |
|---|---|---|
| Default action | Adjust |  |
| Ctrl | Adjust fine |  |

Available: No action; Passthrough; Adjust; Adjust (reverse); Adjust fine; Adjust fine (reverse); Adjust extra fine; Adjust extra fine (reverse); Adjust coarse; Adjust coarse (reverse).

## Fader (track control panel)

### Fader (track control panel): mouse wheel

| Modifier | Default | Mine |
|---|---|---|
| Default action | Adjust |  |
| Ctrl | Adjust fine |  |

Available: No action; Passthrough; Adjust; Adjust (reverse); Adjust fine; Adjust fine (reverse); Adjust extra fine; Adjust extra fine (reverse); Adjust coarse; Adjust coarse (reverse).

## Fixed lane comp area

### Fixed lane comp area: left drag

| Modifier | Default | Mine |
|---|---|---|
| Default action | Move comp area |  |
| Shift | Move comp area ignoring snap |  |
| Ctrl | Copy comp area and media items together |  |
| Shift+Ctrl | Copy comp area and media items together ignoring snap |  |
| Alt | Move comp area and media items |  |
| Shift+Alt | Move comp area and media items ignoring snap |  |
| Shift+Ctrl+Alt | Move comp area and adjacent comp area edges ignoring snap |  |

Available: No action; Add comp area > Just add; Add comp area > Ignoring snap; Move comp area > Just move; Move comp area > Ignoring snap; Move comp area > On one axis only; Move comp area > Horizontally; Move comp area > Vertically; Move comp area > And adjacent comp area edges; Move comp area > And media items on all lanes; Move comp area > And media items; Copy comp area and media items > Ignoring snap; Copy comp area and media items > And media items on all lanes; Copy comp area and media items > And media items.

### Fixed lane comp area: left click

| Modifier | Default | Mine |
|---|---|---|
| Default action | Move comp area to lane under mouse |  |
| Shift | Copy edited media items to new lane and re-comp |  |
| Alt | Delete comp area |  |
| Shift+Alt | Heal comp area with adjacent comp areas on the same lane |  |
| Ctrl+Alt | Delete comp area but not media items |  |
| Shift+Ctrl+Alt | Extend comp area to next comp area or end of media |  |

Available: No action; Move comp area up; Move comp down; Move comp area to lane under mouse; Extend comp area to next comp area or end of media; Delete comp area; Delete comp area but not media items; Split comp area; Split comp area ignoring snap; Copy edited media items to new lane and re-comp; Refresh out-of-sync comp areas; Set loop points to comp area; Set loop points to comp area (half second preroll/postroll); Set loop points to comp area (one second preroll/postroll); Heal comp area with adjacent comp areas on the same lane; Split media items at comp area edges.

### Fixed lane comp area: double click

| Modifier | Default | Mine |
|---|---|---|
| Default action | No action |  |
| Shift | Set loop points to comp area (half second preroll/postroll) |  |
| Ctrl | Extend comp area to next comp area or end of media |  |

Available: No action; Copy edited media items to new lane and re-comp; Refresh out-of-sync comp areas; Extend comp area to next comp area or end of media; Set loop points to comp area; Set loop points to comp area (half second preroll/postroll); Set loop points to comp area (one second preroll/postroll); Split media items at comp area edges.

## Fixed lane header button

### Fixed lane header button: left click

| Modifier | Default | Mine |
|---|---|---|
| Default action | Play only this lane |  |
| Ctrl | Toggle playing this lane |  |
| Alt | Play only this lane while mouse button is pressed |  |

Available: No action; Play only this lane; Play only this lane while mouse button is pressed; Toggle playing this lane; Play all lanes; Play no lanes; Comp into lane; Comp into a new copy of lane; Comp into a new empty lane; Comp into a new empty lane, automatically creating comp areas; Copy edited media items to new lane and re-comp; Refresh out-of-sync comp areas; Record into this lane; Select items in lane; Toggle selection of items in lane; Insert lane; Delete lane (including media items).

### Fixed lane header button: double click

| Modifier | Default | Mine |
|---|---|---|
| Default action | Comp into lane |  |
| Shift | Select items in lane |  |
| Ctrl | Toggle playing this lane |  |
| Shift+Ctrl | Insert lane |  |
| Alt | Delete lane (including media items) |  |

Available: No action; Play only this lane; Toggle playing this lane; Play all lanes; Play no lanes; Comp into lane; Comp into a new copy of lane; Comp into a new empty lane; Comp into a new empty lane, automatically creating comp areas; Copy edited media items with no matching source lane to new lane and re-comp; Refresh out-of-sync comp areas; Record into this lane; Select items in lane; Toggle selection of items in lane; Insert lane; Delete lane (including media items).

## MIDI CC event

### MIDI CC event: left click/drag

| Modifier | Default | Mine |
|---|---|---|
| Default action | Move CC event |  |
| Shift | Move CC event ignoring snap |  |
| Ctrl | Draw/edit CC events ignoring selection |  |
| Shift+Ctrl | Move CC event on one axis only |  |
| Alt | Delete CC events |  |

Available: No action; Move CC event > Just move; Move CC event > Ignoring snap; Move CC event > On one axis only; Move CC event > Horizontally; Move CC event > Vertically; Copy CC event > Ignoring snap; Copy CC event > On one axis only; Copy CC event > Horizontally; Delete CC events; Reset CC events to default; Set new default value for CC events; Draw/edit CC events ignoring selection; Draw/edit CC events ignoring snap and selection; Edit CC events; Edit CC events ignoring selection; Edit selected CC events if any, otherwise draw/edit; Edit selected CC events if any, otherwise draw/edit ignoring snap; Linear ramp CC events; Linear ramp CC events ignoring selection; Marquee select CC events > Just select; Marquee select CC events > Ignoring snap; Marquee select CC events > Set time selection; Marquee select CC events > Toggle selection; Marquee select CC events > Add to selection; Select time; Select time ignoring snap.

### MIDI CC event: double click

| Modifier | Default | Mine |
|---|---|---|
| Default action | Reset event to default value |  |
| Shift | Event properties... |  |

Available: No action; Reset event to default value; Event properties....

## MIDI CC lane

### MIDI CC lane: left click/drag

| Modifier | Default | Mine |
|---|---|---|
| Default action | Edit selected CC events if any, otherwise draw/edit |  |
| Shift | Insert CC event |  |
| Ctrl | Draw/edit CC events ignoring selection |  |
| Shift+Ctrl | Linear ramp CC events ignoring selection |  |
| Alt | Delete CC events |  |

Available: No action; Draw/edit CC events ignoring selection; Draw/edit CC events ignoring snap and selection; Edit CC events; Edit CC events ignoring selection; Edit selected CC events if any, otherwise draw/edit; Edit selected CC events if any, otherwise draw/edit ignoring snap; Linear ramp CC events; Linear ramp CC events ignoring selection; Insert CC event; Insert CC event ignoring snap; Delete CC events; Reset CC events to default; Set new default value for CC events; Marquee select CC events > Just select; Marquee select CC events > Ignoring snap; Marquee select CC events > Set time selection; Marquee select CC events > Toggle selection; Marquee select CC events > Add to selection; Select time; Select time ignoring snap; Deselect events.

### MIDI CC lane: double click

| Modifier | Default | Mine |
|---|---|---|
| Default action | Insert CC event |  |
| Shift | Insert CC event ignoring snap |  |

Available: No action; Insert CC event; Insert CC event ignoring snap.

## MIDI CC segment

### MIDI CC segment: left click/drag

| Modifier | Default | Mine |
|---|---|---|
| Default action | Move CC segment ignoring time selection |  |
| Shift | Insert CC event |  |
| Ctrl | Draw/edit CC events ignoring selection |  |
| Shift+Ctrl | Move CC segment |  |
| Alt | Edit CC segment curvature |  |

Available: No action; Move CC segment ignoring time selection; Move CC segment; Insert CC event; Insert CC event ignoring snap; Draw/edit CC events ignoring selection; Draw/edit CC events ignoring snap and selection; Edit CC segment curvature.

### MIDI CC segment: double click

| Modifier | Default | Mine |
|---|---|---|
| Default action | No action |  |
| Alt | Reset CC segment curvature |  |

Available: No action; Add CC event; Add CC event ignoring snap; Reset CC segment curvature.

## MIDI editor

### MIDI editor: right drag

| Modifier | Default | Mine |
|---|---|---|
| Default action | Marquee select notes/CC | **Marquee select notes/CC and time** |
| Shift | Marquee add to notes/CC selection |  |
| Ctrl | Marquee toggle note/CC selection |  |
| Alt | Marquee select notes/CC and time |  |
| Shift+Alt | Marquee select notes/CC and time ignoring snap |  |
| Ctrl+Alt | Select notes touched while dragging |  |
| Shift+Ctrl+Alt | Hand scroll |  |

Available: No action; Marquee select notes > Just select; Marquee select notes > Ignoring snap; Marquee select notes > Set time selection; Marquee select notes > Toggle selection; Marquee select notes > Add to selection; Select time; Select time ignoring snap; Delete notes/CC; Delete notes/CC immediately (suppress right-click context menu); Hand scroll; Select touched notes > Just select; Select touched notes > Toggle selection.

## MIDI note

### MIDI note: left drag

| Modifier | Default | Mine |
|---|---|---|
| Default action | Move note |  |
| Shift | Move note ignoring snap |  |
| Ctrl | Copy note |  |
| Shift+Ctrl | Move note on one axis only |  |
| Alt | Edit note velocity |  |
| Shift+Ctrl+Alt | Move note vertically ignoring scale/key |  |

Available: No action; Move note > Just move; Move note > Ignoring snap; Move note > Ignoring selection/grouping; Move note > On one axis only; Move note > Horizontally; Move note > Vertically; Move note > Ignoring scale/key; Stretch notes (arpeggiate/chordize) > Just stretch; Stretch notes (arpeggiate/chordize) > Ignoring snap; Stretch notes (arpeggiate/chordize) > Vertically; Stretch notes (arpeggiate/chordize) > Legato; Copy note > Just copy; Copy note > Ignoring snap; Copy note > Horizontally; Copy note > Vertically; Copy note > Ignoring scale/key; Edit note velocity; Edit note velocity (fine); Erase notes; Marquee select notes > Just select; Marquee select notes > Ignoring snap; Marquee select notes > Set time selection; Marquee select notes > Toggle selection; Marquee select notes > Add to selection; Select time; Select time ignoring snap; Select touched notes > Just select; Select touched notes > Toggle selection.

### MIDI note: left click

| Modifier | Default | Mine |
|---|---|---|
| Default action | Select note |  |
| Shift | Add a range of notes to selection |  |
| Ctrl | Toggle note selection |  |
| Shift+Ctrl | Select note and move edit cursor ignoring snap |  |
| Alt | Select note and move edit cursor |  |
| Shift+Alt | Select all notes in measure |  |
| Ctrl+Alt | Select note and all later notes |  |

Available: Select note; Select note and move edit cursor; Select note and move edit cursor ignoring snap; Toggle note selection; Toggle note selection and set time selection to selected notes; Add a range of notes to selection; Add a range of notes to selection and set time selection to selected notes; Select all notes in measure > Just select; Select all notes in measure > Add to selection; Select note and all later notes > Just select; Select note and all later notes > Add to selection; Select note and all later notes of the same pitch > Just select; Select note and all later notes of the same pitch > Add to selection; Erase note; Toggle note mute; Set note channel lower; Set note channel higher; Double note length; Halve note length.

### MIDI note: double click

| Modifier | Default | Mine |
|---|---|---|
| Default action | Erase note |  |
| Shift | Activate MIDI item (when clicking a note that is not in the active item) |  |

Available: No action; Erase note; Activate MIDI item (when clicking a note that is not in the active item).

## MIDI note edge

### MIDI note edge: left drag

| Modifier | Default | Mine |
|---|---|---|
| Default action | Move note edge |  |
| Shift | Move note edge ignoring snap |  |
| Ctrl | Move note edge ignoring selection |  |
| Shift+Ctrl | Move note edge ignoring snap and selection |  |
| Alt | Stretch notes |  |
| Shift+Alt | Stretch notes ignoring snap |  |

Available: No action; Move note edge > Just move; Move note edge > Ignoring snap; Move note edge > Ignoring selection; Stretch notes > Just stretch; Stretch notes > Ignoring snap.

## MIDI piano roll

### MIDI piano roll: left drag

| Modifier | Default | Mine |
|---|---|---|
| Default action | Insert note, drag to extend or change pitch | **Marquee select notes** |
| Shift | Insert note ignoring snap, drag to extend or change pitch |  |
| Ctrl | Copy selected notes |  |
| Alt | Erase notes | **Insert note, drag to extend** |
| Shift+Alt | Paint notes ignoring snap |  |
| Ctrl+Alt | Paint a straight line of notes |  |
| Shift+Ctrl+Alt | Paint notes and chords |  |

Available: No action; Insert note > Just insert; Insert note > Ignoring snap; Insert note > Ignoring vertical drag; Insert note > Then drag to extend or change pitch; Insert note > Then drag to edit velocity; Insert note > Then drag to move; Insert note > Ignoring scale/key; Paint notes > Just paint; Paint notes > Ignoring snap; Paint notes > Or chords; Paint notes > Horizontally; Paint notes > Vertically; Paint notes > In a line; Erase notes; Marquee select notes > Just select; Marquee select notes > Ignoring snap; Marquee select notes > Set time selection; Marquee select notes > Toggle selection; Marquee select notes > Add to selection; Select time; Select time ignoring snap; Scrub preview MIDI; Select touched notes > Just select; Select touched notes > Toggle selection; Copy selected notes > Just copy; Copy selected notes > Ignoring snap; Move selected notes > Just move; Move selected notes > Ignoring snap.

### MIDI piano roll: left click

| Modifier | Default | Mine |
|---|---|---|
| Default action | Deselect all notes and move edit cursor | **Deselect all notes** |
| Ctrl | Deselect all notes and move edit cursor ignoring snap |  |
| Alt | Deselect all notes | **Insert note** |
| Shift+Alt | Insert note ignoring snap |  |
| Shift+Ctrl+Alt | Insert note |  |

Available: No action; Deselect all notes and move edit cursor; Deselect all notes and move edit cursor ignoring snap; Deselect all notes; Insert note > Just insert; Insert note > Ignoring snap; Insert note > Add to selection; Set draw channel lower; Set draw channel higher.

### MIDI piano roll: double click

| Modifier | Default | Mine |
|---|---|---|
| Default action | Insert note |  |
| Shift | Insert note ignoring snap |  |

Available: No action; Insert note; Insert note ignoring snap.

## MIDI ruler

### MIDI ruler: left drag

| Modifier | Default | Mine |
|---|---|---|
| Default action | Edit loop point (ruler) or time selection (piano roll) |  |
| Shift | Move loop points (ruler) or time selection (piano roll) |  |
| Ctrl | Edit loop point (ruler) or time selection (piano roll) ignoring snap |  |
| Shift+Ctrl | Move loop points (ruler) or time selection (piano roll) ignoring snap |  |
| Alt | Edit loop point and time selection together |  |
| Shift+Alt | Move loop points and time selection together |  |
| Ctrl+Alt | Edit loop point and time selection together ignoring snap |  |
| Shift+Ctrl+Alt | Move loop points and time selection together ignoring snap |  |

Available: No action; Edit loop point (ruler) or time selection (piano roll); Edit loop point (ruler) or time selection (piano roll) ignoring snap; Move loop points (ruler) or time selection (piano roll); Move loop points (ruler) or time selection (piano roll) ignoring snap; Edit loop point and time selection together; Edit loop point and time selection together ignoring snap; Move loop points and time selection together; Move loop points and time selection together ignoring snap.

### MIDI ruler: left click

| Modifier | Default | Mine |
|---|---|---|
| Default action | Move edit cursor |  |
| Shift | Select notes or CC in time selection |  |
| Ctrl | Move edit cursor ignoring snap |  |
| Alt | Clear loop or time selection |  |

Available: No action; Move edit cursor; Move edit cursor ignoring snap; Select notes or CC in time selection; Clear loop or time selection.

### MIDI ruler: double click

| Modifier | Default | Mine |
|---|---|---|
| Default action | Zoom to selected notes/CC, or to loop selection |  |

Available: No action; Zoom to selected notes/CC, or to loop selection.

## MIDI ruler lanes

### MIDI ruler lanes: left drag

| Modifier | Default | Mine |
|---|---|---|
| Default action | Hand scroll |  |
| Ctrl | Hand scroll and horizontal zoom |  |

Available: No action; Hand scroll and horizontal zoom > Hand scroll; Hand scroll and horizontal zoom > Horizontal zoom; Hand scroll and horizontal zoom > Move edit cursor; Hand scroll and horizontal zoom > Invert.

## MIDI source loop end marker

### MIDI source loop end marker: left drag

| Modifier | Default | Mine |
|---|---|---|
| Default action | Edit MIDI source loop length |  |
| Shift | Edit MIDI source loop length ignoring snap |  |
| Alt | Stretch MIDI source loop length |  |
| Shift+Alt | Stretch MIDI source loop length ignoring snap |  |

Available: No action; Edit MIDI source loop length; Edit MIDI source loop length ignoring snap; Stretch MIDI source loop length; Stretch MIDI source loop length ignoring snap.

## Marker

### Marker: left drag

| Modifier | Default | Mine |
|---|---|---|
| Default action | Move marker |  |
| Shift | Move marker ignoring snap |  |
| Ctrl | Copy marker |  |
| Shift+Ctrl | Copy marker ignoring snap |  |
| Alt | Move marker between lanes only |  |

Available: No action; Move marker > Just move; Move marker > Ignoring snap; Move marker > No lane change; Move marker > Between lanes only; Copy marker > Just copy; Copy marker > Ignoring snap; Copy marker > No lane change; Copy marker > Between lanes only.

## Media item

### Media item: left drag

| Modifier | Default | Mine |
|---|---|---|
| Default action | Move item ignoring time selection |  |
| Shift | Move item ignoring snap and time selection |  |
| Ctrl | Copy item |  |
| Shift+Ctrl | Copy item ignoring snap |  |
| Alt | Move item contents ignoring snap | **Copy item** |
| Shift+Alt | Adjust take pitch (fine) |  |
| Ctrl+Alt | Render item to new file |  |
| Shift+Ctrl+Alt | Copy item, pooling MIDI source data |  |

Available: No action; Move item > Just move; Move item > Ignoring snap; Move item > Ignoring time selection; Move item > Ignoring selection/grouping; Move item > Horizontally; Move item > Vertically; Move item > Also move time selection; Move item > Disable ripple edit; Move item > Ripple edit this track; Move item > Ripple edit all tracks; Copy item > Just copy; Copy item > Ignoring snap; Copy item > Ignoring time selection; Copy item > Vertically; Copy item > Also move time selection; Copy item > Pool source data; Move item contents > Just move; Move item contents > Ignoring snap; Move item contents > Ignoring selection/grouping; Move item contents > Ripple edit adjacent items; Move item contents > Ripple edit earlier adjacent items; Move item contents > And right edge, ripple edit later items; Move item contents > And right edge, respect toolbar ripple; Move item loop section contents > Just adjust; Move item loop section contents > Ignoring snap; Move item edges but not contents; Render item to new file; Open source file in editor or external application; Adjust item volume; Adjust item volume (fine); Adjust take pan; Adjust take pitch (semitones); Adjust take pitch (fine); Marquee select items > Just select; Marquee select items > Ignoring snap; Marquee select items > Set time selection; Marquee select items > Toggle selection; Marquee select items > Add to selection; Marquee zoom; Select razor edit area > Just select; Select razor edit area > Ignoring snap; Select razor edit area > Set time selection; Select razor edit area > Add to selection; Select time; Select time ignoring snap; Add spectral edit to all channels; Add spectral edit to one channel; Add take marker with length; Add take marker with length ignoring snap.

### Media item: left click

| Modifier | Default | Mine |
|---|---|---|
| Default action | Select item and move edit cursor | **Select item** |
| Shift | Add items to selection, if already selected extend time selection |  |
| Ctrl | Toggle item selection |  |
| Shift+Ctrl | Select item and move edit cursor ignoring snap |  |
| Alt | Select item ignoring grouping |  |
| Shift+Alt | Select razor edit area |  |
| Ctrl+Alt | Add stretch marker |  |

Available: Select item > Just select; Select item > Move edit cursor ignoring snap; Select item > Ignoring grouping; Select item > Move edit cursor; Toggle item selection > Just toggle; Toggle item selection > Ignoring grouping; Toggle item selection > Set time selection; Add to item selection > Just add; Add to item selection > Extend time selection ignoring snap; Add to item selection > Ignoring grouping; Add to item selection > Set time selection; Add to item selection > Extend time selection; Add to item selection > If already selected, extend time selection; Extend time selection; Extend time selection ignoring snap; Split item > Just split; Split item > Ignoring snap; Split item > Ignoring grouping; Select razor edit area; Add razor edit area to selection; Add razor edit area to selection, including space between items; Add fixed lane comp area; Restore previous zoom/scroll; Restore previous zoom; Add stretch marker; Add/edit take marker; Play only this lane; Toggle playing this lane; Play all lanes; Play no lanes.

### Media item: double click

| Modifier | Default | Mine |
|---|---|---|
| Default action | MIDI: open in editor, Subprojects: open project, Audio: show media item properties |  |
| Shift | Set time selection to item |  |
| Ctrl | Set loop points to item |  |
| Alt | Open media item in external editor |  |
| Shift+Alt | Show take list |  |
| Ctrl+Alt | Show take comps list |  |

Available: No action; Open media item in external editor; Set time selection to item; Set loop points to item; Show take list; Show take comps list; Show media item properties; Show media item source properties; MIDI: open in editor, Subprojects: open project, Audio: show media item properties; Add fixed lane comp area.

## Media item bottom half

### Media item bottom half: left drag

| Modifier | Default | Mine |
|---|---|---|
| Default action | Pass through to item drag context |  |

Available: Pass through to item drag context; Move item > Just move; Move item > Ignoring snap; Move item > Ignoring time selection; Move item > Ignoring selection/grouping; Move item > Horizontally; Move item > Vertically; Move item > Also move time selection; Move item > Disable ripple edit; Move item > Ripple edit this track; Move item > Ripple edit all tracks; Copy item > Just copy; Copy item > Ignoring snap; Copy item > Ignoring time selection; Copy item > Vertically; Copy item > Also move time selection; Copy item > Pool source data; Move item contents > Just move; Move item contents > Ignoring snap; Move item contents > Ignoring selection/grouping; Move item contents > Ripple edit adjacent items; Move item contents > Ripple edit earlier adjacent items; Move item contents > And right edge, ripple edit later items; Move item contents > And right edge, respect toolbar ripple; Move item loop section contents > Just adjust; Move item loop section contents > Ignoring snap; Move item edges but not contents; Render item to new file; Open source file in editor or external application; Adjust item volume; Adjust item volume (fine); Adjust take pan; Adjust take pitch (semitones); Adjust take pitch (fine); Marquee select items > Just select; Marquee select items > Ignoring snap; Marquee select items > Set time selection; Marquee select items > Toggle selection; Marquee select items > Add to selection; Marquee zoom; Select razor edit area > Just select; Select razor edit area > Ignoring snap; Select razor edit area > Set time selection; Select razor edit area > Add to selection; Select time; Select time ignoring snap; Add spectral edit to all channels; Add spectral edit to one channel; Add take marker with length; Add take marker with length ignoring snap.

### Media item bottom half: left click

| Modifier | Default | Mine |
|---|---|---|
| Default action | Pass through to item click context |  |

Available: Pass through to item click context; Select item > Just select; Select item > Move edit cursor ignoring snap; Select item > Ignoring grouping; Select item > Move edit cursor; Toggle item selection > Just toggle; Toggle item selection > Ignoring grouping; Toggle item selection > Set time selection; Add to item selection > Just add; Add to item selection > Extend time selection ignoring snap; Add to item selection > Ignoring grouping; Add to item selection > Set time selection; Add to item selection > Extend time selection; Add to item selection > If already selected, extend time selection; Extend time selection; Extend time selection ignoring snap; Split item > Just split; Split item > Ignoring snap; Split item > Ignoring grouping; Select razor edit area; Add razor edit area to selection; Add razor edit area to selection, including space between items; Add fixed lane comp area; Restore previous zoom/scroll; Restore previous zoom; Add stretch marker; Add/edit take marker; Play only this lane; Toggle playing this lane; Play all lanes; Play no lanes.

### Media item bottom half: double click

| Modifier | Default | Mine |
|---|---|---|
| Default action | Pass through to item double-click context |  |

Available: Pass through to item double-click context; Open media item in external editor; Set time selection to item; Set loop points to item; Show take list; Show take comps list; Show media item properties; Show media item source properties; MIDI: open in editor, Subprojects: open project, Audio: show media item properties; Add fixed lane comp area.

## Media item edge

### Media item edge: left drag

| Modifier | Default | Mine |
|---|---|---|
| Default action | Move edge (relative edge edit) |  |
| Shift | Move edge ignoring snap (relative edge edit) |  |
| Ctrl | Move edge ignoring selection/grouping |  |
| Shift+Ctrl | Move edge ignoring snap and selection/grouping |  |
| Alt | Stretch item (relative edge edit) |  |
| Shift+Alt | Stretch item ignoring snap (relative edge edit) |  |
| Ctrl+Alt | Stretch item ignoring selection/grouping |  |
| Shift+Ctrl+Alt | Stretch item ignoring snap and selection/grouping |  |

Available: No action; Move edge > Just move; Move edge > Ignoring snap; Move edge > Ignoring selection/grouping; Move edge > Relative edge edit; Move edge > Without changing fade-in end (fade-out start) time; Move edge > Ripple edit this track; Move edge > Ripple edit all tracks; Stretch item > Just stretch; Stretch item > Ignoring snap; Stretch item > Ignoring selection/grouping; Stretch item > Relative edge edit; Stretch item > Ripple edit this track; Stretch item > Ripple edit all tracks; Adjust item loop section start/end > Just adjust; Adjust item loop section start/end > Ignoring snap; Select razor edit area > Just select; Select razor edit area > Ignoring snap; Select razor edit area > Set time selection; Select razor edit area > Add to selection.

### Media item edge: double click

| Modifier | Default | Mine |
|---|---|---|
| Default action | No action |  |

Available: No action.

## Media item fade intersection

### Media item fade intersection: left drag

| Modifier | Default | Mine |
|---|---|---|
| Default action | Move both fades |  |
| Shift | Move both fades ignoring snap |  |
| Ctrl | Adjust length of both fades preserving intersection ignoring snap |  |
| Shift+Ctrl | Move both fades ignoring snap and selection/grouping |  |
| Alt | Adjust both fade curves |  |
| Shift+Alt | Move both fades and stretch items ignoring snap |  |
| Shift+Ctrl+Alt | Move both fades and stretch items ignoring snap and selection/grouping |  |

Available: No action; Move both fades > Just move; Move both fades > Stretch; Move both fades > Ignoring snap; Move both fades > Ignoring selection/grouping; Move both fades > Relative edge edit; Adjust length of both fades > Just adjust length; Adjust length of both fades > Ignoring snap; Adjust length of both fades > Ignoring selection/grouping; Adjust length of both fades > Relative edge edit; Adjust both fade curves > Just adjust curve; Adjust both fade curves > Ignoring selection/grouping; Adjust both fade curves > Horizontally.

### Media item fade intersection: left click

| Modifier | Default | Mine |
|---|---|---|
| Default action | No action |  |
| Ctrl | Set both fades to next shape |  |
| Shift+Ctrl | Set both fades to previous shape |  |
| Alt | Delete fade/crossfade |  |

Available: No action; Delete fade/crossfade; Delete fade/crossfade ignoring selection; Set both fades to previous shape; Set both fades to next shape; Set both fades to previous shape ignoring selection; Set both fades to next shape ignoring selection; Open crossfade editor.

### Media item fade intersection: double click

| Modifier | Default | Mine |
|---|---|---|
| Default action | Open crossfade editor |  |
| Alt | Reset to default crossfade |  |

Available: No action; Open crossfade editor; Reset to default crossfade.

## Media item fade/autocrossfade

### Media item fade/autocrossfade: left drag

| Modifier | Default | Mine |
|---|---|---|
| Default action | Move fade ignoring snap | **Move fade (relative edge edit)** |
| Shift | Move crossfade ignoring snap |  |
| Ctrl | Move fade ignoring snap and selection/grouping |  |
| Shift+Ctrl | Move crossfade ignoring snap and selection/grouping |  |
| Alt | Move fade and stretch crossfaded items ignoring snap |  |
| Shift+Alt | Move crossfade and stretch items ignoring snap |  |
| Ctrl+Alt | Move fade ignoring snap (relative edge edit) |  |
| Shift+Ctrl+Alt | Move crossfade and stretch items ignoring snap and selection/grouping |  |

Available: No action; Move fade > Just move; Move fade > Stretch; Move fade > Ignoring snap; Move fade > Ignoring selection/grouping; Move fade > Relative edge edit; Move fade > Ignoring crossfaded items; Move crossfade > Just move; Move crossfade > Stretch; Move crossfade > Ignoring snap; Move crossfade > Ignoring selection/grouping; Move crossfade > Relative edge edit; Adjust fade curve > Just adjust curve; Adjust fade curve > Ignoring selection/grouping; Adjust fade curve > Relative edge edit; Adjust fade curve > Ignoring crossfaded items.

### Media item fade/autocrossfade: left click

| Modifier | Default | Mine |
|---|---|---|
| Default action | No action |  |
| Ctrl | Set fade/crossfade to next shape |  |
| Shift+Ctrl | Set fade/crossfade to previous shape |  |
| Alt | Delete fade/crossfade |  |

Available: No action; Delete fade/crossfade; Delete fade/crossfade ignoring selection; Set fade/crossfade to previous shape; Set fade/crossfade to next shape; Set fade/crossfade to previous shape ignoring selection; Set fade/crossfade to next shape ignoring selection; Open crossfade editor.

### Media item fade/autocrossfade: double click

| Modifier | Default | Mine |
|---|---|---|
| Default action | Open crossfade editor |  |

Available: No action; Open crossfade editor; Delete item fade/crossfade.

## Media item stretch marker

### Media item stretch marker: left drag

| Modifier | Default | Mine |
|---|---|---|
| Default action | Move stretch marker |  |
| Shift | Move stretch marker ignoring snap |  |
| Ctrl | Move stretch marker ignoring selection/grouping |  |
| Shift+Ctrl | Move stretch marker ignoring snap and selection/grouping |  |
| Alt | Move contents under stretch marker |  |
| Shift+Alt | Move stretch marker pair |  |
| Ctrl+Alt | Move contents under stretch marker ignoring selection/grouping |  |
| Shift+Ctrl+Alt | Move stretch marker pair ignoring snap |  |

Available: No action; Move stretch marker > Just move; Move stretch marker > Ignoring snap; Move stretch marker > Ignoring selection/grouping; Move stretch marker > Act on pair of stretch markers; Move contents under stretch marker > Just move; Move contents under stretch marker > Ignoring selection/grouping; Move contents under stretch marker > Act on pair of stretch markers; Move stretch marker preserving left-hand rate > Just move; Move stretch marker preserving left-hand rate > Ignoring snap; Move stretch marker preserving left-hand rate > Ignoring selection/grouping; Move stretch marker preserving all rates (rate envelope mode)  > Just move; Move stretch marker preserving all rates (rate envelope mode)  > Ignoring snap; Move stretch marker preserving all rates (rate envelope mode)  > Ignoring selection/grouping; Ripple stretch marker > Just ripple; Ripple stretch marker > Ignoring snap; Ripple stretch marker > Ignoring selection/grouping; Ripple contents under stretch markers > Just ripple; Ripple contents under stretch markers > Ignoring selection/grouping.

### Media item stretch marker: double click

| Modifier | Default | Mine |
|---|---|---|
| Default action | Reset stretch marker rate to 1.0 |  |
| Ctrl | Edit stretch marker rate |  |

Available: No action; Reset stretch marker rate to 1.0; Edit stretch marker rate.

## Media item stretch marker rate

### Media item stretch marker rate: left drag

| Modifier | Default | Mine |
|---|---|---|
| Default action | Edit stretch marker rate, ripple markers |  |
| Shift | Edit stretch marker rate |  |
| Ctrl | Edit stretch marker rate preserving marker positions (rate envelope mode) |  |
| Shift+Ctrl | Edit stretch marker rate, move contents under marker, ripple markers |  |
| Alt | Edit stretch marker rates on both sides, ripple markers |  |
| Shift+Alt | Edit stretch marker rates on both sides |  |
| Ctrl+Alt | Edit stretch marker rates on both sides preserving marker positions (rate envelope mode) |  |
| Shift+Ctrl+Alt | Edit stretch marker rates on both sides, move contents under marker, ripple markers |  |

Available: No action; Edit stretch marker rate > Just edit; Edit stretch marker rate > Ignoring selection/grouping; Edit stretch marker rate > Move item contents; Edit stretch marker rate > Ripple stretch markers; Edit stretch marker rate > Edit rates on both sides of marker; Edit stretch marker rate preserving all marker positions (rate envelope mode)  > Just edit; Edit stretch marker rate preserving all marker positions (rate envelope mode)  > Ignoring selection/grouping; Edit stretch marker rate preserving all marker positions (rate envelope mode)  > Edit rates on both sides of marker.

## Media item take marker

### Media item take marker: left drag

| Modifier | Default | Mine |
|---|---|---|
| Default action | Move take marker |  |
| Shift | Move take marker ignoring snap |  |
| Ctrl | Copy take marker |  |
| Shift+Ctrl | Copy take marker ignoring snap |  |
| Alt | Move take marker end position |  |
| Shift+Alt | Move take marker end position ignoring snap |  |

Available: No action; Move take marker; Move take marker ignoring snap; Move take marker start position; Move take marker start position ignoring snap; Move take marker end position; Move take marker end position ignoring snap; Copy take marker; Copy take marker ignoring snap.

### Media item take marker: left click

| Modifier | Default | Mine |
|---|---|---|
| Default action | No action |  |
| Shift | Up-rank take marker |  |
| Shift+Ctrl | Down-rank take marker |  |
| Alt | Delete take marker |  |

Available: No action; Delete take marker; Up-rank take marker; Down-rank take marker; Cycle through up-rank/down-rank levels; Edit take marker; Set take marker color.

### Media item take marker: double click

| Modifier | Default | Mine |
|---|---|---|
| Default action | Edit take marker |  |
| Shift | Up-rank take marker |  |
| Shift+Ctrl | Down-rank take marker |  |

Available: No action; Edit take marker; Set take marker color; Delete take marker; Up-rank take marker; Down-rank take marker; Cycle through up-rank/down-rank levels.

## Mixer control panel

### Mixer control panel: double click

| Modifier | Default | Mine |
|---|---|---|
| Default action | Zoom view to track |  |

Available: No action; Select all media items on track; Toggle selection for all media items on track; Add all media items on track to selection; Zoom view to track.

### Mixer control panel: mouse wheel

| Modifier | Default | Mine |
|---|---|---|
| Default action | Scroll MCP |  |
| Shift | No action |  |
| Ctrl | No action |  |
| Shift+Ctrl | No action |  |
| Alt | No action |  |
| Shift+Alt | No action |  |
| Ctrl+Alt | No action |  |
| Shift+Ctrl+Alt | No action |  |
| Win | No action |  |
| Shift+Win | No action |  |
| Ctrl+Win | No action |  |
| Shift+Ctrl+Win | No action |  |
| Alt+Win | No action |  |
| Shift+Alt+Win | No action |  |
| Ctrl+Alt+Win | No action |  |
| Shift+Ctrl+Alt+Win | No action |  |

Available: No action; Scroll MCP; Scroll MCP reversed; Passthrough.

### Mixer control panel: mouse horizontal wheel

| Modifier | Default | Mine |
|---|---|---|
| Default action | Scroll MCP |  |
| Shift | No action |  |
| Ctrl | No action |  |
| Shift+Ctrl | No action |  |
| Alt | No action |  |
| Shift+Alt | No action |  |
| Ctrl+Alt | No action |  |
| Shift+Ctrl+Alt | No action |  |
| Win | No action |  |
| Shift+Win | No action |  |
| Ctrl+Win | No action |  |
| Shift+Ctrl+Win | No action |  |
| Alt+Win | No action |  |
| Shift+Alt+Win | No action |  |
| Ctrl+Alt+Win | No action |  |
| Shift+Ctrl+Alt+Win | No action |  |

Available: No action; Scroll MCP; Scroll MCP reversed; Passthrough.

## Razor edit area

### Razor edit area: left drag

| Modifier | Default | Mine |
|---|---|---|
| Default action | Move areas |  |
| Shift | Move areas ignoring snap |  |
| Ctrl | Copy areas |  |
| Shift+Ctrl | Copy areas ignoring snap |  |
| Alt | Move areas ignoring envelope type |  |
| Shift+Alt | Move areas ignoring envelope type and snap |  |
| Ctrl+Alt | Copy areas ignoring envelope type |  |
| Shift+Ctrl+Alt | Copy areas ignoring envelope type and snap |  |

Available: No action; Move area > Just move; Move area > Ignoring snap; Move area > On one axis only; Move area > Horizontally; Move area > Vertically; Move area > Disable ripple edit; Move area > Ripple edit this track; Move area > Ripple edit all tracks; Move area > Ignoring envelope type; Move area > Without moving contents; Copy area > Just copy; Copy area > Ignoring snap; Copy area > On one axis only; Copy area > Horizontally; Copy area > Vertically; Copy area > Ignoring envelope type.

### Razor edit area: left click

| Modifier | Default | Mine |
|---|---|---|
| Default action | No action |  |
| Shift | Split media items at area edges |  |
| Shift+Ctrl | Create fixed lane comp area |  |
| Alt | Remove one area |  |
| Shift+Alt | Remove areas |  |
| Shift+Ctrl+Alt | Delete area contents |  |

Available: No action; Remove one area; Remove one area ignoring track grouping; Remove areas; Delete area contents; Split media items at area edges; Move areas backwards without contents; Move areas forwards without contents; Move areas up without contents; Move areas down without contents; Set loop points to razor edit area; Create fixed lane comp area.

## Razor edit edge

### Razor edit edge: left drag

| Modifier | Default | Mine |
|---|---|---|
| Default action | Move edges |  |
| Shift | Move edges ignoring snap |  |
| Alt | Stretch areas |  |
| Shift+Alt | Stretch areas ignoring snap |  |

Available: No action; Move edge > Just move; Move edge > Ignoring snap; Stretch edge > Just stretch; Stretch edge > Ignoring snap.

## Razor edit envelope area

### Razor edit envelope area: left drag

| Modifier | Default | Mine |
|---|---|---|
| Default action | Move or tilt envelope vertically |  |
| Ctrl | Expand or compress envelope range |  |
| Shift+Ctrl | Expand or compress envelope range toward top/bottom |  |
| Ctrl+Alt | Move or tilt envelope vertically (fine) |  |

Available: No action; Move or tilt envelope vertically; Move or tilt envelope vertically (fine); Expand or compress envelope range; Expand or compress envelope range toward top/bottom.

## Region

### Region: left drag

| Modifier | Default | Mine |
|---|---|---|
| Default action | Move region and contents |  |
| Shift | Move region and contents ignoring snap |  |
| Ctrl | Copy region and contents |  |
| Shift+Ctrl | Copy region and contents ignoring snap |  |
| Alt | Move region but not contents |  |
| Shift+Alt | Move region but not contents ignoring snap |  |
| Ctrl+Alt | Copy region but not contents |  |
| Shift+Ctrl+Alt | Copy region but not contents ignoring snap |  |

Available: No action; Region and contents > Just move; Region and contents > Copy; Region and contents > Ignoring snap; Region and contents > No lane change; Region but not contents > Just move; Region but not contents > Copy; Region but not contents > Ignoring snap; Region but not contents > No lane change; Region but not contents > Between lanes only.

## Region edge

### Region edge: left drag

| Modifier | Default | Mine |
|---|---|---|
| Default action | Move region edge |  |
| Shift | Move region edge ignoring snap |  |

Available: No action; Move region edge; Move region edge ignoring snap.

## Region/marker

### Region/marker: left click

| Modifier | Default | Mine |
|---|---|---|
| Default action | Select region or marker |  |
| Shift | Add region or marker to selection |  |
| Ctrl | Toggle region or marker selection |  |
| Alt | Delete region or marker |  |

Available: No action; Select region or marker; Add region or marker to selection; Toggle region or marker selection; Delete region or marker.

### Region/marker: double click

| Modifier | Default | Mine |
|---|---|---|
| Default action | Set loop points to region, or edit marker |  |
| Shift | Edit region or marker |  |
| Ctrl | Set time selection |  |
| Shift+Alt | Set loop points |  |
| Ctrl+Alt | Set loop points and time selection |  |

Available: No action; Set loop points to region, or edit marker; Set time selection; Set loop points; Set loop points and time selection; Edit region or marker.

## Ruler

### Ruler: left drag

| Modifier | Default | Mine |
|---|---|---|
| Default action | Edit loop point |  |
| Shift | Move loop points |  |
| Ctrl | Edit loop point ignoring snap |  |
| Shift+Ctrl | Move loop points ignoring snap |  |
| Alt | Edit loop point and time selection together |  |
| Shift+Alt | Move loop points and time selection together |  |
| Ctrl+Alt | Edit loop point and time selection together ignoring snap |  |
| Shift+Ctrl+Alt | Move loop points and time selection together ignoring snap |  |

Available: No action; Edit loop point; Edit loop point ignoring snap; Move loop points; Move loop points ignoring snap; Edit loop point and time selection together; Edit loop point and time selection together ignoring snap; Move loop points and time selection together; Move loop points and time selection together ignoring snap; Hand scroll and horizontal zoom > Hand scroll; Hand scroll and horizontal zoom > Horizontal zoom; Hand scroll and horizontal zoom > Move edit cursor; Hand scroll and horizontal zoom > Invert.

### Ruler: left click

| Modifier | Default | Mine |
|---|---|---|
| Default action | Move edit cursor |  |
| Shift | Extend loop points |  |
| Ctrl | Move edit cursor ignoring snap |  |
| Shift+Ctrl | Extend loop points ignoring snap |  |
| Alt | Seek playback without moving edit cursor |  |
| Ctrl+Alt | Clear loop points |  |

Available: No action; Move edit cursor; Move edit cursor ignoring snap; Extend loop points; Extend loop points ignoring snap; Clear loop points; Seek playback without moving edit cursor; Restore previous zoom/scroll; Restore previous zoom level.

### Ruler: double click

| Modifier | Default | Mine |
|---|---|---|
| Default action | Set loop points to region |  |
| Ctrl | Set time selection to region |  |
| Alt | Set loop points and time selection to region |  |

Available: No action; Set loop points to region; Set time selection to region; Set loop points and time selection to region; Restore previous zoom/scroll; Restore previous zoom level.

## Ruler lane

### Ruler lane: left drag

| Modifier | Default | Mine |
|---|---|---|
| Default action | Hand scroll |  |
| Shift | Add marker |  |
| Ctrl | Hand scroll and horizontal zoom |  |
| Alt | Draw region |  |

Available: No action; Hand scroll and horizontal zoom > Hand scroll; Hand scroll and horizontal zoom > Horizontal zoom; Hand scroll and horizontal zoom > Move edit cursor; Hand scroll and horizontal zoom > Invert; Draw region; Draw region ignoring snap; Add marker; Add marker ignoring snap.

## Ruler lane header

### Ruler lane header: double click

| Modifier | Default | Mine |
|---|---|---|
| Default action | Select all regions/markers in lane |  |
| Shift | Add all regions/markers in lane to selection |  |
| Ctrl | Toggle selection for all regions/markers in lane |  |
| Shift+Ctrl | Set lane as default for new regions and markers |  |
| Alt | Delete lane, keep regions/markers |  |

Available: No action; Delete lane, delete regions/markers; Delete lane, keep regions/markers; Keep lane, delete regions/markers; Select all regions/markers in lane; Add all regions/markers in lane to selection; Toggle selection for all regions/markers in lane; Set lane as default for new regions; Set lane as default for new markers; Set lane as default for new regions and markers.

## Sample edit

### Sample edit: left drag

| Modifier | Default | Mine |
|---|---|---|
| Default action | Draw sample edit |  |
| Ctrl | Draw sample edit vertically |  |
| Alt | Delete sample edit |  |
| Shift+Alt | Set sample value to zero |  |
| Ctrl+Alt | Draw sample edit vertically (fine) |  |

Available: No action; Draw sample edit; Draw sample edit vertically; Draw sample edit vertically (fine); Delete sample edit; Set sample value to zero.

## Tempo/time signature marker

### Tempo/time signature marker: left drag

| Modifier | Default | Mine |
|---|---|---|
| Default action | Move tempo marker |  |
| Shift | Move tempo marker ignoring snap |  |
| Ctrl | Move tempo marker, adjusting previous tempo |  |
| Ctrl+Alt | Move tempo marker, adjusting previous and current tempo |  |

Available: No action; Move tempo marker; Move tempo marker ignoring snap; Move tempo marker, adjusting previous tempo; Move tempo marker, adjusting previous and current tempo.

## Track

### Track: left drag

| Modifier | Default | Mine |
|---|---|---|
| Default action | Select time | **Marquee select items** |
| Shift | Move time selection |  |
| Ctrl | Draw a copy of the selected media item |  |
| Shift+Ctrl | Draw a copy of the selected media item ignoring snap |  |
| Alt | none | **Draw an empty MIDI item** |
| Ctrl+Alt | Draw a copy of the selected media item, pooling MIDI source data |  |
| Shift+Ctrl+Alt | Draw a copy of the selected media item ignoring snap, pooling MIDI source data |  |

Available: No action; Draw a copy of the selected media item > Just draw; Draw a copy of the selected media item > Ignoring snap; Draw a copy of the selected media item > Source on same track; Draw a copy of the selected media item > Pool source data; Draw a copy of the selected media item > Loop visible or time-selected section; Draw an empty MIDI item > Just draw; Draw an empty MIDI item > Ignoring snap; Marquee select items > Just select; Marquee select items > Ignoring snap; Marquee select items > Set time selection; Marquee select items > Toggle selection; Marquee select items > Add to selection; Marquee zoom; Select razor edit area > Just select; Select razor edit area > Ignoring snap; Select razor edit area > Set time selection; Select razor edit area > Add to selection; Select time; Select time ignoring snap; Edit loop points; Edit loop points ignoring snap; Move time selection; Move time selection ignoring snap.

### Track: left click

| Modifier | Default | Mine |
|---|---|---|
| Default action | Deselect all items and move edit cursor | **Deselect all items** |
| Shift | Extend time selection |  |
| Ctrl | Deselect all items and move edit cursor ignoring snap |  |
| Shift+Ctrl | Extend time selection ignoring snap |  |
| Alt | Deselect all items | **Insert new MIDI item...** |
| Ctrl+Alt | Clear time selection |  |

Available: No action; Deselect all items and move edit cursor; Deselect all items and move edit cursor ignoring snap; Deselect all items; Extend time selection; Extend time selection ignoring snap; Clear time selection; Restore previous zoom/scroll; Restore previous zoom level.

### Track: double click

| Modifier | Default | Mine |
|---|---|---|
| Default action | No action |  |

Available: No action.

## Track control panel

### Track control panel: double click

| Modifier | Default | Mine |
|---|---|---|
| Default action | Select all media items on track |  |
| Shift | Add all media items on track to selection |  |
| Ctrl | Toggle selection for all media items on track |  |

Available: No action; Select all media items on track; Toggle selection for all media items on track; Add all media items on track to selection; Zoom view to track; Restore previous zoom/scroll; Restore previous zoom level.

### Track control panel: mouse wheel

| Modifier | Default | Mine |
|---|---|---|
| Default action | Scroll TCP |  |
| Shift | Passthrough |  |
| Ctrl | Adjust vertical zoom |  |
| Shift+Ctrl | Passthrough |  |
| Alt | Passthrough |  |
| Shift+Alt | Passthrough |  |
| Ctrl+Alt | Passthrough |  |
| Shift+Ctrl+Alt | Passthrough |  |
| Win | Passthrough |  |
| Shift+Win | Passthrough |  |
| Ctrl+Win | Passthrough |  |
| Shift+Ctrl+Win | Passthrough |  |
| Alt+Win | Passthrough |  |
| Shift+Alt+Win | Passthrough |  |
| Ctrl+Alt+Win | Passthrough |  |
| Shift+Ctrl+Alt+Win | Passthrough |  |

Available: No action; Scroll TCP; Scroll TCP reversed; Adjust vertical zoom; Passthrough.

### Track control panel: mouse horizontal wheel

| Modifier | Default | Mine |
|---|---|---|
| Default action | Passthrough |  |
| Shift | Passthrough |  |
| Ctrl | Passthrough |  |
| Shift+Ctrl | Passthrough |  |
| Alt | Passthrough |  |
| Shift+Alt | Passthrough |  |
| Ctrl+Alt | Passthrough |  |
| Shift+Ctrl+Alt | Passthrough |  |
| Win | Passthrough |  |
| Shift+Win | Passthrough |  |
| Ctrl+Win | Passthrough |  |
| Shift+Ctrl+Win | Passthrough |  |
| Alt+Win | Passthrough |  |
| Shift+Alt+Win | Passthrough |  |
| Ctrl+Alt+Win | Passthrough |  |
| Shift+Ctrl+Alt+Win | Passthrough |  |

Available: No action; Scroll TCP; Scroll TCP reversed; Adjust vertical zoom; Passthrough.
