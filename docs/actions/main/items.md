# Actions: items and takes

[Index](../../README.md)

- [Comp takes](#comp-takes)
- [Fixed lane comp area](#fixed-lane-comp-area)
- [Item](#item)
- [Item edit](#item-edit)
- [Item grouping](#item-grouping)
- [Item navigation](#item-navigation)
- [Item properties](#item-properties)
- [Items](#items)
- [Media item](#media-item)
- [Peaks](#peaks)
- [Razor edit](#razor-edit)
- [Sample edits](#sample-edits)
- [Spectrogram](#spectrogram)
- [Take](#take)
- [Transient detection sensitivity](#transient-detection-sensitivity)
- [Transient detection threshold](#transient-detection-threshold)
- [Video](#video)

## Comp takes

| ID | Action | Shortcut | Mine | State | My state |
|---|---|---|---|---|---|
| 41373 | Comp takes: Save/rename active comp... |  |  |  |  |
| 41374 | Comp takes: Remove active comp from list |  |  |  |  |
| 41375 | Comp takes: Activate previous comp |  |  |  |  |
| 41376 | Comp takes: Activate next comp |  |  |  |  |
| 41377 | Comp takes: Toggle select last comp (A/B) |  |  |  |  |
| 41378 | Comp takes: Move active comp to top lane |  |  |  |  |
| 41379 | Comp takes: Crop list to active comp |  |  |  |  |
| 41382 | Comp takes: Choose active comp for item under mouse (and all other items in the comp) |  |  |  |  |

## Fixed lane comp area

| ID | Action | Shortcut | Mine | State | My state |
|---|---|---|---|---|---|
| 40146 | Fixed lane comp area: Split comp area at mouse position ignoring snap |  |  |  |  |
| 41082 | Fixed lane comp area: Move up |  |  |  |  |
| 41083 | Fixed lane comp area: Move down |  |  |  |  |
| 42473 | Fixed lane comp area: Delete comp area but not media items |  |  |  |  |
| 42491 | Fixed lane comp area: Move comp area at mouse up |  |  |  |  |
| 42492 | Fixed lane comp area: Move comp area at mouse down |  |  |  |  |
| 42493 | Fixed lane comp area: Move comp area at mouse to lane under mouse |  |  |  |  |
| 42495 | Fixed lane comp area: Set loop points to comp area |  |  |  |  |
| 42496 | Fixed lane comp area: Delete comp area edge |  |  |  |  |
| 42504 | Fixed lane comp area: Set loop points to comp area at mouse |  |  |  |  |
| 42595 | Fixed lane comp area: Delete comp area edge at mouse |  |  |  |  |
| 42599 | Fixed lane comp area: Add comp area between previous and next comp areas for lane at mouse |  |  |  |  |
| 42600 | Fixed lane comp area: Split comp area at edit cursor |  |  |  |  |
| 42602 | Fixed lane comp area: Split media items at comp area edges |  |  |  |  |
| 42603 | Fixed lane comp area: Split media items at edges of comp area at mouse |  |  |  |  |
| 42613 | Fixed lane comp area: Add comp area from mouse position to next area or end of media |  |  |  |  |
| 42641 | Fixed lane comp area: Split comp area at mouse position |  |  |  |  |
| 42642 | Fixed lane comp area: Delete comp area |  |  |  |  |
| 42643 | Fixed lane comp area: Delete comp area at mouse |  |  |  |  |
| 42644 | Fixed lane comp area: Delete comp area at mouse but not media items |  |  |  |  |
| 42657 | Fixed lane comp area: Add comp area at time selection for lane at mouse |  |  |  |  |
| 42707 | Fixed lane comp area: Move comp area up for selected items |  |  |  |  |
| 42708 | Fixed lane comp area: Move comp area down for selected items |  |  |  |  |
| 42711 | Fixed lane comp area: Set loop points to comp area at mouse (half second preroll/postroll) |  |  |  |  |
| 42712 | Fixed lane comp area: Set loop points to comp area at mouse (one second preroll/postroll) |  |  |  |  |
| 43727 | Fixed lane comp area: Delete all unsynced comp areas |  |  |  |  |
| 43728 | Fixed lane comp area: Delete unsynced comp areas in time selection |  |  |  |  |

## Item

| ID | Action | Shortcut | Mine | State | My state |
|---|---|---|---|---|---|
| 40006 | Item: Remove items |  |  |  |  |
| 40012 | Item: Split items at edit or play cursor (select right) | S | **none** |  |  |
| 40014 | Item: Copy loop of selected area of audio items | Ctrl+Alt+L |  |  |  |
| 40058 | Item: Paste items/tracks (old-style handling of hidden tracks) |  |  |  |  |
| 40060 | Item: Copy selected area of items |  |  |  |  |
| 40061 | Item: Split items at time selection or razor edit | Shift+S |  |  |  |
| 40100 | Item: Set all media offline |  |  |  |  |
| 40101 | Item: Set all media online |  |  |  |  |
| 40109 | Item: Open items in primary external editor | Ctrl+Alt+E |  |  |  |
| 40132 | Item: Open item copies in primary external editor |  |  |  |  |
| 40153 | Item: Open in built-in MIDI editor (set default behavior in preferences) |  |  |  |  |
| 40182 | Item: Select all items |  |  |  |  |
| 40186 | Item: Split items at edit or play cursor (ignore grouping, select right) | Ctrl+Shift+S |  |  |  |
| 40196 | Item: Split items at play cursor (select right) | Alt+Shift+S |  |  |  |
| 40202 | Item: Open items in secondary external editor |  |  |  |  |
| 40203 | Item: Open item copies in secondary external editor |  |  |  |  |
| 40209 | Item: Apply track/take FX to items |  |  |  |  |
| 40229 | Item: Delete takes that are not up-ranked (no confirm) |  |  |  |  |
| 40257 | Item: Glue items, ignoring time selection, including leading fade-in and trailing fade-out |  |  |  |  |
| 40270 | Item: Reverse items to new take |  |  |  |  |
| 40289 | Item: Unselect (clear selection of) all items |  |  |  |  |
| 40299 | Item: Move to media source preferred position (BWF timecode start offset) |  |  |  |  |
| 40307 | Item: Cut selected area of items | Ctrl+Delete |  |  |  |
| 40312 | Item: Remove selected area of items |  |  |  |  |
| 40315 | Item: Auto trim/split items (remove silence)... |  |  |  |  |
| 40316 | Item: Quantize item positions to grid... |  |  |  |  |
| 40361 | Item: Apply track/take FX to items (mono output) |  |  |  |  |
| 40362 | Item: Glue items, ignoring time selection |  | **J** |  |  |
| 40421 | Item: Select all items in track |  |  |  |  |
| 40436 | Item: Apply track/take FX to items (MIDI output) |  |  |  |  |
| 40439 | Item: Set selected media online |  |  |  |  |
| 40440 | Item: Set selected media temporarily offline |  |  |  |  |
| 40508 | Item: Trim items to selected area |  |  |  |  |
| 40509 | Item: Fade items in to cursor |  |  |  |  |
| 40510 | Item: Fade items out from cursor |  |  |  |  |
| 40511 | Item: Trim items left of cursor |  |  |  |  |
| 40512 | Item: Trim items right of cursor |  |  |  |  |
| 40528 | Item: Select item under mouse cursor |  |  |  |  |
| 40529 | Item: Select item under mouse cursor (leaving other items selected) |  |  |  |  |
| 40530 | Item: Toggle selection of item under mouse cursor |  |  |  |  |
| 40541 | Item: Set snap offset to cursor |  |  |  |  |
| 40542 | Item: Set snap offset to nearest grid line |  |  |  |  |
| 40548 | Item: Heal splits in items |  |  |  |  |
| 40601 | Item: Render items to new take (preserve source type) |  |  |  |  |
| 40606 | Item: Glue items, expanding to time selection if any, including leading fade-in and trailing fade-out |  |  |  |  |
| 40611 | Item: Set item end to cursor |  |  |  |  |
| 40612 | Item: Set item end to source media end |  |  |  |  |
| 40638 | Item: Show FX chain for item take | Shift+E |  |  |  |
| 40640 | Item: Remove FX for item take |  |  |  |  |
| 40644 | Item: Implode items across tracks into items on one track |  |  |  |  |
| 40645 | Item: Auto-reposition items in free item positioning mode |  |  |  |  |
| 40692 | Item: Import item media cues as project markers |  |  |  |  |
| 40704 | Item: Set to custom color (wait for result)... |  |  |  |  |
| 40705 | Item: Set to random colors |  |  |  |  |
| 40706 | Item: Set to one random color |  |  |  |  |
| 40707 | Item: Set to default color |  |  |  |  |
| 40717 | Item: Select all items in current time selection |  |  |  |  |
| 40718 | Item: Select all items on selected tracks in current time selection |  |  |  |  |
| 40732 | Item: Split at media cues |  |  |  |  |
| 40733 | Item: Shrink to first media cue |  |  |  |  |
| 40734 | Item: Shrink to last media cue |  |  |  |  |
| 40735 | Item: Shrink to first and last media cues |  |  |  |  |
| 40746 | Item: Split item under mouse cursor (ignore grouping, no change selection) |  |  |  |  |
| 40748 | Item: Split item under mouse cursor (ignore grouping, select right) |  |  |  |  |
| 40757 | Item: Split items at edit cursor (no change selection) |  |  |  |  |
| 40759 | Item: Split items at edit cursor (select right) |  |  |  |  |
| 40773 | Item: Create chromatic MIDI from items |  |  |  |  |
| 40792 | Item: Split at previous zero crossing | Alt+Z |  |  |  |
| 40847 | Item: Open item inline editors | E |  |  |  |
| 40850 | Item: Show notes for items... |  |  |  |  |
| 40855 | Item: Mute active take of multitake item within time selection |  |  |  |  |
| 40856 | Item: Solo active take of multitake item within time selection |  |  |  |  |
| 40894 | Item: Explode multichannel audio or MIDI to new one-channel items |  |  |  |  |
| 40911 | Item: Set focus to item under mouse cursor |  |  |  |  |
| 40916 | Item: Crossfade items within time selection | X |  |  |  |
| 40918 | Item: Set item mix behavior to enclosed items replace enclosing items |  |  |  |  |
| 40919 | Item: Set item mix behavior to always mix |  |  |  |  |
| 40920 | Item: Explode MIDI note rows (pitch) to new items |  |  |  |  |
| 40921 | Item: Set item mix behavior to always replace |  |  |  |  |
| 40922 | Item: Set item mix behavior to project default |  |  |  |  |
| 40930 | Item: Remove content (trim) behind items | Shift+X |  |  |  |
| 40931 | Item: Split items at project markers |  |  |  |  |
| 40932 | Item: Split items at timeline grid |  |  |  |  |
| 41059 | Item: Crossfade any overlapping items |  |  |  |  |
| 41069 | Item: Move, stretch, and loop items to fit time selection |  |  |  |  |
| 41072 | Item: Paste items/tracks, creating pooled (ghost) MIDI items and automation items regardless of preferences/Media/MIDI and preferences/Media/Automation settings |  |  |  |  |
| 41115 | Item: Invert selection |  |  |  |  |
| 41127 | Item: Select next adjacent non-overlapping item |  |  |  |  |
| 41128 | Item: Select previous adjacent non-overlapping item |  |  |  |  |
| 41182 | Item: Snap items left |  |  |  |  |
| 41183 | Item: Snap items right |  |  |  |  |
| 41184 | Item: Snap items to nearest snap point |  |  |  |  |
| 41191 | Item: Remove fade in |  |  |  |  |
| 41192 | Item: Remove fade out |  |  |  |  |
| 41193 | Item: Remove fade in and fade out |  |  |  |  |
| 41194 | Item: Toggle default fade-in/fade-out when editing media items |  |  | on | **off** |
| 41195 | Item: Enable default fade-in/fade-out when editing media items |  |  |  |  |
| 41196 | Item: Disable default fade-in/fade-out when editing media items |  |  |  |  |
| 41206 | Item: Move and stretch items to fit time selection |  |  |  |  |
| 41221 | Item: Paste items/tracks at mouse position |  |  |  |  |
| 41295 | Item: Duplicate items | Ctrl+D |  |  |  |
| 41296 | Item: Duplicate selected area of items | Ctrl+Shift+D |  |  |  |
| 41319 | Item: Copy items to time selection, trim/loop to fit |  |  |  |  |
| 41320 | Item: Move items to time selection, trim/loop to fit |  |  |  |  |
| 41348 | Item: Remove all empty takes |  |  |  |  |
| 41349 | Item: Remove the empty take before the active take |  |  |  |  |
| 41350 | Item: Remove the empty take after the active take |  |  |  |  |
| 41351 | Item: Add an empty take before the active take |  |  |  |  |
| 41352 | Item: Add an empty take after the active take |  |  |  |  |
| 41353 | Item: Rotate takes forward |  |  |  |  |
| 41354 | Item: Rotate takes backward |  |  |  |  |
| 41380 | Item: Move active takes to top |  |  |  |  |
| 41381 | Item: Choose active take for item under mouse |  |  |  |  |
| 41385 | Item: Fit items to time selection, padding with silence if needed |  |  |  |  |
| 41386 | Item: Fit items to time selection, looping if needed |  |  |  |  |
| 41513 | Item: Explode REX item into beat slices |  |  |  |  |
| 41514 | Item: Set fade-in shape to linear |  |  |  |  |
| 41515 | Item: Set fade-in shape to slight convex |  |  |  |  |
| 41516 | Item: Set fade-in shape to slight concave |  |  |  |  |
| 41517 | Item: Set fade-in shape to sharp convex |  |  |  |  |
| 41518 | Item: Set fade-in shape to sharp concave |  |  |  |  |
| 41519 | Item: Set fade-in shape to slight S-curve |  |  |  |  |
| 41520 | Item: Cycle through fade-in shapes |  |  |  |  |
| 41521 | Item: Set fade-out shape to linear |  |  |  |  |
| 41522 | Item: Set fade-out shape to slight convex |  |  |  |  |
| 41523 | Item: Set fade-out shape to slight concave |  |  |  |  |
| 41524 | Item: Set fade-out shape to sharp convex |  |  |  |  |
| 41525 | Item: Set fade-out shape to sharp concave |  |  |  |  |
| 41526 | Item: Set fade-out shape to slight S-curve |  |  |  |  |
| 41527 | Item: Cycle through fade-out shapes |  |  |  |  |
| 41528 | Item: Set crossfade shape to linear, equal gain |  |  |  |  |
| 41529 | Item: Set crossfade shape to slight convex, equal power |  |  |  |  |
| 41530 | Item: Set crossfade shape to slight concave |  |  |  |  |
| 41531 | Item: Set crossfade shape to sharp convex |  |  |  |  |
| 41532 | Item: Set crossfade shape to sharp concave |  |  |  |  |
| 41533 | Item: Set crossfade shape to slight S-curve |  |  |  |  |
| 41534 | Item: Cycle through crossfade shapes |  |  |  |  |
| 41588 | Item: Glue items, expanding to time selection if any |  |  |  |  |
| 41611 | Item: Select all other media items that share pooled MIDI source data with selected items |  |  |  |  |
| 41613 | Item: Remove active take from MIDI source data pool (unpool) |  |  |  |  |
| 41638 | Item: Reorder adjacent items randomly |  |  |  |  |
| 41639 | Item: Set item ends to start of next item |  |  |  |  |
| 41747 | Item: Collapse empty take |  |  |  |  |
| 41748 | Item: Insert time on tracks and paste items | Shift+V |  |  |  |
| 41816 | Item: Open associated project in new tab |  |  |  |  |
| 41836 | Item: Set fade-in shape to sharp S-curve |  |  |  |  |
| 41837 | Item: Set fade-out shape to sharp S-curve |  |  |  |  |
| 41838 | Item: Set crossfade shape to sharp S-curve |  |  |  |  |
| 41839 | Item: Split items at end of fade-in (unless crossfaded) |  |  |  |  |
| 41840 | Item: Split items at start of fade-out (unless crossfaded) |  |  |  |  |
| 41842 | Item: Add stretch marker at cursor | Shift+W |  |  |  |
| 41843 | Item: Add stretch markers at time selection |  |  |  |  |
| 41844 | Item: Remove all stretch markers |  |  |  |  |
| 41845 | Item: Remove all stretch markers in time selection |  |  |  |  |
| 41846 | Item: Snap stretch markers to grid |  |  |  |  |
| 41847 | Item: Snap stretch markers in time selection to grid |  |  |  |  |
| 41848 | Item: Add stretch marker at mouse position |  |  |  |  |
| 41857 | Item: Force tonal-optimized mode for stretch markers |  |  |  |  |
| 41858 | Item: Set item name from active take filename |  |  |  |  |
| 41859 | Item: Remove stretch marker at current position |  |  |  |  |
| 41860 | Item: Go to next stretch marker |  |  |  |  |
| 41861 | Item: Go to previous stretch marker |  |  |  |  |
| 41862 | Item: Go to nearest stretch marker |  |  |  |  |
| 41887 | Item: Close item inline editors |  |  |  |  |
| 41923 | Item: Reset items volume to +0dB |  |  |  |  |
| 41924 | Item: Nudge items volume -1dB |  |  |  |  |
| 41925 | Item: Nudge items volume +1dB |  |  |  |  |
| 41977 | Item: Propagate to similarly-named items on track |  |  |  |  |
| 41979 | Item: Propagate to all similarly-named items |  |  |  |  |
| 41988 | Item: Edit stretch marker at cursor |  |  |  |  |
| 41989 | Item: Reset stretch marker at current position |  |  |  |  |
| 41993 | Item: Apply track/take FX to items (multichannel output) |  |  |  |  |
| 41996 | Item: Move items to subproject (non-destructive glue) |  |  |  |  |
| 41999 | Item: Render items to new take |  |  |  |  |
| 42008 | Item: Glue items, ignoring time selection (auto-increase channel count with take FX) |  |  |  |  |
| 42009 | Item: Glue items, expanding to time selection if any (auto-increase channel count with take FX) |  |  |  |  |
| 42228 | Item: Set item start/end to source media start/end |  |  |  |  |
| 42229 | Item: Set item start to source media start |  |  |  |  |
| 42337 | Item: Force transient-optimized mode for stretch markers |  |  |  |  |
| 42338 | Item: Force balanced mode for stretch markers |  |  |  |  |
| 42339 | Item: Force no pre-echo reduction mode for stretch markers |  |  |  |  |
| 42356 | Item: Toggle force media offline |  |  |  |  |
| 42357 | Item: Toggle force inactive take media offline |  |  |  |  |
| 42380 | Item: Convert embedded source transient information to transient guides |  |  |  |  |
| 42385 | Item: Add/edit take marker at play position or edit cursor |  |  |  |  |
| 42386 | Item: Delete take marker at cursor |  |  |  |  |
| 42387 | Item: Delete all take markers |  |  |  |  |
| 42388 | Item: Add/edit take marker at mouse position |  |  |  |  |
| 42389 | Item: Delete take marker at mouse position |  |  |  |  |
| 42390 | Item: Quick add take marker at play position or edit cursor |  |  |  |  |
| 42391 | Item: Quick add take marker at mouse position |  |  |  |  |
| 42393 | Item: Set cursor to previous take marker in selected items |  |  |  |  |
| 42394 | Item: Set cursor to next take marker in selected items |  |  |  |  |
| 42398 | Item: Paste items/tracks | Ctrl+V |  |  |  |
| 42432 | Item: Glue items within time selection | Ctrl+Shift+G |  |  |  |
| 42433 | Item: Glue items, including leading fade-in and trailing fade-out |  |  |  |  |
| 42434 | Item: Glue items (auto-increase channel count with take FX) |  |  |  |  |
| 42476 | Item: Set snap offset for item under mouse to mouse position |  |  |  |  |
| 42575 | Item: Split item under mouse cursor (no change selection) |  |  |  |  |
| 42577 | Item: Split item under mouse cursor (select right) |  |  |  |  |
| 42606 | Item: Remove active takes from ARA edit pool (unpool) |  |  |  |  |
| 42607 | Item: Select all other media items that share pooled ARA edits with selected items |  |  |  |  |
| 42608 | Item: Select all other media items that share the same source media as selected items |  |  |  |  |
| 42609 | Item: Return active takes to ARA edit pool (re-pool) |  |  |  |  |
| 42655 | Item: Maximize height of selected items in free item positioning mode |  |  |  |  |
| 42680 | Item: Up-rank active take or last recording pass |  |  |  |  |
| 42681 | Item: Down-rank active take or last recording pass |  |  |  |  |
| 42682 | Item: Delete takes that are down-ranked (no confirm) |  |  |  |  |
| 42685 | Item: Apply first track FX to items |  |  |  |  |
| 42686 | Item: Apply first take FX to items |  |  |  |  |
| 42687 | Item: Apply first track FX to items (mono output) |  |  |  |  |
| 42688 | Item: Apply first take FX to items (mono output) |  |  |  |  |
| 42693 | Item: Set all media item takes that share the same source media to the same random color |  |  |  |  |
| 43154 | Item: Import media cues as take markers |  |  |  |  |
| 43155 | Item: Up-rank take or comp area under mouse |  |  |  |  |
| 43156 | Item: Down-rank take or comp area under mouse |  |  |  |  |
| 43157 | Item: Up-rank take marker at play position or edit cursor |  |  |  |  |
| 43158 | Item: Down-rank take marker at play position or edit cursor |  |  |  |  |
| 43159 | Item: Up-rank take marker at mouse position |  |  |  |  |
| 43160 | Item: Down-rank take marker at mouse position |  |  |  |  |
| 43161 | Item: Clear up-rank/down-rank markers |  |  |  |  |
| 43162 | Item: Clear up-rank/down-rank markers for take under mouse |  |  |  |  |
| 43163 | Item: Delete takes for item under mouse that are down-ranked (no confirm) |  |  |  |  |
| 43164 | Item: Delete takes for item under mouse that are not up-ranked (no confirm) |  |  |  |  |
| 43168 | Item: Split at take markers (active take only) |  |  |  |  |
| 43169 | Item: Split at take markers for item under mouse (active take only) |  |  |  |  |
| 43170 | Item: Split at take markers for all items on track (active takes only) |  |  |  |  |
| 43171 | Item: Split at take markers (all takes) |  |  |  |  |
| 43172 | Item: Split at take markers for item under mouse (all takes) |  |  |  |  |
| 43173 | Item: Split at take markers for all items on track (all takes) |  |  |  |  |
| 43174 | Item: Up-rank take marker at 1 second before play position, or at edit cursor if not playing back |  |  |  |  |
| 43175 | Item: Down-rank take marker at 1 second before play position, or at edit cursor if not playing back |  |  |  |  |
| 43176 | Item: Up-rank take marker at 2 seconds before play position, or at edit cursor if not playing back |  |  |  |  |
| 43177 | Item: Down-rank take marker at 2 seconds before play position, or at edit cursor if not playing back |  |  |  |  |
| 43178 | Item: Split items at edit cursor (select left) |  |  |  |  |
| 43179 | Item: Split item under mouse cursor (select left) |  |  |  |  |
| 43180 | Item: Split item under mouse cursor (ignore grouping, select left) |  |  |  |  |
| 43181 | Item: Add/edit take marker at time selection |  |  |  |  |
| 43182 | Item: Delete take markers in time selection |  |  |  |  |
| 43183 | Item: Up-rank take marker at time selection |  |  |  |  |
| 43184 | Item: Down-rank take marker at time selection |  |  |  |  |
| 43197 | Item: Cycle through up-rank/down-rank levels for active take or last recording pass |  |  |  |  |
| 43198 | Item: Cycle through up-rank/down-rank levels for take or comp area under mouse |  |  |  |  |
| 43199 | Item: Cycle through up-rank/down-rank levels for take marker at play position or edit cursor |  |  |  |  |
| 43200 | Item: Cycle through up-rank/down-rank levels for take marker at mouse position |  |  |  |  |
| 43201 | Item: Cycle through up-rank/down-rank levels for take marker at time selection |  |  |  |  |
| 43202 | Item: Clear up-rank/down-rank markers within time selection |  |  |  |  |
| 43696 | Item: Lock all items on selected tracks |  |  |  |  |
| 43772 | Item: Set fade-in length to default |  |  |  |  |
| 43773 | Item: Set fade-out length to default |  |  |  |  |
| 43774 | Item: Set fade-in shape to default |  |  |  |  |
| 43775 | Item: Set fade-out shape to default |  |  |  |  |
| 43776 | Item: Set crossfade length to default |  |  |  |  |
| 43777 | Item: Set crossfade shape to default |  |  |  |  |
| 43780 | Item: Detect LTC (linear timecode) and move to detected position |  |  |  |  |
| 43818 | Item: Set to custom color... |  |  |  |  |
| 43821 | Item: Enable default fade-in/fade-out when importing media items |  |  |  |  |
| 43822 | Item: Disable default fade-in/fade-out when importing media items |  |  |  |  |
| 43823 | Item: Toggle default fade-in/fade-out when importing media items |  |  | off |  |
| 43824 | Item: Enable default fade-in/fade-out when recording media items |  |  |  |  |
| 43825 | Item: Disable default fade-in/fade-out when recording media items |  |  |  |  |
| 43826 | Item: Toggle default fade-in/fade-out when recording media items |  |  | on | **off** |

## Item edit

| ID | Action | Shortcut | Mine | State | My state |
|---|---|---|---|---|---|
| 40117 | Item edit: Move items/envelope points up one track/a bit | NumPad 8 |  |  |  |
| 40118 | Item edit: Move items/envelope points down one track/a bit | NumPad 2 |  |  |  |
| 40119 | Item edit: Move items/envelope points right | NumPad 6 |  |  |  |
| 40120 | Item edit: Move items/envelope points left | NumPad 4 |  |  |  |
| 40121 | Item edit: Move items left, preserving timing of contents | NumPad 7 |  |  |  |
| 40122 | Item edit: Move items right, preserving timing of contents | NumPad 9 |  |  |  |
| 40123 | Item edit: Move contents of items left | NumPad 1 |  |  |  |
| 40124 | Item edit: Move contents of items right | NumPad 3 |  |  |  |
| 40225 | Item edit: Grow left edge of items | Ctrl+NumPad 4 |  |  |  |
| 40226 | Item edit: Shrink left edge of items | Ctrl+NumPad 6 |  |  |  |
| 40227 | Item edit: Shrink right edge of items | Alt+NumPad 4 |  |  |  |
| 40228 | Item edit: Grow right edge of items | Alt+NumPad 6 |  |  |  |
| 40793 | Item edit: Move items/envelope points left by grid size |  |  |  |  |
| 40794 | Item edit: Move items/envelope points right by grid size |  |  |  |  |
| 41052 | Item edit: Enable relative grid snap |  |  |  |  |
| 41053 | Item edit: Disable relative grid snap |  |  |  |  |
| 41054 | Item edit: Toggle relative grid snap |  |  | off |  |
| 41205 | Item edit: Move position of item to edit cursor |  |  |  |  |
| 41226 | Item edit: Nudge/Set... |  |  |  |  |
| 41227 | Item edit: Close nudge/Set dialog |  |  |  |  |
| 41228 | Item edit: Toggle nudge/Set dialog | N |  | off |  |
| 41249 | Item edit: Nudge right by last nudge dialog settings |  |  |  |  |
| 41250 | Item edit: Nudge left by last nudge dialog settings |  |  |  |  |
| 41271 | Item edit: Save nudge dialog settings 1 |  |  |  |  |
| 41272 | Item edit: Save nudge dialog settings 2 |  |  |  |  |
| 41273 | Item edit: Save nudge dialog settings 3 |  |  |  |  |
| 41274 | Item edit: Save nudge dialog settings 4 |  |  |  |  |
| 41275 | Item edit: Nudge right by saved nudge dialog settings 1 |  |  |  |  |
| 41276 | Item edit: Nudge right by saved nudge dialog settings 2 |  |  |  |  |
| 41277 | Item edit: Nudge right by saved nudge dialog settings 3 |  |  |  |  |
| 41278 | Item edit: Nudge right by saved nudge dialog settings 4 |  |  |  |  |
| 41279 | Item edit: Nudge left by saved nudge dialog settings 1 |  |  |  |  |
| 41280 | Item edit: Nudge left by saved nudge dialog settings 2 |  |  |  |  |
| 41281 | Item edit: Nudge left by saved nudge dialog settings 3 |  |  |  |  |
| 41282 | Item edit: Nudge left by saved nudge dialog settings 4 |  |  |  |  |
| 41283 | Item edit: Save nudge dialog settings 5 |  |  |  |  |
| 41284 | Item edit: Save nudge dialog settings 6 |  |  |  |  |
| 41285 | Item edit: Save nudge dialog settings 7 |  |  |  |  |
| 41286 | Item edit: Save nudge dialog settings 8 |  |  |  |  |
| 41287 | Item edit: Nudge right by saved nudge dialog settings 5 |  |  |  |  |
| 41288 | Item edit: Nudge right by saved nudge dialog settings 6 |  |  |  |  |
| 41289 | Item edit: Nudge right by saved nudge dialog settings 7 |  |  |  |  |
| 41290 | Item edit: Nudge right by saved nudge dialog settings 8 |  |  |  |  |
| 41291 | Item edit: Nudge left by saved nudge dialog settings 5 |  |  |  |  |
| 41292 | Item edit: Nudge left by saved nudge dialog settings 6 |  |  |  |  |
| 41293 | Item edit: Nudge left by saved nudge dialog settings 7 |  |  |  |  |
| 41294 | Item edit: Nudge left by saved nudge dialog settings 8 |  |  |  |  |
| 41299 | Item edit: Move position of item under mouse to edit cursor |  |  |  |  |
| 41300 | Item edit: Trim left edge of item under mouse to edit cursor |  |  |  |  |
| 41301 | Item edit: Move left edge of item under mouse to edit cursor (preserving item right edge) |  |  |  |  |
| 41302 | Item edit: Move right edge of item under mouse to edit cursor (preserving item length) |  |  |  |  |
| 41303 | Item edit: Move contents of item under mouse to edit cursor |  |  |  |  |
| 41304 | Item edit: Move duplicate of item under mouse to edit cursor |  |  |  |  |
| 41305 | Item edit: Trim left edge of item to edit cursor |  |  |  |  |
| 41306 | Item edit: Move left edge of item to edit cursor (preserving item right edge) |  |  |  |  |
| 41307 | Item edit: Move right edge of item to edit cursor (preserving item length) |  |  |  |  |
| 41308 | Item edit: Move contents of item to edit cursor |  |  |  |  |
| 41309 | Item edit: Move duplicate of item to edit cursor |  |  |  |  |
| 41310 | Item edit: Trim right edge of item under mouse to edit cursor |  |  |  |  |
| 41311 | Item edit: Trim right edge of item to edit cursor |  |  |  |  |
| 43466 | Item edit: Phase alignment... |  |  | off |  |
| 43735 | Item edit: Move items/envelope points left to grid |  |  |  |  |
| 43736 | Item edit: Move items/envelope points right to grid |  |  |  |  |

## Item grouping

| ID | Action | Shortcut | Mine | State | My state |
|---|---|---|---|---|---|
| 40032 | Item grouping: Group items | G |  |  |  |
| 40033 | Item grouping: Remove items from group | U |  |  |  |
| 40034 | Item grouping: Select all items in groups | Ctrl+G |  |  |  |

## Item navigation

| ID | Action | Shortcut | Mine | State | My state |
|---|---|---|---|---|---|
| 40318 | Item navigation: Move cursor left to edge of item | Ctrl+[ |  |  |  |
| 40319 | Item navigation: Move cursor right to edge of item | Ctrl+] |  |  |  |
| 40375 | Item navigation: Move cursor to next transient in items | Tab |  |  |  |
| 40376 | Item navigation: Move cursor to previous transient in items | Shift+Tab |  |  |  |
| 40416 | Item navigation: Select and move to previous item |  |  |  |  |
| 40417 | Item navigation: Select and move to next item |  |  |  |  |
| 40418 | Item navigation: Select and move to item in previous track |  |  |  |  |
| 40419 | Item navigation: Select and move to item in next track |  |  |  |  |
| 40836 | Item navigation: Move cursor to nearest transient in items | Ctrl+Tab |  |  |  |
| 41139 | Item navigation: Select and move to item in previous track without changing track selection |  |  |  |  |
| 41140 | Item navigation: Select and move to item in next track without changing track selection |  |  |  |  |
| 41167 | Item navigation: Move cursor left to nearest item edge |  |  |  |  |
| 41168 | Item navigation: Move cursor right to nearest item edge |  |  |  |  |
| 41173 | Item navigation: Move cursor to start of items |  |  |  |  |
| 41174 | Item navigation: Move cursor to end of items |  |  |  |  |

## Item properties

| ID | Action | Shortcut | Mine | State | My state |
|---|---|---|---|---|---|
| 40009 | Item properties: Show media item/take properties |  |  |  |  |
| 40011 | Item properties: Show media item source properties | Ctrl+F2 |  |  |  |
| 40108 | Item properties: Normalize items (each item separately) to +0dB peak | Ctrl+Shift+N |  |  |  |
| 40175 | Item properties: Toggle mute |  |  |  |  |
| 40176 | Item properties: Set take channel mode to normal |  |  |  |  |
| 40177 | Item properties: Set take channel mode to reverse stereo |  |  |  |  |
| 40178 | Item properties: Set take channel mode to mono (downmix) |  |  |  |  |
| 40179 | Item properties: Set take channel mode to mono (left) |  |  |  |  |
| 40180 | Item properties: Set take channel mode to mono (right) |  |  |  |  |
| 40181 | Item properties: Toggle polarity/phase for active take |  |  |  |  |
| 40183 | Item properties: Toggle items/tracks mute (depending on focus) | Alt+M |  |  |  |
| 40204 | Item properties: Pitch item up one semitone | Shift+0 |  |  |  |
| 40205 | Item properties: Pitch item down one semitone | Shift+9 |  |  |  |
| 40206 | Item properties: Pitch item up one cent | Shift+8 |  |  |  |
| 40207 | Item properties: Pitch item down one cent | Shift+7 |  |  |  |
| 40254 | Item properties: Normalize items (to loudest item) to +0dB peak | Shift+N |  |  |  |
| 40380 | Item properties: Set item timebase to project/track default |  |  |  |  |
| 40433 | Item properties: Set item timebase to time |  |  |  |  |
| 40437 | Item properties: Toggle item play all takes |  |  |  |  |
| 40484 | Item properties: Set item timebase to beats (position, length, rate) |  |  |  |  |
| 40485 | Item properties: Set item timebase to beats (position only) |  |  |  |  |
| 40515 | Item properties: Pitch item up one octave |  |  |  |  |
| 40516 | Item properties: Pitch item down one octave |  |  |  |  |
| 40517 | Item properties: Increase item rate by ~6% (one semitone) |  |  |  |  |
| 40518 | Item properties: Decrease item rate by ~6% (one semitone) |  |  |  |  |
| 40519 | Item properties: Increase item rate by ~0.6% (10 cents) |  |  |  |  |
| 40520 | Item properties: Decrease item rate by ~0.6% (10 cents) |  |  |  |  |
| 40547 | Item properties: Loop section of audio item source |  |  |  |  |
| 40566 | Item properties: Toggle take preserve pitch |  |  |  |  |
| 40636 | Item properties: Loop item source |  | **L** |  |  |
| 40652 | Item properties: Set item rate to 1.0 |  |  |  |  |
| 40653 | Item properties: Reset item pitch |  |  |  |  |
| 40687 | Item properties: Toggle lock |  |  |  |  |
| 40688 | Item properties: Lock |  |  |  |  |
| 40689 | Item properties: Unlock |  |  |  |  |
| 40719 | Item properties: Mute |  |  |  |  |
| 40720 | Item properties: Unmute |  |  |  |  |
| 40795 | Item properties: Set take preserve pitch |  |  |  |  |
| 40796 | Item properties: Clear take preserve pitch |  |  |  |  |
| 40797 | Item properties: Increase item rate by ~6% (one semitone), clear 'preserve pitch' | Shift+6 |  |  |  |
| 40798 | Item properties: Decrease item rate by ~6% (one semitone), clear 'preserve pitch' | Shift+5 |  |  |  |
| 40799 | Item properties: Increase item rate by ~0.6% (10 cents), clear 'preserve pitch' | Shift+4 |  |  |  |
| 40800 | Item properties: Decrease item rate by ~0.6% (10 cents), clear 'preserve pitch' | Shift+3 |  |  |  |
| 40870 | Item properties: Unmute all items |  |  |  |  |
| 40936 | Item properties: Normalize items to +0dB peak (reset to unity if already normalized) |  |  |  |  |
| 40937 | Item properties: Normalize items (to loudest item) to +0dB peak (reset to unity if already normalized) |  |  |  |  |
| 40938 | Item properties: Reset item take gain to +0dB (un-normalize) |  |  |  |  |
| 41051 | Item properties: Toggle take reverse |  |  |  |  |
| 41185 | Item properties: Unsolo all |  |  |  |  |
| 41339 | Item properties: Toggle lock to active take (toggle mouse click changes active take) |  |  |  |  |
| 41340 | Item properties: Lock to active take (mouse click will not change active take) |  |  |  |  |
| 41341 | Item properties: Unlock takes (mouse click will change active take) |  |  |  |  |
| 41388 | Item properties: Set take channel mode to mono channel 03 |  |  |  |  |
| 41389 | Item properties: Set take channel mode to mono channel 04 |  |  |  |  |
| 41390 | Item properties: Set take channel mode to mono channel 05 |  |  |  |  |
| 41391 | Item properties: Set take channel mode to mono channel 06 |  |  |  |  |
| 41392 | Item properties: Set take channel mode to mono channel 07 |  |  |  |  |
| 41393 | Item properties: Set take channel mode to mono channel 08 |  |  |  |  |
| 41394 | Item properties: Set take channel mode to mono channel 09 |  |  |  |  |
| 41395 | Item properties: Set take channel mode to mono channel 10 |  |  |  |  |
| 41396 | Item properties: Set take channel mode to mono channel 11 |  |  |  |  |
| 41397 | Item properties: Set take channel mode to mono channel 12 |  |  |  |  |
| 41398 | Item properties: Set take channel mode to mono channel 13 |  |  |  |  |
| 41399 | Item properties: Set take channel mode to mono channel 14 |  |  |  |  |
| 41400 | Item properties: Set take channel mode to mono channel 15 |  |  |  |  |
| 41401 | Item properties: Set take channel mode to mono channel 16 |  |  |  |  |
| 41402 | Item properties: Set take channel mode to mono channel 17 |  |  |  |  |
| 41403 | Item properties: Set take channel mode to mono channel 18 |  |  |  |  |
| 41404 | Item properties: Set take channel mode to mono channel 19 |  |  |  |  |
| 41405 | Item properties: Set take channel mode to mono channel 20 |  |  |  |  |
| 41406 | Item properties: Set take channel mode to mono channel 21 |  |  |  |  |
| 41407 | Item properties: Set take channel mode to mono channel 22 |  |  |  |  |
| 41408 | Item properties: Set take channel mode to mono channel 23 |  |  |  |  |
| 41409 | Item properties: Set take channel mode to mono channel 24 |  |  |  |  |
| 41410 | Item properties: Set take channel mode to mono channel 25 |  |  |  |  |
| 41411 | Item properties: Set take channel mode to mono channel 26 |  |  |  |  |
| 41412 | Item properties: Set take channel mode to mono channel 27 |  |  |  |  |
| 41413 | Item properties: Set take channel mode to mono channel 28 |  |  |  |  |
| 41414 | Item properties: Set take channel mode to mono channel 29 |  |  |  |  |
| 41415 | Item properties: Set take channel mode to mono channel 30 |  |  |  |  |
| 41416 | Item properties: Set take channel mode to mono channel 31 |  |  |  |  |
| 41417 | Item properties: Set take channel mode to mono channel 32 |  |  |  |  |
| 41418 | Item properties: Set take channel mode to mono channel 33 |  |  |  |  |
| 41419 | Item properties: Set take channel mode to mono channel 34 |  |  |  |  |
| 41420 | Item properties: Set take channel mode to mono channel 35 |  |  |  |  |
| 41421 | Item properties: Set take channel mode to mono channel 36 |  |  |  |  |
| 41422 | Item properties: Set take channel mode to mono channel 37 |  |  |  |  |
| 41423 | Item properties: Set take channel mode to mono channel 38 |  |  |  |  |
| 41424 | Item properties: Set take channel mode to mono channel 39 |  |  |  |  |
| 41425 | Item properties: Set take channel mode to mono channel 40 |  |  |  |  |
| 41426 | Item properties: Set take channel mode to mono channel 41 |  |  |  |  |
| 41427 | Item properties: Set take channel mode to mono channel 42 |  |  |  |  |
| 41428 | Item properties: Set take channel mode to mono channel 43 |  |  |  |  |
| 41429 | Item properties: Set take channel mode to mono channel 44 |  |  |  |  |
| 41430 | Item properties: Set take channel mode to mono channel 45 |  |  |  |  |
| 41431 | Item properties: Set take channel mode to mono channel 46 |  |  |  |  |
| 41432 | Item properties: Set take channel mode to mono channel 47 |  |  |  |  |
| 41433 | Item properties: Set take channel mode to mono channel 48 |  |  |  |  |
| 41434 | Item properties: Set take channel mode to mono channel 49 |  |  |  |  |
| 41435 | Item properties: Set take channel mode to mono channel 50 |  |  |  |  |
| 41436 | Item properties: Set take channel mode to mono channel 51 |  |  |  |  |
| 41437 | Item properties: Set take channel mode to mono channel 52 |  |  |  |  |
| 41438 | Item properties: Set take channel mode to mono channel 53 |  |  |  |  |
| 41439 | Item properties: Set take channel mode to mono channel 54 |  |  |  |  |
| 41440 | Item properties: Set take channel mode to mono channel 55 |  |  |  |  |
| 41441 | Item properties: Set take channel mode to mono channel 56 |  |  |  |  |
| 41442 | Item properties: Set take channel mode to mono channel 57 |  |  |  |  |
| 41443 | Item properties: Set take channel mode to mono channel 58 |  |  |  |  |
| 41444 | Item properties: Set take channel mode to mono channel 59 |  |  |  |  |
| 41445 | Item properties: Set take channel mode to mono channel 60 |  |  |  |  |
| 41446 | Item properties: Set take channel mode to mono channel 61 |  |  |  |  |
| 41447 | Item properties: Set take channel mode to mono channel 62 |  |  |  |  |
| 41448 | Item properties: Set take channel mode to mono channel 63 |  |  |  |  |
| 41449 | Item properties: Set take channel mode to mono channel 64 |  |  |  |  |
| 41450 | Item properties: Set take channel mode to stereo channels 01/02 |  |  |  |  |
| 41451 | Item properties: Set take channel mode to stereo channels 02/03 |  |  |  |  |
| 41452 | Item properties: Set take channel mode to stereo channels 03/04 |  |  |  |  |
| 41453 | Item properties: Set take channel mode to stereo channels 04/05 |  |  |  |  |
| 41454 | Item properties: Set take channel mode to stereo channels 05/06 |  |  |  |  |
| 41455 | Item properties: Set take channel mode to stereo channels 06/07 |  |  |  |  |
| 41456 | Item properties: Set take channel mode to stereo channels 07/08 |  |  |  |  |
| 41457 | Item properties: Set take channel mode to stereo channels 08/09 |  |  |  |  |
| 41458 | Item properties: Set take channel mode to stereo channels 09/10 |  |  |  |  |
| 41459 | Item properties: Set take channel mode to stereo channels 10/11 |  |  |  |  |
| 41460 | Item properties: Set take channel mode to stereo channels 11/12 |  |  |  |  |
| 41461 | Item properties: Set take channel mode to stereo channels 12/13 |  |  |  |  |
| 41462 | Item properties: Set take channel mode to stereo channels 13/14 |  |  |  |  |
| 41463 | Item properties: Set take channel mode to stereo channels 14/15 |  |  |  |  |
| 41464 | Item properties: Set take channel mode to stereo channels 15/16 |  |  |  |  |
| 41465 | Item properties: Set take channel mode to stereo channels 16/17 |  |  |  |  |
| 41466 | Item properties: Set take channel mode to stereo channels 17/18 |  |  |  |  |
| 41467 | Item properties: Set take channel mode to stereo channels 18/19 |  |  |  |  |
| 41468 | Item properties: Set take channel mode to stereo channels 19/20 |  |  |  |  |
| 41469 | Item properties: Set take channel mode to stereo channels 20/21 |  |  |  |  |
| 41470 | Item properties: Set take channel mode to stereo channels 21/22 |  |  |  |  |
| 41471 | Item properties: Set take channel mode to stereo channels 22/23 |  |  |  |  |
| 41472 | Item properties: Set take channel mode to stereo channels 23/24 |  |  |  |  |
| 41473 | Item properties: Set take channel mode to stereo channels 24/25 |  |  |  |  |
| 41474 | Item properties: Set take channel mode to stereo channels 25/26 |  |  |  |  |
| 41475 | Item properties: Set take channel mode to stereo channels 26/27 |  |  |  |  |
| 41476 | Item properties: Set take channel mode to stereo channels 27/28 |  |  |  |  |
| 41477 | Item properties: Set take channel mode to stereo channels 28/29 |  |  |  |  |
| 41478 | Item properties: Set take channel mode to stereo channels 29/30 |  |  |  |  |
| 41479 | Item properties: Set take channel mode to stereo channels 30/31 |  |  |  |  |
| 41480 | Item properties: Set take channel mode to stereo channels 31/32 |  |  |  |  |
| 41481 | Item properties: Set take channel mode to stereo channels 32/33 |  |  |  |  |
| 41482 | Item properties: Set take channel mode to stereo channels 33/34 |  |  |  |  |
| 41483 | Item properties: Set take channel mode to stereo channels 34/35 |  |  |  |  |
| 41484 | Item properties: Set take channel mode to stereo channels 35/36 |  |  |  |  |
| 41485 | Item properties: Set take channel mode to stereo channels 36/37 |  |  |  |  |
| 41486 | Item properties: Set take channel mode to stereo channels 37/38 |  |  |  |  |
| 41487 | Item properties: Set take channel mode to stereo channels 38/39 |  |  |  |  |
| 41488 | Item properties: Set take channel mode to stereo channels 39/40 |  |  |  |  |
| 41489 | Item properties: Set take channel mode to stereo channels 40/41 |  |  |  |  |
| 41490 | Item properties: Set take channel mode to stereo channels 41/42 |  |  |  |  |
| 41491 | Item properties: Set take channel mode to stereo channels 42/43 |  |  |  |  |
| 41492 | Item properties: Set take channel mode to stereo channels 43/44 |  |  |  |  |
| 41493 | Item properties: Set take channel mode to stereo channels 44/45 |  |  |  |  |
| 41494 | Item properties: Set take channel mode to stereo channels 45/46 |  |  |  |  |
| 41495 | Item properties: Set take channel mode to stereo channels 46/47 |  |  |  |  |
| 41496 | Item properties: Set take channel mode to stereo channels 47/48 |  |  |  |  |
| 41497 | Item properties: Set take channel mode to stereo channels 48/49 |  |  |  |  |
| 41498 | Item properties: Set take channel mode to stereo channels 49/50 |  |  |  |  |
| 41499 | Item properties: Set take channel mode to stereo channels 50/51 |  |  |  |  |
| 41500 | Item properties: Set take channel mode to stereo channels 51/52 |  |  |  |  |
| 41501 | Item properties: Set take channel mode to stereo channels 52/53 |  |  |  |  |
| 41502 | Item properties: Set take channel mode to stereo channels 53/54 |  |  |  |  |
| 41503 | Item properties: Set take channel mode to stereo channels 54/55 |  |  |  |  |
| 41504 | Item properties: Set take channel mode to stereo channels 55/56 |  |  |  |  |
| 41505 | Item properties: Set take channel mode to stereo channels 56/57 |  |  |  |  |
| 41506 | Item properties: Set take channel mode to stereo channels 57/58 |  |  |  |  |
| 41507 | Item properties: Set take channel mode to stereo channels 58/59 |  |  |  |  |
| 41508 | Item properties: Set take channel mode to stereo channels 59/60 |  |  |  |  |
| 41509 | Item properties: Set take channel mode to stereo channels 60/61 |  |  |  |  |
| 41510 | Item properties: Set take channel mode to stereo channels 61/62 |  |  |  |  |
| 41511 | Item properties: Set take channel mode to stereo channels 62/63 |  |  |  |  |
| 41512 | Item properties: Set take channel mode to stereo channels 63/64 |  |  |  |  |
| 41557 | Item properties: Toggle solo |  |  |  |  |
| 41558 | Item properties: Solo exclusive |  |  |  |  |
| 41559 | Item properties: Solo |  |  |  |  |
| 41560 | Item properties: Unsolo |  |  |  |  |
| 41561 | Item properties: Toggle solo exclusive |  |  |  |  |
| 41589 | Item properties: Toggle show media item/take properties | F2 |  | off |  |
| 42312 | Item properties: Display item time ruler |  |  |  |  |
| 42313 | Item properties: Display item source time ruler |  |  |  |  |
| 42314 | Item properties: Display item time ruler in H:M:S:F format |  |  |  |  |
| 42315 | Item properties: Display item beats ruler (constant time signature) |  |  |  |  |
| 42355 | Item properties: Item ruler settings... |  |  |  |  |
| 42358 | Item properties: Display item source time ruler in H:M:S:F format |  |  |  |  |
| 42359 | Item properties: Display item beats ruler (minimal, constant time signature) |  |  |  |  |
| 42374 | Item properties: Set item rate from user-supplied source media tempo/bpm... |  |  |  |  |
| 42375 | Item properties: Set item timebase to beats (auto-stretch at tempo changes) |  |  |  |  |
| 42419 | Item properties: Display item source time ruler, apply media source BWF timecode start offset |  |  |  |  |
| 42420 | Item properties: Display item source time ruler in H:M:S:F format, apply media source BWF timecode start offset |  |  |  |  |
| 42429 | Item properties: Open media item take channel mapper for selected items |  |  |  |  |
| 42460 | Item properties: Normalize items (peak/RMS/LUFS)... |  |  |  |  |
| 42461 | Item properties: Normalize items using most recent settings |  |  |  |  |
| 42462 | Item properties: Normalize items using most recent settings (reset to unity if already normalized) |  |  |  |  |
| 42463 | Item properties: Normalize items using most recent settings (force normalize as if one long item) |  |  |  |  |
| 42464 | Item properties: Normalize items using most recent settings (force normalize each item separately) |  |  |  |  |
| 43094 | Item properties: Set MIDI items to use current tempo and ignore project tempo changes, set item timebase to time |  |  |  |  |
| 43095 | Item properties: Set MIDI items to follow project tempo changes, set item timebase to beats (position, length, rate) |  |  |  |  |
| 43096 | Item properties: Set MIDI items to use current tempo and ignore project tempo changes, set item timebase to beats (position only) |  |  |  |  |
| 43344 | Item properties: Normalize items using most recent settings (force normalize to loudest item) |  |  |  |  |

## Items

| ID | Action | Shortcut | Mine | State | My state |
|---|---|---|---|---|---|
| 42353 | Items: Set all take FX offline for selected media items |  |  |  |  |
| 42354 | Items: Set all take FX online for selected media items |  |  |  |  |
| 43654 | Items: Set group color for selected items... |  |  |  |  |
| 43655 | Items: Set group to random color for selected items |  |  |  |  |
| 43656 | Items: Set group name for selected items... |  |  |  |  |
| 43691 | Items: Set take FX offline for all inactive takes in the project |  |  |  |  |
| 43692 | Items: Set take FX online for all active takes in the project |  |  |  |  |
| 43693 | Items: Set take FX online if active, offline if inactive for all takes in the project |  |  |  |  |

## Media item

| ID | Action | Shortcut | Mine | State | My state |
|---|---|---|---|---|---|
| 42376 | Media item: Clear and recalculate auto-stretch at project tempo changes |  |  |  |  |
| 42377 | Media item: Add stretch markers at project tempo changes |  |  |  |  |

## Peaks

| ID | Action | Shortcut | Mine | State | My state |
|---|---|---|---|---|---|
| 40047 | Peaks: Build any missing peaks |  |  |  |  |
| 40048 | Peaks: Rebuild all peaks |  |  |  |  |
| 40097 | Peaks: Remove all peak cache files |  |  |  |  |
| 40155 | Peaks: Increase peaks display zoom for project | Shift+Up |  |  |  |
| 40156 | Peaks: Decrease peaks display zoom for project | Shift+Down |  |  |  |
| 40245 | Peaks: Build any missing peaks for selected items |  |  |  |  |
| 40441 | Peaks: Rebuild peaks for selected items |  |  |  |  |
| 42073 | Peaks: Toggle spectral peaks |  |  | off |  |
| 42077 | Peaks: Load spectral peaks preset 1 |  |  |  |  |
| 42078 | Peaks: Load spectral peaks preset 2 |  |  |  |  |
| 42079 | Peaks: Load spectral peaks preset 3 |  |  |  |  |
| 42080 | Peaks: Load spectral peaks preset 4 |  |  |  |  |
| 42081 | Peaks: Load spectral peaks preset 5 |  |  |  |  |
| 42294 | Peaks: Toggle spectrogram |  |  | off |  |
| 42295 | Peaks: Toggle normal peaks + spectrogram |  |  | off |  |
| 42296 | Peaks: Load spectrogram preset 1 |  |  |  |  |
| 42297 | Peaks: Load spectrogram preset 2 |  |  |  |  |
| 42298 | Peaks: Load spectrogram preset 3 |  |  |  |  |
| 42299 | Peaks: Load spectrogram preset 4 |  |  |  |  |
| 42300 | Peaks: Load spectrogram preset 5 |  |  |  |  |
| 42301 | Peaks: Show normal peaks |  |  | on |  |
| 42306 | Peaks: Scale peaks by square root (half of range is 12dB rather than 6dB) |  |  | off |  |
| 42307 | Peaks: Rectify peaks |  |  | off |  |
| 42449 | Peaks: Reset peaks display zoom for project |  |  |  |  |
| 42626 | Peaks: Force mono peaks |  |  | off |  |
| 43145 | Peaks: Toggle color peaks by momentary loudness (LUFS-M) |  |  | off |  |
| 43146 | Peaks: Toggle show graph of momentary loudness (LUFS-M) |  |  | off |  |
| 43147 | Peaks: Toggle color peaks by short-term loudness (LUFS-S) |  |  | off |  |
| 43148 | Peaks: Toggle show graph of short-term loudness (LUFS-S) |  |  | off |  |
| 43207 | Peaks: Toggle show spectral peaks and graph of momentary loudness (LUFS-M) |  |  | off |  |
| 43208 | Peaks: Toggle show spectral peaks and graph of short-term loudness (LUFS-S) |  |  | off |  |
| 43209 | Peaks: Toggle spectral peaks + spectrogram |  |  | off |  |
| 43674 | Peaks: Increase peaks display zoom 2x for project |  |  |  |  |
| 43675 | Peaks: Decrease peaks display zoom 0.5x for project |  |  |  |  |

## Razor edit

| ID | Action | Shortcut | Mine | State | My state |
|---|---|---|---|---|---|
| 42399 | Razor edit: Move areas forwards without contents |  |  |  |  |
| 42400 | Razor edit: Move areas backwards without contents |  |  |  |  |
| 42402 | Razor edit: Move areas up without contents |  |  |  |  |
| 42403 | Razor edit: Move areas down without contents |  |  |  |  |
| 42406 | Razor edit: Clear all areas |  |  |  |  |
| 42409 | Razor edit: Enclose media items, including space between items |  |  |  |  |
| 42412 | Razor edit: Create area from cursor to mouse |  |  |  |  |
| 42474 | Razor edit: Set loop points to razor edit area |  |  |  |  |
| 42475 | Razor edit: Create fixed lane comp area |  |  |  |  |
| 42498 | Razor edit: Move nearest area edge to edit cursor |  |  |  |  |
| 42630 | Razor edit: Enclose media items |  |  |  |  |
| 42957 | Razor edit: Select media items within razor edit area |  |  |  |  |

## Sample edits

| ID | Action | Shortcut | Mine | State | My state |
|---|---|---|---|---|---|
| 43730 | Sample edits: Delete sample edits in time selection for channel at mouse |  |  |  |  |
| 43731 | Sample edits: Set sample values to zero in time selection for channel at mouse |  |  |  |  |
| 43732 | Sample edits: Set sample values to a straight line in time selection for channel at mouse |  |  |  |  |
| 43733 | Sample edits: Scale sample values in time selection for channel at mouse... |  |  |  |  |
| 43739 | Sample edits: Set sample values to an interpolated curve in time selection for channel at mouse |  |  |  |  |
| 43740 | Sample edits: Delete sample edits in time selection for all channels at mouse |  |  |  |  |
| 43741 | Sample edits: Set sample values to zero in time selection for all channels at mouse |  |  |  |  |
| 43742 | Sample edits: Set sample values to a straight line in time selection for all channels at mouse |  |  |  |  |
| 43743 | Sample edits: Scale sample values in time selection for all channels at mouse... |  |  |  |  |
| 43744 | Sample edits: Set sample values to an interpolated curve in time selection for all channels at mouse |  |  |  |  |
| 43778 | Sample edits: Spectral repair sample values in time selection for channel at mouse... |  |  |  |  |
| 43779 | Sample edits: Spectral repair sample values in time selection for all channels at mouse... |  |  |  |  |
| 43789 | Sample edits: Apply 1 ms spectral repair to sample values for channel at mouse... |  |  |  |  |
| 43790 | Sample edits: Apply 1 ms spectral repair to sample values for all channels at mouse... |  |  |  |  |
| 43791 | Sample edits: Apply 1 ms spectral repair to sample values for first selected item at edit cursor... |  |  |  |  |
| 43792 | Sample edits: Apply 10 ms spectral repair to sample values for channel at mouse... |  |  |  |  |
| 43793 | Sample edits: Apply 10 ms spectral repair to sample values for all channels at mouse... |  |  |  |  |
| 43794 | Sample edits: Apply 10 ms spectral repair to sample values for first selected item at edit cursor... |  |  |  |  |
| 43796 | Sample edits: Delete sample edits in time selection for first selected item |  |  |  |  |
| 43797 | Sample edits: Set sample values to zero in time selection for first selected item |  |  |  |  |
| 43798 | Sample edits: Set sample values to a straight line in time selection for first selected item |  |  |  |  |
| 43799 | Sample edits: Scale sample values in time selection for first selected item... |  |  |  |  |
| 43800 | Sample edits: Set sample values to an interpolated curve in time selection for first selected item |  |  |  |  |
| 43801 | Sample edits: Spectral repair sample values in time selection for first selected item... |  |  |  |  |
| 43802 | Sample edits: Delete all sample edits for channel at mouse |  |  |  |  |
| 43803 | Sample edits: Delete all sample edits for all channels of selected item at mouse |  |  |  |  |
| 43804 | Sample edits: Delete all sample edits for first selected item |  |  |  |  |

## Spectrogram

| ID | Action | Shortcut | Mine | State | My state |
|---|---|---|---|---|---|
| 24000 | Spectrogram: Adjust brightness (MIDI CC/mousewheel/OSC only) |  |  |  |  |
| 24001 | Spectrogram: Adjust contrast (MIDI CC/mousewheel/OSC only) |  |  |  |  |
| 24002 | Spectrogram: Adjust color curve (MIDI CC/mousewheel/OSC only) |  |  |  |  |
| 24003 | Spectrogram: Adjust frequency log-scaling (MIDI CC/mousewheel/OSC only) |  |  |  |  |
| 42302 | Spectrogram: Add spectral edit to item |  |  |  |  |
| 42303 | Spectrogram: Toggle always show spectrogram for selected items |  |  |  |  |
| 43679 | Spectrogram: Show high resolution spectrogram when zoomed-in |  |  | off |  |
| 43680 | Spectrogram: Bypass selected spectral edits |  |  |  |  |
| 43681 | Spectrogram: Solo selected spectral edits |  |  |  |  |
| 43682 | Spectrogram: Adjust gain of selected spectral edits by +0.5 dB |  |  |  |  |
| 43683 | Spectrogram: Adjust gain of selected spectral edits by -0.5 dB |  |  |  |  |
| 43684 | Spectrogram: Adjust gain of selected spectral edits by +3 dB |  |  |  |  |
| 43685 | Spectrogram: Adjust gain of selected spectral edits by -3 dB |  |  |  |  |
| 43686 | Spectrogram: Reset gain of selected spectral edits to +0 dB |  |  |  |  |
| 43687 | Spectrogram: Delete selected spectral edits |  |  |  |  |
| 43688 | Spectrogram: Show selected spectral edit configuration menu |  |  |  |  |
| 43805 | Spectrogram: Overlap peaks and spectrogram when in peaks+spectrogram mode |  |  | off |  |

## Take

| ID | Action | Shortcut | Mine | State | My state |
|---|---|---|---|---|---|
| 40125 | Take: Switch items to next take |  |  |  |  |
| 40126 | Take: Switch items to previous take |  |  |  |  |
| 40129 | Take: Delete active take from items |  |  |  |  |
| 40130 | Take: Delete active take from items (prompt to confirm) | Ctrl+Shift+T |  |  |  |
| 40131 | Take: Crop to active take in items | Alt+Shift+T |  |  |  |
| 40224 | Take: Explode takes of items across tracks |  |  |  |  |
| 40438 | Take: Implode items across tracks into takes |  |  |  |  |
| 40543 | Take: Implode items on same track into takes |  |  |  |  |
| 40603 | Take: Paste as takes in items |  |  |  |  |
| 40639 | Take: Duplicate active take |  |  |  |  |
| 40642 | Take: Explode takes of items in place |  |  |  |  |
| 40643 | Take: Explode takes of items in order |  |  |  |  |
| 40693 | Take: Toggle take volume envelope |  |  |  |  |
| 40694 | Take: Toggle take pan envelope |  |  |  |  |
| 40695 | Take: Toggle take mute envelope |  |  |  |  |
| 41331 | Take: Set active take to custom color (wait for result)... |  |  |  |  |
| 41332 | Take: Set active take to one random color |  |  |  |  |
| 41333 | Take: Set active take to default color |  |  |  |  |
| 41334 | Take: Set all takes created in the same recording pass to custom color... |  |  |  |  |
| 41335 | Take: Set all takes created in the same recording pass to one random color |  |  |  |  |
| 41336 | Take: Set all takes created in the same recording pass to default color |  |  |  |  |
| 41337 | Take: Set all takes of selected items to default color |  |  |  |  |
| 41342 | Take: Activate take under mouse | Y |  |  |  |
| 41612 | Take: Toggle take pitch envelope |  |  |  |  |
| 41668 | Take: Toggle sample edits active (only editable when zoomed in) |  |  |  |  |
| 41926 | Take: Nudge active takes volume -1dB |  |  |  |  |
| 41927 | Take: Nudge active takes volume +1dB |  |  |  |  |
| 41974 | Take: View take envelopes for last touched/first selected item |  |  |  |  |
| 41976 | Take: Propagate to similarly-named active takes on track |  |  |  |  |
| 41978 | Take: Propagate to all similarly-named active takes |  |  |  |  |
| 42349 | Take: Cycle items to next take |  |  |  |  |
| 42350 | Take: Cycle items to previous take |  |  |  |  |
| 42635 | Take: Explode takes on selected tracks to fixed lanes |  |  |  |  |
| 42636 | Take: Explode takes on selected tracks to fixed lanes and add comp areas from active takes |  |  |  |  |
| 42637 | Take: Implode selected fixed lane tracks to takes using best efforts (overlapping items may be shortened) |  |  |  |  |
| 43782 | Take: Go to next detected audio pop/click for channel at mouse |  |  |  |  |
| 43783 | Take: Go to next detected audio pop/click for all channels at mouse |  |  |  |  |
| 43784 | Take: Go to previous detected audio pop/click for channel at mouse |  |  |  |  |
| 43785 | Take: Go to previous detected audio pop/click for all channels at mouse |  |  |  |  |
| 43786 | Take: Go to next detected audio pop/click for first selected item |  |  |  |  |
| 43787 | Take: Go to previous detected audio pop/click for first selected item |  |  |  |  |
| 43819 | Take: Set active take to custom color... |  |  |  |  |
| 45000 | Take: Set 1st take active |  |  |  |  |
| 45001 | Take: Set 2nd take active |  |  |  |  |
| 45002 | Take: Set 3rd take active |  |  |  |  |
| 45003 | Take: Set 4th take active |  |  |  |  |
| 45004 | Take: Set 5th take active |  |  |  |  |
| 45005 | Take: Set 6th take active |  |  |  |  |
| 45006 | Take: Set 7th take active |  |  |  |  |
| 45007 | Take: Set 8th take active |  |  |  |  |
| 45008 | Take: Set 9th take active |  |  |  |  |

## Transient detection sensitivity

| ID | Action | Shortcut | Mine | State | My state |
|---|---|---|---|---|---|
| 967 | Transient detection sensitivity: Adjust (MIDI CC/mousewheel only) |  |  |  |  |
| 41536 | Transient detection sensitivity: Increase |  |  |  |  |
| 41537 | Transient detection sensitivity: Decrease |  |  |  |  |

## Transient detection threshold

| ID | Action | Shortcut | Mine | State | My state |
|---|---|---|---|---|---|
| 968 | Transient detection threshold: Adjust (MIDI CC/mousewheel only) |  |  |  |  |
| 40218 | Transient detection threshold: Increase |  |  |  |  |
| 40219 | Transient detection threshold: Decrease |  |  |  |  |

## Video

| ID | Action | Shortcut | Mine | State | My state |
|---|---|---|---|---|---|
| 50122 | Video: Fullscreen |  |  | off |  |
| 50123 | Video: Clear video cache/re-render frames |  |  |  |  |
| 50125 | Video: Show/hide video window | Ctrl+Shift+V |  | off |  |
