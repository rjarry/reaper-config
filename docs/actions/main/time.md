# Actions: time, transport and markers

[Index](../../README.md)

- [Grid](#grid)
- [Loop points](#loop-points)
- [Markers](#markers)
- [Markers/Regions](#markersregions)
- [Pre-roll](#pre-roll)
- [Record](#record)
- [Region render matrix](#region-render-matrix)
- [Region/Marker manager](#regionmarker-manager)
- [Regions](#regions)
- [Regions/markers](#regionsmarkers)
- [Ruler](#ruler)
- [Scrub](#scrub)
- [Snapping](#snapping)
- [Tempo](#tempo)
- [Time selection](#time-selection)
- [Transport](#transport)

## Grid

| ID | Action | Shortcut | Mine | State | My state |
|---|---|---|---|---|---|
| 969 | Grid: Adjust swing grid (MIDI CC/mousewheel only) |  |  |  |  |
| 40725 | Grid: Toggle measure grid |  |  | off |  |
| 40774 | Grid: Set to 1/64 |  |  | off |  |
| 40775 | Grid: Set to 1/32 |  |  | off |  |
| 40776 | Grid: Set to 1/16 |  |  | off |  |
| 40777 | Grid: Set to 1/12 (1/8 triplet) |  |  | off |  |
| 40778 | Grid: Set to 1/8 |  |  | off |  |
| 40779 | Grid: Set to 1/4 |  |  | on |  |
| 40780 | Grid: Set to 1/2 |  |  | off |  |
| 40781 | Grid: Set to 1 |  |  | off |  |
| 40782 | Grid: Adjust by 1/1.5 |  |  |  |  |
| 40783 | Grid: Adjust by 1/2 |  |  |  |  |
| 40784 | Grid: Adjust by 1/3 |  |  |  |  |
| 40785 | Grid: Adjust by 1.5 |  |  |  |  |
| 40786 | Grid: Adjust by 2 |  |  |  |  |
| 40787 | Grid: Adjust by 3 |  |  |  |  |
| 40904 | Grid: Set framerate grid |  |  | off |  |
| 40923 | Grid: Set measure grid |  |  | off |  |
| 41047 | Grid: Set to 1/128 |  |  | off |  |
| 41210 | Grid: Set to 2 |  |  | off |  |
| 41211 | Grid: Set to 4 |  |  | off |  |
| 41212 | Grid: Set to 1/48 (1/32 triplet) |  |  | off |  |
| 41213 | Grid: Set to 1/24 (1/16 triplet) |  |  | off |  |
| 41214 | Grid: Set to 1/6 (1/4 triplet) |  |  | off |  |
| 41885 | Grid: Toggle framerate grid |  |  | off |  |
| 42000 | Grid: Set to 1/3 (1/2 triplet) |  |  | off |  |
| 42001 | Grid: Set to 1/18 |  |  | off |  |
| 42002 | Grid: Set to 1/10 (1/8 quintuplet) |  |  | off |  |
| 42003 | Grid: Set to 1/9 |  |  | off |  |
| 42004 | Grid: Set to 1/7 (1/4 septuplet) |  |  | off |  |
| 42005 | Grid: Set to 1/5 (1/4 quintuplet) |  |  | off |  |
| 42006 | Grid: Set to 3 |  |  | off |  |
| 42007 | Grid: Set to 2/3 (whole note triplet) |  |  | off |  |
| 42010 | Grid: Use the same grid division in arrange view and MIDI editor |  |  | off |  |
| 42304 | Grid: Toggle swing grid |  |  | off |  |
| 42331 | Grid: Divide arrange view vertically by measures |  |  | off |  |

## Loop points

| ID | Action | Shortcut | Mine | State | My state |
|---|---|---|---|---|---|
| 40222 | Loop points: Set start point | { |  |  |  |
| 40223 | Loop points: Set end point | } |  |  |  |
| 40624 | Loop points: Remove (unselect) loop points, if not linked to time selection, ignoring lock state |  |  |  |  |
| 40634 | Loop points: Remove (unselect) loop point selection |  |  |  |  |
| 40721 | Loop points: Halve loop length |  |  |  |  |
| 40722 | Loop points: Double loop length |  |  |  |  |
| 41039 | Loop points: Set loop points to items |  |  |  |  |
| 43210 | Loop points: Move start point to cursor (preserve length) |  |  |  |  |
| 43211 | Loop points: Move end point to cursor (preserve length) |  |  |  |  |

## Markers

| ID | Action | Shortcut | Mine | State | My state |
|---|---|---|---|---|---|
| 40157 | Markers: Insert marker at current position | M | **none** |  |  |
| 40160 | Markers: Go to marker 10 | 0 |  |  |  |
| 40161 | Markers: Go to marker 01 | 1 |  |  |  |
| 40162 | Markers: Go to marker 02 | 2 |  |  |  |
| 40163 | Markers: Go to marker 03 | 3 |  |  |  |
| 40164 | Markers: Go to marker 04 | 4 |  |  |  |
| 40165 | Markers: Go to marker 05 | 5 |  |  |  |
| 40166 | Markers: Go to marker 06 | 6 |  |  |  |
| 40167 | Markers: Go to marker 07 | 7 |  |  |  |
| 40168 | Markers: Go to marker 08 | 8 |  |  |  |
| 40169 | Markers: Go to marker 09 | 9 |  |  |  |
| 40171 | Markers: Insert and/or edit marker at current position | Shift+M |  |  |  |
| 40172 | Markers: Go to previous marker/project start | [ | **[, (** |  |  |
| 40173 | Markers: Go to next marker/project end | ] | **], )** |  |  |
| 40174 | Markers: Insert region from time selection | Shift+R |  |  |  |
| 40304 | Markers: Set custom color for marker near cursor (wait for result)... |  |  |  |  |
| 40305 | Markers: Set custom color for region near cursor (wait for result)... |  |  |  |  |
| 40306 | Markers: Insert region from time selection and edit... |  |  |  |  |
| 40348 | Markers: Insert region from selected items |  |  |  |  |
| 40393 | Markers: Insert region from selected items and edit... |  |  |  |  |
| 40420 | Markers: Remove all markers from time selection |  |  |  |  |
| 40613 | Markers: Delete marker near cursor |  |  |  |  |
| 40614 | Markers: Edit marker near cursor |  |  |  |  |
| 40615 | Markers: Delete region near cursor |  |  |  |  |
| 40616 | Markers: Edit region near cursor |  |  |  |  |
| 40617 | Markers: Delete time signature marker near cursor |  |  |  |  |
| 40618 | Markers: Edit time signature marker near cursor |  |  |  |  |
| 40656 | Markers: Add/move marker 10 to play/edit cursor | Ctrl+0 |  |  |  |
| 40657 | Markers: Add/move marker 1 to play/edit cursor | Ctrl+1 |  |  |  |
| 40658 | Markers: Add/move marker 2 to play/edit cursor | Ctrl+2 |  |  |  |
| 40659 | Markers: Add/move marker 3 to play/edit cursor | Ctrl+3 |  |  |  |
| 40660 | Markers: Add/move marker 4 to play/edit cursor | Ctrl+4 |  |  |  |
| 40661 | Markers: Add/move marker 5 to play/edit cursor | Ctrl+5 |  |  |  |
| 40662 | Markers: Add/move marker 6 to play/edit cursor | Ctrl+6 |  |  |  |
| 40663 | Markers: Add/move marker 7 to play/edit cursor | Ctrl+7 |  |  |  |
| 40664 | Markers: Add/move marker 8 to play/edit cursor | Ctrl+8 |  |  |  |
| 40665 | Markers: Add/move marker 9 to play/edit cursor | Ctrl+9 |  |  |  |
| 40925 | Markers: Quantize tempo markers to MIDI resolution |  |  |  |  |
| 41251 | Markers: Go to marker 11 |  |  |  |  |
| 41252 | Markers: Go to marker 12 |  |  |  |  |
| 41253 | Markers: Go to marker 13 |  |  |  |  |
| 41254 | Markers: Go to marker 14 |  |  |  |  |
| 41255 | Markers: Go to marker 15 |  |  |  |  |
| 41256 | Markers: Go to marker 16 |  |  |  |  |
| 41257 | Markers: Go to marker 17 |  |  |  |  |
| 41258 | Markers: Go to marker 18 |  |  |  |  |
| 41259 | Markers: Go to marker 19 |  |  |  |  |
| 41260 | Markers: Go to marker 20 |  |  |  |  |
| 41261 | Markers: Go to marker 21 |  |  |  |  |
| 41262 | Markers: Go to marker 22 |  |  |  |  |
| 41263 | Markers: Go to marker 23 |  |  |  |  |
| 41264 | Markers: Go to marker 24 |  |  |  |  |
| 41265 | Markers: Go to marker 25 |  |  |  |  |
| 41266 | Markers: Go to marker 26 |  |  |  |  |
| 41267 | Markers: Go to marker 27 |  |  |  |  |
| 41268 | Markers: Go to marker 28 |  |  |  |  |
| 41269 | Markers: Go to marker 29 |  |  |  |  |
| 41270 | Markers: Go to marker 30 |  |  |  |  |
| 41664 | Markers: Insert separate regions for each selected item |  |  |  |  |
| 41896 | Markers: Set region near cursor to default color |  |  |  |  |
| 41897 | Markers: Set marker near cursor to default color |  |  |  |  |
| 43580 | Markers: Insert marker at mouse position ignoring snap |  |  |  |  |
| 43581 | Markers: Insert and/or edit marker at mouse position ignoring snap |  |  |  |  |
| 43582 | Markers: Insert marker at mouse position |  |  |  |  |
| 43583 | Markers: Insert and/or edit marker at mouse position |  |  |  |  |
| 43584 | Markers: Quick-add or edit marker at current position |  |  |  |  |
| 43585 | Markers: Quick-add or edit marker at mouse position |  |  |  |  |
| 43586 | Markers: Quick-add or edit marker at mouse position ignoring snap |  |  |  |  |
| 43816 | Markers: Set custom color for selected markers or marker near cursor... |  |  |  |  |
| 43817 | Markers: Set custom color for selected region or region near cursor... |  |  |  |  |
| 47306 | Markers: Insert marker at edit cursor |  |  |  |  |
| 47307 | Markers: Insert and/or edit marker at edit cursor |  |  |  |  |
| 47308 | Markers: Quick-add or edit marker at edit cursor |  |  |  |  |

## Markers/Regions

| ID | Action | Shortcut | Mine | State | My state |
|---|---|---|---|---|---|
| 41758 | Markers/Regions: Export markers/regions to file |  |  |  |  |
| 41759 | Markers/Regions: Import markers/regions from file (replace existing) |  |  |  |  |
| 41760 | Markers/Regions: Import markers/regions from file (merge with existing) |  |  |  |  |

## Pre-roll

| ID | Action | Shortcut | Mine | State | My state |
|---|---|---|---|---|---|
| 41038 | Pre-roll: Toggle pre-roll on record [deprecated duplicate] |  |  | off |  |
| 41818 | Pre-roll: Toggle pre-roll on play |  |  | off |  |
| 41819 | Pre-roll: Toggle pre-roll on record |  |  | off |  |

## Record

| ID | Action | Shortcut | Mine | State | My state |
|---|---|---|---|---|---|
| 40076 | Record: Set record mode to time selection auto-punch |  |  | off |  |
| 40252 | Record: Set record mode to normal |  |  | on |  |
| 40253 | Record: Set record mode to selected item auto-punch |  |  | off |  |
| 40666 | Record: Start new files during recording |  |  |  |  |
| 40669 | Record: Remove recorded media not yet in project |  |  |  |  |
| 40670 | Record: Add recorded media to project |  |  |  |  |

## Region render matrix

| ID | Action | Shortcut | Mine | State | My state |
|---|---|---|---|---|---|
| 41890 | Region render matrix: Render master mix for all regions |  |  |  |  |
| 41891 | Region render matrix: Render all tracks for all regions |  |  |  |  |
| 41892 | Region render matrix: Render only selected tracks for all regions |  |  |  |  |
| 41893 | Region render matrix: Add selected tracks to render list for all regions |  |  |  |  |

## Region/Marker manager

| ID | Action | Shortcut | Mine | State | My state |
|---|---|---|---|---|---|
| 42324 | Region/Marker manager: Show regions/markers in visible lanes only |  |  | off |  |
| 43543 | Region/Marker manager: Show regions |  |  | on |  |
| 43544 | Region/Marker manager: Show markers |  |  | off |  |

## Regions

| ID | Action | Shortcut | Mine | State | My state |
|---|---|---|---|---|---|
| 41761 | Regions: Go to region 01 after current region finishes playing (smooth seek) | Alt+1 |  |  |  |
| 41762 | Regions: Go to region 02 after current region finishes playing (smooth seek) | Alt+2 |  |  |  |
| 41763 | Regions: Go to region 03 after current region finishes playing (smooth seek) | Alt+3 |  |  |  |
| 41764 | Regions: Go to region 04 after current region finishes playing (smooth seek) | Alt+4 |  |  |  |
| 41765 | Regions: Go to region 05 after current region finishes playing (smooth seek) | Alt+5 |  |  |  |
| 41766 | Regions: Go to region 06 after current region finishes playing (smooth seek) | Alt+6 |  |  |  |
| 41767 | Regions: Go to region 07 after current region finishes playing (smooth seek) | Alt+7 |  |  |  |
| 41768 | Regions: Go to region 08 after current region finishes playing (smooth seek) | Alt+8 |  |  |  |
| 41769 | Regions: Go to region 09 after current region finishes playing (smooth seek) | Alt+9 |  |  |  |
| 41770 | Regions: Go to region 10 after current region finishes playing (smooth seek) | Alt+0 |  |  |  |
| 41771 | Regions: Go to region 11 after current region finishes playing (smooth seek) |  |  |  |  |
| 41772 | Regions: Go to region 12 after current region finishes playing (smooth seek) |  |  |  |  |
| 41773 | Regions: Go to region 13 after current region finishes playing (smooth seek) |  |  |  |  |
| 41774 | Regions: Go to region 14 after current region finishes playing (smooth seek) |  |  |  |  |
| 41775 | Regions: Go to region 15 after current region finishes playing (smooth seek) |  |  |  |  |
| 41776 | Regions: Go to region 16 after current region finishes playing (smooth seek) |  |  |  |  |
| 41777 | Regions: Go to region 17 after current region finishes playing (smooth seek) |  |  |  |  |
| 41778 | Regions: Go to region 18 after current region finishes playing (smooth seek) |  |  |  |  |
| 41779 | Regions: Go to region 19 after current region finishes playing (smooth seek) |  |  |  |  |
| 41780 | Regions: Go to region 20 after current region finishes playing (smooth seek) |  |  |  |  |
| 41781 | Regions: Go to region 21 after current region finishes playing (smooth seek) |  |  |  |  |
| 41782 | Regions: Go to region 22 after current region finishes playing (smooth seek) |  |  |  |  |
| 41783 | Regions: Go to region 23 after current region finishes playing (smooth seek) |  |  |  |  |
| 41784 | Regions: Go to region 24 after current region finishes playing (smooth seek) |  |  |  |  |
| 41785 | Regions: Go to region 25 after current region finishes playing (smooth seek) |  |  |  |  |
| 41786 | Regions: Go to region 26 after current region finishes playing (smooth seek) |  |  |  |  |
| 41787 | Regions: Go to region 27 after current region finishes playing (smooth seek) |  |  |  |  |
| 41788 | Regions: Go to region 28 after current region finishes playing (smooth seek) |  |  |  |  |
| 41789 | Regions: Go to region 29 after current region finishes playing (smooth seek) |  |  |  |  |
| 41790 | Regions: Go to region 30 after current region finishes playing (smooth seek) |  |  |  |  |
| 41791 | Regions: Go to region 31 after current region finishes playing (smooth seek) |  |  |  |  |
| 41792 | Regions: Go to region 32 after current region finishes playing (smooth seek) |  |  |  |  |
| 41793 | Regions: Go to region 33 after current region finishes playing (smooth seek) |  |  |  |  |
| 41794 | Regions: Go to region 34 after current region finishes playing (smooth seek) |  |  |  |  |
| 41795 | Regions: Go to region 35 after current region finishes playing (smooth seek) |  |  |  |  |
| 41796 | Regions: Go to region 36 after current region finishes playing (smooth seek) |  |  |  |  |
| 41797 | Regions: Go to region 37 after current region finishes playing (smooth seek) |  |  |  |  |
| 41798 | Regions: Go to region 38 after current region finishes playing (smooth seek) |  |  |  |  |
| 41799 | Regions: Go to region 39 after current region finishes playing (smooth seek) |  |  |  |  |
| 41800 | Regions: Go to region 40 after current region finishes playing (smooth seek) |  |  |  |  |
| 41801 | Regions: Go to previous region after current region finishes playing (smooth seek) |  |  |  |  |
| 41802 | Regions: Go to next region after current region finishes playing (smooth seek) |  |  |  |  |
| 42679 | Regions: Select/unselect all regions for rendering |  |  |  |  |
| 43102 | Regions: Set loop points to current region |  |  |  |  |
| 43103 | Regions: Set loop points to previous region |  |  |  |  |
| 43144 | Regions: Set loop points to next region |  |  |  |  |

## Regions/markers

| ID | Action | Shortcut | Mine | State | My state |
|---|---|---|---|---|---|
| 40898 | Regions/markers: Renumber all regions and markers in timeline order |  |  |  |  |
| 43715 | Regions/markers: Renumber all regions and markers in timeline order by ruler lane |  |  |  |  |

## Ruler

| ID | Action | Shortcut | Mine | State | My state |
|---|---|---|---|---|---|
| 42320 | Ruler: Set to default height |  |  |  |  |
| 42321 | Ruler: Set to minimum height |  |  |  |  |
| 42322 | Ruler: Set to maximum height |  |  |  |  |
| 42323 | Ruler: Show/collapse all ruler lanes |  |  | on |  |
| 42325 | Ruler: Display tempo and time signature changes in separate lanes (when size permits) |  |  | off | **on** |
| 42326 | Ruler: Display tempo changes |  |  | on |  |
| 42327 | Ruler: Display time signature changes |  |  | on |  |
| 42328 | Ruler: Display region and marker lines in arrange view |  |  | on |  |
| 42329 | Ruler: Display time signature lines in arrange view |  |  | on |  |
| 42435 | Ruler: Display region number even if region is named |  |  | on |  |
| 42436 | Ruler: Display region number/name when region edge is not visible |  |  | on |  |
| 43345 | Ruler: Set 0:00 to current edit cursor |  |  |  |  |
| 43346 | Ruler: Reset project start time |  |  |  |  |
| 43347 | Ruler: Set measure 1 to nearest measure to current edit cursor |  |  |  |  |
| 43348 | Ruler: Reset project start measure |  |  |  |  |
| 43484 | Ruler: Show/hide selected project markers |  |  |  |  |
| 43485 | Ruler: Show/hide all project markers |  |  | on |  |
| 43486 | Ruler: Show/hide selected project regions |  |  |  |  |
| 43487 | Ruler: Show/hide all project regions |  |  | on |  |
| 43488 | Ruler: Show/hide selected project regions and markers |  |  |  |  |
| 43489 | Ruler: Show/hide all project regions and markers |  |  | on |  |
| 43492 | Ruler: Rename ruler lane 1 |  |  |  |  |
| 43493 | Ruler: Rename ruler lane 2 |  |  |  |  |
| 43494 | Ruler: Rename ruler lane 3 |  |  |  |  |
| 43495 | Ruler: Rename ruler lane 4 |  |  |  |  |
| 43496 | Ruler: Rename ruler lane 5 |  |  |  |  |
| 43497 | Ruler: Rename ruler lane 6 |  |  |  |  |
| 43498 | Ruler: Rename ruler lane 7 |  |  |  |  |
| 43499 | Ruler: Rename ruler lane 8 |  |  |  |  |
| 43500 | Ruler: Rename ruler lane 9 |  |  |  |  |
| 43501 | Ruler: Rename ruler lane 10 |  |  |  |  |
| 43502 | Ruler: Rename ruler lane 11 |  |  |  |  |
| 43503 | Ruler: Rename ruler lane 12 |  |  |  |  |
| 43504 | Ruler: Rename ruler lane 13 |  |  |  |  |
| 43505 | Ruler: Rename ruler lane 14 |  |  |  |  |
| 43506 | Ruler: Rename ruler lane 15 |  |  |  |  |
| 43507 | Ruler: Rename ruler lane 16 |  |  |  |  |
| 43508 | Ruler: Show/hide ruler lane 1 |  |  |  |  |
| 43509 | Ruler: Show/hide ruler lane 2 |  |  |  |  |
| 43510 | Ruler: Show/hide ruler lane 3 |  |  |  |  |
| 43511 | Ruler: Show/hide ruler lane 4 |  |  |  |  |
| 43512 | Ruler: Show/hide ruler lane 5 |  |  |  |  |
| 43513 | Ruler: Show/hide ruler lane 6 |  |  |  |  |
| 43514 | Ruler: Show/hide ruler lane 7 |  |  |  |  |
| 43515 | Ruler: Show/hide ruler lane 8 |  |  |  |  |
| 43516 | Ruler: Show/hide ruler lane 9 |  |  |  |  |
| 43517 | Ruler: Show/hide ruler lane 10 |  |  |  |  |
| 43518 | Ruler: Show/hide ruler lane 11 |  |  |  |  |
| 43519 | Ruler: Show/hide ruler lane 12 |  |  |  |  |
| 43520 | Ruler: Show/hide ruler lane 13 |  |  |  |  |
| 43521 | Ruler: Show/hide ruler lane 14 |  |  |  |  |
| 43522 | Ruler: Show/hide ruler lane 15 |  |  |  |  |
| 43523 | Ruler: Show/hide ruler lane 16 |  |  |  |  |
| 43524 | Ruler: Delete ruler lane 1 |  |  |  |  |
| 43525 | Ruler: Delete ruler lane 2 |  |  |  |  |
| 43526 | Ruler: Delete ruler lane 3 |  |  |  |  |
| 43527 | Ruler: Delete ruler lane 4 |  |  |  |  |
| 43528 | Ruler: Delete ruler lane 5 |  |  |  |  |
| 43529 | Ruler: Delete ruler lane 6 |  |  |  |  |
| 43530 | Ruler: Delete ruler lane 7 |  |  |  |  |
| 43531 | Ruler: Delete ruler lane 8 |  |  |  |  |
| 43532 | Ruler: Delete ruler lane 9 |  |  |  |  |
| 43533 | Ruler: Delete ruler lane 10 |  |  |  |  |
| 43534 | Ruler: Delete ruler lane 11 |  |  |  |  |
| 43535 | Ruler: Delete ruler lane 12 |  |  |  |  |
| 43536 | Ruler: Delete ruler lane 13 |  |  |  |  |
| 43537 | Ruler: Delete ruler lane 14 |  |  |  |  |
| 43538 | Ruler: Delete ruler lane 15 |  |  |  |  |
| 43539 | Ruler: Delete ruler lane 16 |  |  |  |  |
| 43540 | Ruler: Add ruler lane... |  |  |  |  |
| 43541 | Ruler: Quick add ruler lane |  |  |  |  |
| 43542 | Ruler: Ruler lane manager... |  |  | off |  |
| 43587 | Ruler: Collapse ruler lanes when ruler is too small to display them |  |  | off | **on** |
| 43709 | Ruler: Resize ruler when lane count changes |  |  | on |  |
| 43710 | Ruler: Display marker number even if marker is named |  |  | on |  |
| 43711 | Ruler: Resize now to fit all ruler lanes |  |  |  |  |
| 43716 | Ruler: Hide tempo/time signature area if project has no tempo/time signature changes |  |  | off | **on** |

## Scrub

| ID | Action | Shortcut | Mine | State | My state |
|---|---|---|---|---|---|
| 41187 | Scrub: Toggle looped-segment scrub at edit cursor |  |  | off |  |
| 41188 | Scrub: Enable looped-segment scrub at edit cursor |  |  | off |  |
| 41189 | Scrub: Disable looped-segment scrub at edit cursor |  |  | on |  |
| 43593 | Scrub: Toggle preference for one-shot segment scrub when moving edit cursor |  |  | off |  |
| 43594 | Scrub: Play one one-shot segment scrub at edit cursor |  |  |  |  |
| 43617 | Scrub: Invert looped-segment scrub range |  |  |  |  |
| 43632 | Scrub: Prompt to edit looped-segment scrub range |  |  |  |  |

## Snapping

| ID | Action | Shortcut | Mine | State | My state |
|---|---|---|---|---|---|
| 40753 | Snapping: Disable snap |  |  |  |  |
| 40754 | Snapping: Enable snap |  |  |  |  |
| 40755 | Snapping: Save snap state |  |  |  |  |
| 40756 | Snapping: Restore snap state |  |  |  |  |

## Tempo

| ID | Action | Shortcut | Mine | State | My state |
|---|---|---|---|---|---|
| 41129 | Tempo: Increase current project tempo 01 BPM |  |  |  |  |
| 41130 | Tempo: Decrease current project tempo 01 BPM |  |  |  |  |
| 41131 | Tempo: Increase current project tempo 10 percent |  |  |  |  |
| 41132 | Tempo: Decrease current project tempo 10 percent |  |  |  |  |
| 41133 | Tempo: Increase current project tempo 100 percent (double) |  |  |  |  |
| 41134 | Tempo: Decrease current project tempo 50 percent (half) |  |  |  |  |
| 41135 | Tempo: Increase current project tempo 10 BPM |  |  |  |  |
| 41136 | Tempo: Decrease current project tempo 10 BPM |  |  |  |  |
| 41137 | Tempo: Increase current project tempo 0.1 BPM |  |  |  |  |
| 41138 | Tempo: Decrease current project tempo 0.1 BPM |  |  |  |  |

## Time selection

| ID | Action | Shortcut | Mine | State | My state |
|---|---|---|---|---|---|
| 40020 | Time selection: Remove (unselect) time selection and loop points | ESC |  |  |  |
| 40037 | Time selection: Shift left (by time selection length) | &lt; |  |  |  |
| 40038 | Time selection: Shift right (by time selection length) | > |  |  |  |
| 40039 | Time selection: Nudge left | , |  |  |  |
| 40040 | Time selection: Nudge right | . |  |  |  |
| 40049 | Time selection: Crop project to time selection |  |  |  |  |
| 40102 | Time selection: Move cursor left, creating time selection | Shift+Left |  |  |  |
| 40103 | Time selection: Move cursor right, creating time selection | Shift+Right |  |  |  |
| 40200 | Time selection: Insert empty space at time selection (moving later items) |  |  |  |  |
| 40201 | Time selection: Remove contents of time selection (moving later items) |  |  |  |  |
| 40290 | Time selection: Set time selection to items |  |  |  |  |
| 40320 | Time selection: Nudge left edge left | Ctrl+&lt; |  |  |  |
| 40321 | Time selection: Nudge left edge right | Ctrl+> |  |  |  |
| 40322 | Time selection: Nudge right edge left | Ctrl+Alt+&lt; |  |  |  |
| 40323 | Time selection: Nudge right edge right | Ctrl+Alt+> |  |  |  |
| 40396 | Time selection: Move contents of time selection to edit cursor (moving later items) |  |  |  |  |
| 40397 | Time selection: Copy contents of time selection to edit cursor (moving later items) |  |  |  |  |
| 40622 | Time selection: Move loop points to time selection |  |  |  |  |
| 40623 | Time selection: Move time selection to loop points |  |  |  |  |
| 40625 | Time selection: Set start point |  |  |  |  |
| 40626 | Time selection: Set end point |  |  |  |  |
| 40635 | Time selection: Remove (unselect) time selection |  |  |  |  |
| 40802 | Time selection: Extend time selection to next transient in items |  |  |  |  |
| 40803 | Time selection: Swap left edge of time selection to next transient in items |  |  |  |  |
| 43212 | Time selection: Move start point to cursor (preserve length) |  |  |  |  |
| 43213 | Time selection: Move end point to cursor (preserve length) |  |  |  |  |

## Transport

| ID | Action | Shortcut | Mine | State | My state |
|---|---|---|---|---|---|
| 974 | Transport: Scrub/jog fine control (MIDI CC relative only) | Ctrl+MultiRotate |  |  |  |
| 992 | Transport: Scrub/jog (MIDI CC relative/absolute only) | MultiRotate |  |  |  |
| 1007 | Transport: Play |  |  | off |  |
| 1008 | Transport: Pause |  |  | off |  |
| 1013 | Transport: Record | Ctrl+R |  | off |  |
| 1016 | Transport: Stop |  |  |  |  |
| 1068 | Transport: Toggle repeat | R | **C** | off |  |
| 1134 | Transport: Tap tempo |  |  |  |  |
| 40003 | Transport: Start/stop recording at next measure |  |  |  |  |
| 40042 | Transport: Go to start of project | W, Home | **W, Home, Enter** |  |  |
| 40043 | Transport: Go to end of project | End |  |  |  |
| 40044 | Transport: Play/stop | Space | **none** |  |  |
| 40045 | Transport: Start/stop recording at next beat |  |  |  |  |
| 40046 | Transport: Start/stop recording at edit cursor |  |  |  |  |
| 40056 | Transport: Start/stop recording at next project marker |  |  |  |  |
| 40067 | Transport: Start/stop recording after 2 beats |  |  |  |  |
| 40073 | Transport: Play/pause | Enter, Ctrl+Space | **Ctrl+Space** |  |  |
| 40084 | Transport: Rewind a little bit | Ctrl+Left |  |  |  |
| 40085 | Transport: Fast forward a little bit | Ctrl+Right |  |  |  |
| 40260 | Transport: Toggle transport docked to main window |  |  | on |  |
| 40317 | Transport: Play (skip time selection) | Alt+Space |  |  |  |
| 40328 | Transport: Play/stop (move edit cursor on stop) |  |  |  |  |
| 40379 | Transport: Time unit to ruler |  |  | on |  |
| 40410 | Transport: Time unit: Minutes:Seconds |  |  | off |  |
| 40411 | Transport: Time unit: Measures.Beats |  |  | off |  |
| 40412 | Transport: Time unit: Seconds |  |  | off |  |
| 40413 | Transport: Time unit: Samples |  |  | off |  |
| 40414 | Transport: Time unit: Hours:Minutes:Seconds:Frames |  |  | off |  |
| 40521 | Transport: Set playrate to 1.0 |  |  |  |  |
| 40522 | Transport: Increase playrate by ~6% (one semitone) |  |  |  |  |
| 40523 | Transport: Decrease playrate by ~6% (one semitone) |  |  |  |  |
| 40524 | Transport: Increase playrate by ~0.6% (10 cents) |  |  |  |  |
| 40525 | Transport: Decrease playrate by ~0.6% (10 cents) |  |  |  |  |
| 40526 | Transport: Apply playrate to current BPM (no reset playrate) |  |  |  |  |
| 40531 | Transport: Show playrate control |  |  | on |  |
| 40532 | Transport: Show play state as text |  |  | on |  |
| 40533 | Transport: Center transport controls |  |  | off |  |
| 40534 | Transport: Time unit: Measures.Beats / minutes:Seconds |  |  | off |  |
| 40667 | Transport: Stop (save all recorded media) |  |  |  |  |
| 40668 | Transport: Stop (DELETE all recorded media) |  |  |  |  |
| 40671 | Transport: Toggle preserve pitch in audio items when changing master playrate |  |  | off |  |
| 40672 | Transport: Apply playrate to current BPM |  |  |  |  |
| 40680 | Transport: Show time signature |  |  | on |  |
| 40868 | Transport: Toggle transport home/end marker navigation |  |  | off |  |
| 41603 | Transport: Show transport docked below arrange |  |  | on | **off** |
| 41604 | Transport: Show transport docked above ruler |  |  | off |  |
| 41605 | Transport: Show transport docked to bottom of main window |  |  | off |  |
| 41606 | Transport: Show transport docked to top of main window |  |  | off | **on** |
| 41608 | Transport: Show transport in docker |  |  | off |  |
| 41834 | Transport: Toggle stop playback at end of loop if repeat is disabled |  |  | off |  |
| 41972 | Transport: Time unit: Absolute frames |  |  | off |  |
| 42305 | Transport: Flash transport yellow on possible audio device underrun |  |  | off |  |
| 42366 | Transport: Secondary time unit: None |  |  | off |  |
| 42367 | Transport: Secondary time unit: Minutes:Seconds |  |  | off |  |
| 42368 | Transport: Secondary time unit: Seconds |  |  | off |  |
| 42369 | Transport: Secondary time unit: Samples |  |  | off |  |
| 42370 | Transport: Secondary time unit: Hours:Minutes:Seconds:Frames |  |  | off |  |
| 42371 | Transport: Secondary time unit: Absolute frames |  |  | off |  |
| 42792 | Transport: Secondary time unit: Measures.Beats |  |  | off |  |
| 43354 | Transport: Play (solo selected items) |  |  |  |  |
| 43355 | Transport: Play (stop at end of selected items, ignore loop selection) |  |  |  |  |
