# Preferences: Media

[Index](../README.md)

- [Media](#media)
- [Media > MIDI](#media--midi)
- [Media > Peaks Generation](#media--peaks-generation)
- [Media > Video](#media--video)
- [Media > Import](#media--import)

## Media

| Setting | Default | Mine | Key (bit) | Description |
|---|---|---|---|---|
| Set media items offline when application is not active | on |  | `offlineinact` (1) | Sets project media inactive when REAPER is inactive, so that other programs can access/modify the media. |
| Allow videos to go offline (slow) | off |  | `offlineinact` (4) | Allows video items (and certain audio items decoded by VLC/FFmpeg, and still images) to be set offline, which can be slow to bring back online. |
| Prompt to confirm filename on "open copy in editor" | off |  | `opencopyprompt` (1) | Allow choosing the filename used when using "open copy" action. If unchecked, the default filename will be used. |
| Tail length when using Apply FX to items (ms) | 1000 |  | `applyfxtail` | When using apply FX action, allow this much extra time at the end for reverb tails, delay lines, etc. |
| Take FX tail length (ms) | 2000 |  | `itemfxtail` | When using the batch converter or various render/apply FX actions with per-item/take FX, add this much time past the item end for tails. |
| Duplicate take FX when splitting items (including splits caused by recording new takes) | on |  | `relativeedges` (8) | When using take FX, duplicate take FX when splitting (so that new split items get copies of the FX). Caution, this can use a lot of RAM if you aren't careful. |

## Media > MIDI

| Setting | Default | Mine | Key (bit) | Description |
|---|---|---|---|---|
| MIDI octave name display offset | 0 |  | `midioctoffs` | By default, middle C (MIDI note 60) is labeled C4, A=440Hz (MIDI note 69) is A4. A display offset of -1 causes these notes to be labeled C3/A3, etc. |
| Allow trim of MIDI items when splitting (does not apply to pooled MIDI) | on |  | `trimmidionsplit` (1) | When splitting a MIDI item, split the underlying MIDI data source if possible (inserting new note-ons/offs, and optionally CC/PC). |
| Chase CC/PC | on |  | `trimmidionsplit` (4) | When splitting a MIDI data source, chase CC/PC values for the new items. |
| Pool MIDI source data when pasting or duplicating media items | off |  | `trimmidionsplit` (2) | Pooled (ghosted) MIDI source data can be converted to a separate editable media item (unpooled) by gluing the media item. |
| Create new MIDI items as | MIDI items (in project, recommended) |  | `opencopyprompt` | "MIDI items (in project, recommended)": New MIDI items will be stored as native REAPER data inside the project file (.RPP), which allows more flexible editing and preserves note selections. ".MID files": New MIDI items will be stored as .MID files on disk, which is less flexible for editing but more portable. Choices: MIDI items (in project, recommended); .MID files. |
| Prompt to confirm filename on "insert new MIDI item" | off |  |  | Prompt for a filename when creating new items as .MID files (otherwise a unique but not very meaningful name will be used). |
| Import existing MIDI files as | MIDI items (in project, recommended) |  | `opencopyprompt` | "MIDI items (in project, recommended)": Automatically convert imported MIDI files to in-project items, so that edits will not affect the source .MID file. ".MID file reference": Import MIDI files as references to the source .MID file, so that edits will alter the source file on disk. Choices: MIDI items (in project, recommended); .MID file reference. |
| Ticks per quarter note for new MIDI items | 960 |  | `miditicksperbeat` | Data resolution for new MIDI items. 960ppq is two ticks per millisecond at 120bpm, which is suitable for almost all purposes. |
| CC segment interpolation resolution (PPQ) | 32 |  | `midiccinterp` | Default PPQ for non-square CC segment interpolation -- this is configurable per-MIDI item; new items are created with this value. |
| MIDI CC touch-replace recording timeout (ms) | 1000 |  | `midicctouchtimeout` | Timeout touch-replace recording when a CC/pitch message hasn't been sent in this many millseconds |
| Import multichannel MIDI files | Always prompt when importing multichannel MIDI |  | `opencopyprompt` | Multichannel MIDI files can be imported to a single track, or to separate tracks per channel. Choices: As a multichannel item on a single track; As single-channel items on multiple tracks; Always prompt when importing multichannel MIDI. |
| Handle type 0 MIDI files containing meta-events as if they were multichannel MIDI files | off |  | `opencopyprompt` (512) | When importing a single-channel MIDI file that contains lyrics or other meta-events, obey the user preference for importing multichannel MIDI. |
| Always prompt to import tempo from MIDI files with simple tempo maps (holding ctrl toggles) | off |  | `opencopyprompt` (256) | Prompt to import tempo map when importing MIDI files with simple tempo information (hold control when importing to temporarily toggle). |
| Snap time signature change events to whole bars when importing MIDI files | on |  | `rbn` (8) | When importing a MIDI file, time signature change events can be snapped to whole measures (recommended). |
| Snap tempo change events to whole beats when importing MIDI files | off |  | `rbn` (16) | When importing a MIDI file, tempo change events can be snapped to whole beats. |
| Character set for exported .MID text events | Latin-1 |  | `rbn` | Export MIDI text events as Latin-1 (some international characters, maximum compatibility), UTF-8 (full character support), or 7-bit ASCII. Choices: Latin-1; UTF-8; ASCII (7-bit). |

## Media > Peaks Generation

| Setting | Default | Mine | Key (bit) | Description |
|---|---|---|---|---|
| Generate peak caches: on import | on |  | `peakcachegenmode` (1) | Generate item peak cache files on file import (recommended). |
| Generate peak caches: on project load | on |  | `peakcachegenmode` (2) | Generate item peak cache files on project load (recommended). |
| Generate peak caches: when bringing media online | on |  | `offlineinact` (2) | If project media is set inactive when REAPER is inactive, having this checked will cause peaks to be rebuilt on demand if necessary. |
| Ignore media file modified-timestamp changes for peak caches | off |  | `peakcachegenmode` (32) | Require manual rebuild of peaks when media file timestamps change, this can fix issues with cloud-synchronized disks/folders. |
| Automatically rebuild peaks if necessary when enabling loudness/spectral/spectrogram | on |  | `showpeaks` (128) | Automatically re-generate peaks files if needed when enabling different display modes. If disabled, peaks files will need to be be explicitly re-generated. |
| Do not generate any enhanced peaks when in plain peaks view (faster) | on |  | `showpeaks` (64) | Enabled by default, prevents generating enhanced peaks when in plain peaks mode, which is faster and produces smaller peak files. |
| Do not generate spectral peaks unless in spectral peaks view | off |  | `showpeaks` (65536) | If enabled, do not generate spectral peak information unless actually in spectral peak mode (potentially requiring a peaks rebuild). |
| Do not generate spectrogram peaks unless spectrogram enabled | on |  | `showpeaks` (131072) | Enabled by default, do not generate spectrogram information unless actually viewing spectrogram. |
| Show status window while building peaks | on |  | `showpeaksbuild` (1) | Display a status window when generating peaks. |
| Prioritize peak building order for multiple files | Longest media first |  | `peakcachegenmode` | Chooses which item peaks are built first. The default is to calculate the longest items first, which will minimize the total time when used with parallel building. Choices: Longest media first; Project order; Track order; Filename order. |
| Allow building multiple peaks in parallel (faster) | on |  | `peakcachegenmode` (16) | Allow REAPER to generate peaks for multiple files at once, which is faster but uses more CPU cores. |
| Put new peak files in peaks/ subfolder relative to media | on | **off** | `altpeaks` (4) | Prefers to store newly created peak cache files in a directory named "peaks" relative to the media file. |
| Store peak caches in alternate path if unable to write to media file directory | on |  | `altpeaks` (2) | If unable to write to the media directory, use the alternate path (set in Preferences/General/Path) to store peak cache files. |
| Desired cache resolution (samples/sec) | 300 |  | `peakcachegenrs` | The highest resolution peaks generated in peak cache files. 300 is recommended. Higher or lower can result in diminished performance in different scenarios. |

## Media > Video

| Setting | Default | Mine | Key (bit) | Description |
|---|---|---|---|---|
| Output | OpenGL - Automatic |  | `video_colorspace` | OpenGL output is preferred, very slow but more-compatible output modes are also available. Choices: RGB; OpenGL - Automatic; OpenGL - Force YV12; OpenGL - Force YUY2; OpenGL - Force RGB. |
| Video decoder priority | vlc ffmpeg |  | `video_decprio`<br>`ffmpeg>vlc`<br>`ffmpeg7` | Choose the priority of available video decoders. See "Show decoder information" for more detail. |
| Video output delay (ms) | 0 |  | `video_delayms` | Delay video output during playback by a small (and possibly negative) amount to allow best possible sychronization. |
| Display low-resolution audio peaks for video items | on |  | `video_colorspace` (1024) | Low-res peaks (less detail when zoomed in) can improve responsiveness. You can set peaks resolution per-item in video source properties. |
| Video window follows edits | on |  | `video_colorspace` (8) | The video window will sync to the specified seek point when moving/resizing audio items. |
| When moving audio items, seek video frame to | Mouse cursor position |  | `video_colorspace` | *Which part of the item is shown while it is moved.* Choices: Mouse cursor position; Start of audio item; Snap offset of audio item. |
| Auto-rotate videos and images with orientation tags on import | on |  | `video_colorspace` (256) | *Turns pictures the right way up when they are imported.* |
| Still image thumbnail display mode | Center/tile image |  | `labelitems2` | Thumbnail display mode for image files imported as items. Choices: No thumbnail; Center/tile image; Full height; Stretch image. |
| Still image default length (ms) | 1000 |  | `video_defimglen` | Length of newly imported image files, in milliseconds. Negative values set length in frames. |
| Use standard edit control for video code editor (for accessibility, lacks many features) | off |  | `video_colorspace` (2048) | Uses a standard OS editing control for the video code editor, useful for accessibility but otherwise lacks many useful editing features |

## Media > Import

| Setting | Default | Mine | Key (bit) | Description |
|---|---|---|---|---|
| When importing multiple media items | Always prompt |  | `insertmtrack` | When inserting multiple media items via action or drag and drop, the items can be added on separate tracks, or sequentially on a single track. Choices: Insert on separate tracks; Insert sequentially on a single track; Decide automatically (by looking at lengths); Always prompt. |
| Copy imported media to project media directory (can be overridden in project settings) | on |  | `copyimpmedia` (1) | If checked, copy imported media items to the project media path (if they are not already in the project path). |
| Also copy media when pasting items into project | off |  | `copyimpmedia` (16) | If configured to copy imported media, also copy media when pasting items from project to project. |
| Automatically name unnamed tracks | on |  | `copyimpmedia` (2) | If checked, name unnamed tracks after the media on media import. |
| Remove trailing numbers | off |  | `copyimpmedia` (4) | If auto-naming tracks on import, remove trailing numbers from track names. |
| Target top part of track to insert new track | off |  | `copyimpmedia` (8) | When dragging media items into REAPER, allow dragging to the top part of a track to insert a new track to receive the media. |
| Insert empty space when ripple is enabled | on |  | `copyimpmedia` (64) | When importing or pasting media with ripple editing enabled, existing media items that start earlier can be split, or unaffected. |
| Create folder tracks for imported directories | on |  |  | When importing directories into REAPER, create new folder tracks for each imported directory. |
| Recursively import from subdirectories | off |  |  | When importing files from directories, also recursively scan for files in subdirectories. |
| Media with embedded slice information: import files as | Always prompt |  | `reximport` | If you expect to continue to modify the project tempo, import as beat slices. If you want to immediately loop the file, import as a single item. Choices: Beat slices that dynamically adjust to tempo changes; A single loopable media item that adjusts to project tempo; A single loopable media item with transient markers; Ignore slice and embedded tempo information; Always prompt. |
| Slice tails | Preserve all slice tails |  | `reximport` | Each slice may contain tail audio that can play underneath later slices. These tails can be played, or chopped off on import. Choices: Preserve all slice tails; Chop all but the final slice tail; Chop only the final slice tail; Chop all slice tails. |
| Media with embedded tempo: importing in general | Prompt to stretch |  | `acidimport` | Imported media can be automatically stretched to the project tempo, depending on the media metadata and Media Explorer tempo-matching. Choices: Always stretch; Never stretch; Prompt to stretch. |
| Media with embedded tempo: from Media Explorer with tempo-match | Always stretch |  | `bpminfnimport` | Imported media can be automatically stretched to the project tempo, depending on the media metadata and Media Explorer tempo-matching. Choices: Always stretch; Prompt to stretch. |
| Media with estimated tempo: importing in general | Never stretch |  | `bpminfnimport` | Imported media can be automatically stretched to the project tempo, depending on the media metadata and Media Explorer tempo-matching. Choices: Never stretch; Prompt to stretch. |
| Media with estimated tempo: from Media Explorer with tempo-match | Prompt to stretch |  | `bpminfnimport` | Imported media can be automatically stretched to the project tempo, depending on the media metadata and Media Explorer tempo-matching. Choices: Always stretch; Never stretch; Prompt to stretch. |
| Prompt to adjust empty project to embedded media tempo | on |  | `bpmprojadj` (2) | When importing media with embedded tempo information into an empty project, the project tempo can be set from the media. |
| After adjusting tempo, set imported media to auto-stretch at tempo changes | off |  | `bpminfnimport` (4) | Media containing embedded tempo information can be set to automatically stretch when the media item crosses a project tempo change marker. |
| Warn about potential incorrect playback when importing raw PCM audio (.SD2 files, etc) | on |  | `errnowarn` (64) | Raw PCM files may be imported with best-guess audio parameters (sample rate, etc). When importing, explain how to fix incorrect parameters. |
