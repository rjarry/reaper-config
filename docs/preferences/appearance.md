# Preferences: Appearance

[Index](../README.md)

- [Appearance](#appearance)
- [Appearance > Ruler/Grid](#appearance--rulergrid)
- [Appearance > Media Items](#appearance--media-items)
- [Appearance > Media Item Buttons](#appearance--media-item-buttons)
- [Appearance > Peaks/Waveforms](#appearance--peakswaveforms)
- [Appearance > Fades/Crossfades](#appearance--fadescrossfades)
- [Appearance > Track Control Panels](#appearance--track-control-panels)
- [Appearance > Track Meters](#appearance--track-meters)
- [Appearance > Zoom/Scroll/Offset](#appearance--zoomscrolloffset)
- [Appearance > Envelope Colors](#appearance--envelope-colors)

## Appearance

| Setting | Default | Mine | Key (bit) | Description |
|---|---|---|---|---|
| Tooltip delay | 0 |  |  | The length of the mouse hover delay before tooltips appear. |
| Tooltips: UI elements | on |  | `tooltips` (2) | Enable tooltips on the UI elements. |
| Tooltips: items/envelopes | on |  | `tooltips` (1) | Enable tooltips when editing items or envelopes. |
| Tooltips: envs on hover | on |  | `tooltips` (4) | If tooltips are enabled for envelopes, show the tooltip when hovering the mouse over an envelope. |
| Peak and loudness value when mouse is over media item | off |  | `tooltips` (8) | Enable peak value and loudness (if peaks settings are configured to calculate loudness) tooltip when hovering the mouse over a media item. |
| Faster text rendering | on |  | `nativedrawtext_linux` (1) | Cache rendered font glyphs, which can improve drawing performance significantly vs FreeType. |
| Draw vertical text bottom-up | off |  | `textflags` (1) | When drawing vertical text in the theme (for example, track names or meter scale numbers), draw from bottom to top rather than top to bottom. |
| Frameless floating toolbar windows | off |  | `custommenu` | Floating toolbars, and the Toolbar Docker, can be displayed without a window frame, for a smaller appearance. |
| Don't scale toolbar buttons below 1:1 | on |  | `custommenu` | When changing the size of the toolbar or floating toolbar, don't allow buttons to be drawn smaller than the size of their underlying theme images. |
| Don't scale toolbar buttons above 1:1 | on |  | `custommenu` | When changing the size of the toolbar or floating toolbar, don't allow buttons to be drawn larger than the size of their underlying theme images. |
| Don't animate armed-action toolbar buttons | off |  | `custommenu` | Disable animations for armed toolbar buttons. Animations can be configured per-button in the toolbar context menu, under 'Customize toolbar'. |
| Don't animate any toolbar buttons | off |  | `custommenu` | Disable all toolbar animations. Animations can be configured per-button in the toolbar context menu, under 'Customize toolbar'. |
| Vertical space at bottom of track (pixels) | 4 |  | `trackitemgap` | Vertical pixel spacing below media items, above the following track. |
| Visual track spacer size (pixels) | 16 |  | `trackgapmax` | Pixel size of track spacer, applied to track control panels, mixer, and arrange view. |
| Limit TCP spacer height to lane size | on |  | `tcpalign` (8192) | Spacers in the TCP will shrink so that they are not larger than the following track panel's lane size. |
| Antialiased fades and envelopes | on |  | `envlanes` (8) | Draw smooth item fadein/fadeout curves and automation envelopes. No meaningful performance penalty. |
| Horizontal grid lines in automation lanes | on |  | `envlanes` (64) | Show horizontal grid lines in envelope lanes, height permitting. |
| Filled automation envelopes | on |  | `envlanes` (16) | Fill automation envelopes with color, for easier reading but a slight performance penalty. (Media item fade area curve fills use a theme setting.) |
| Filled envelopes when drawn over media | off |  | `envlanes` (32) | Fill automation envelopes with color when drawing envelopes over media, for easier reading but a slight performance penalty. |
| Envelope point size scaling | 1.0 |  | `env_pt_scale` | Adjust size of all envelope points - 1.0 is the default, 1.5 might be easier to see. |
| Scale non-selected points | 1.0 |  | `env_pt_scale2` | Adjust size of unselected envelope points (relative to selected points) |
| Highlight edit cursor over last selected track | on |  | `guidelines2` (8) | By default, the edit cursor will display a highlight over the last selected track, to indicate where pasted content will go. |
| Show guide lines when editing | on |  | `guidelines2` (4) | Draw guide lines at the edges of media items and envelope points while moving them. Partially-checked checkbox draws guides but no item move horizontal guides. |
| Solid edge on time selection highlight | off |  | `timeseledge` (1) | Draw solid lines at the edges of the time selection. In the theme, set the time selection fill mode alpha to zero for a minor performance improvement. |
| Solid edge on loop selection | off |  | `timeseledge` (2) | Draw solid lines through the arrange view at the edges of the loop selection, for a slight performance penalty. |
| Display vertical line at mouse position | off |  | `guidelines2` (16) | Draw a vertical line to indicate the mouse position in the arrange view. |
| Vertical line at mouse position: snap | Do not snap indicator line |  |  | Draw a vertical line to indicate the mouse position in the arrange view. Choices: Do not snap indicator line; Respect toolbar snap button; Ignore snap if shift key held; Ignore snap if control key held; Ignore snap if shift or control key held. |
| Play cursor width (pixels) | 2 |  | `playcursormode` | Width of play cursor in pixels. |
| Hide docker tabs when single window and smaller than (pixels) | 200 |  | `dock_mini_tab_size` | Set the minimum size in pixels where a single tab will be displayed in a docker. Below this size, a minimal handle will be displayed. |

## Appearance > Ruler/Grid

| Setting | Default | Mine | Key (bit) | Description |
|---|---|---|---|---|
| Ruler label spacing | 50 | **120** |  | Adjust how sparsely ruler labels are drawn. |
| Grid lines | Through items | **Under items** | `gridinbg` | Controls whether grid lines are drawn in front, in between the background and peaks, or behind items. Choices: Over items; Through items; Under items. |
| Dotted grid lines | on |  | `griddot` (1) | Draw grid lines in a dotted style. |
| Marker lines | Over items |  | `gridinbg2` | Controls whether marker lines are drawn in front of, in between the background and peaks, or behind items. Choices: Over items; Through items; Under items. |
| Show in arrange view: regions | on |  | `rulerlayout` | Region edges and markers appear as vertical lines in the arrange view by default. |
| Show in arrange view: markers | on |  | `rulerlayout` (1048576) | Region edges and markers appear as vertical lines in the arrange view by default. |
| Show in arrange view: time signature changes | on |  | `rulerlayout` (64) | Time signature changes appear as vertical lines in the arrange view by default. |
| Divide arrange view vertically when ruler displays time, frames, or samples | off |  | `vgrid` | Use color theme odd/even track colors to divide the arrange view vertically. |
| Shade every (seconds) | 0 |  |  | Use color theme odd/even track colors to divide the arrange view vertically. |
| Divide arrange view vertically when ruler displays beats | off |  | `vgrid` | Use color theme odd/even track colors to divide the arrange view vertically. |
| Shade every (measures) | 0 |  |  | Use color theme odd/even track colors to divide the arrange view vertically. |
| Reset grid labels and shading at the start of each region | off |  | `vgrid` | Grid label spacing and vertical shading can reset at the start of each region, or every X (zoom-dependent) measures. |
| Allow resizing ruler small enough to hide all markers or regions | off |  | `rulerlayout` (16384) | The ruler can be resized smaller or larger by dragging beneath the main toolbar. |
| Resize ruler when lane count changes | on |  | `rulerlayout` (65536) | When adding or removing ruler lanes, the ruler height can adjust to ensure all lanes are visible, or not. |
| Collapse ruler lanes when ruler is too small to display them | off | **on** | `rulerlayout` (32768) | When the ruler is too small to display all lanes, regions and markers can be displayed as if there are no lanes. |
| Hide region number if region is named | off |  | `rulerlayout` (256) | When regions are named, the region number can be displayed or hidden. |
| Hide marker number if marker is named | off |  | `rulerlayout` (131072) | When markers are named, the region number can be displayed or hidden. |
| Display region number/name when region edge is not visible | on |  | `rulerlayout` (512) | When the start of a region is offscreen left, the number and name can scroll offscreen as well, or stay onscreen. |
| Display regions with square edges | on |  | `rulerlayout` (262144) | Regions can be drawn with rounded or square edges in the ruler. Square edges are the default. |
| Display markers with square edges | off |  | `rulerlayout` (524288) | Markers can be drawn with rounded or square edges in the ruler. Rounded edges are the default. |

## Appearance > Media Items

| Setting | Default | Mine | Key (bit) | Description |
|---|---|---|---|---|
| Display media item take name | on |  | `labelitems2` (1) | Write the name of each media item at the top of the item. |
| Display media item pitch/playrate if set | on |  | `labelitems2` (4) | If a media item has any pitch or playrate adjustment, write the adjustment on the item. |
| Display media item gain if set | on |  | `labelitems2` (16) | If a media item has per-item or per-take gain adjustment, write the adjustment on the item. |
| Draw labels over solid background for easier reading | off |  | `peaksedges` (8) | Draw a solid colored background behind the media item label text, so it can be easily read. |
| Show labels for items when item edges are not visible | on |  | `labelitems2` (2) | Make sure media item labels are visible even if the start of the item (where the label would normally be shown) is offscreen. |
| Draw labels above the item | on | **off** | `labelitems2` (8) | Draw media item labels above the top of media items (for an info-strip appearance) rather than within the item. |
| Draw labels above the item: minimum height (pixels) | 28 |  | `itemlabel_minheight` | Draw media item labels above the top of media items (for an info-strip appearance) rather than within the item. |
| Hide labels when media item height is less than (pixels) | 28 |  | `itemlabel_hideheight` | Do not draw media item text labels when the height of the media item, or the specific take, is too small. |
| Item take rate/pitch | Normal labels |  | `itemicons` | "Normal labels": Draw full text labels for item pitch and playrate adjustments (when enabled). "Abbreviate": Draw abbreviated text labels for item pitch and playrate adjustments (when enabled). "Numbers only": Draw no text labels, just numbers, for item pitch and playrate adjustments (when enabled). Choices: Normal labels; Abbreviate; Numbers only. |
| Automatically color any recording pass that adds takes or lanes | on |  | `tinttcp` (512) | When recording, automatically apply the same random color to all takes created in the same recording pass, or all media items in the same fixed lane. |
| Automatically color any media items that share pooled MIDI events | on |  | `tinttcp` (1024) | Automatically apply the same random color to all MIDI media items that share the same pooled MIDI source data, as they are created. |
| Faster/less precise item background display (requires theme reload) | on |  | `tinttcp` (4096) | Draw item backgrounds less precisely when updating the arrange view, can improve performance significantly with some themes. |
| Draw selection indicator on items | on |  | `labelitems2` (1024) | Draw a themed indicator on selected media items. The default indicator is a small dot. |
| Maximum stretch marker handle size (pixels) | 6 |  | `smmaxsz` | Limit take/transient handle width to a minimum of a DPI-adjusted pixel size (6 default), or a percentage of take height (12% default). |
| Maximum stretch marker handle size (% of take height) | 12 |  | `smmaxsz_pct` | Limit take/transient handle width to a minimum of a DPI-adjusted pixel size (6 default), or a percentage of take height (12% default). |

## Appearance > Media Item Buttons

| Setting | Default | Mine | Key (bit) | Description |
|---|---|---|---|---|
| Locked | on | **off** | `itemicons` (1) | Display a lock button when items are locked. |
| Muted | on | **off** | `itemicons` (16) | Display a mute button when items are muted. |
| Per-take FX | on | **off** | `itemicons` (4) | Display an FX button when items have per-take FX. |
| Automation envelopes | on |  | `itemicons` (262144) | Display an envelopes button when items have per-take automation envelopes. |
| Notes | on | **off** | `itemicons` (64) | Display a notes button when an item has text or image notes attached. |
| Not locked | off |  | `itemicons` (2) | Display an unlit lock button when items are not locked. |
| Not muted | on | **off** | `itemicons` (32) | Display an unlit mute button when items are not muted. |
| No FX | on | **off** | `itemicons` (8) | Display an unlit FX button when items have no per-take FX. |
| No active envelopes | off |  | `itemicons` (524288) | Display an unlit envelopes button when items have no active per-take automation envelopes. |
| No notes | off |  | `itemicons` (128) | Display an unlit notes button when an item has no text or image notes attached. |
| Item Properties | off |  | `itemicons` (2048) | Display a properties button (which opens the Item Properties dialog) for all media items. The button will light if the item is resampled. |
| Grouped | on | **off** | `itemicons` (256) | Display a group button when an item is grouped with other items (the button will light when an item in the group is selected). |
| Item Properties if resampled media | on |  | `itemicons` (4096) | Display a properties button (which opens the Item Properties dialog) for resampled media items only. |
| Pooled MIDI/ARA | on |  | `itemicons` (8192) | Display a pool button when an item's active take shares pooled MIDI source data with other media items. |
| Item Properties if phase inverted | off |  | `itemicons` (2097152) | Display a properties button (which opens the Item Properties dialog) for phase inverted media items only. |
| Volume knob | on | **off** | `itemicons` | Media items can have a volume handle with with +0dB being the top or the center of the item, or a volume knob, or both. |
| Item timebase | off |  | `itemicons` (4194304) | Display a button to indicate the effective media item timebase. Timebase can be set in project settings, per-track, or in media item properties. |
| Item timebase if overridden for the track or media item | off |  | `itemicons` (8388608) | Display a button to indicate the effective media item timebase. Timebase can be set in project settings, per-track, or in media item properties. |
| Hide buttons when take height is less than (pixels) | 36 |  | `itemicons_minheight` | When labels are drawn within the media item rather than above, hide media item buttons (except lock button) when the media item is too small. |
| Item volume handle | No handle | **+0dB is top of item** | `itemicons` | Media items can have a volume handle with with +0dB being the top or the center of the item, or a volume knob, or both. Choices: +0dB is top of item; +0dB is center of item; No handle. |

## Appearance > Peaks/Waveforms

| Setting | Default | Mine | Key (bit) | Description |
|---|---|---|---|---|
| Display peaks | on |  | `showpeaks` (1) | Draw peaks (graphical representation of audio loudness and MIDI notes) for media items. |
| Display while recording | on |  | `showpeaks` (2) | Draw approximate peaks for media items that are currently being recorded. |
| Minimum height (pixels) | 8 |  | `peaks_minheight` | Hide media item peaks display when the media item height is less than this threshold. |
| Only display peaks for selected tracks | off |  | `showpeaks` (4) | Only draw peaks for selected media items. |
| Only display peaks for tracks and items that are soloed or not muted | off |  | `showpeaks` (8) | Only draw peaks for tracks and items that are soloed or not muted (only for audio and MIDI that will be heard during playback). |
| Sample view | Dots and lines |  | `sampleedges` | The method used to draw the most zoomed-in audio view (when the exact location of each sample is drawn). Choices: Dots and lines; Filled samples; Outlined samples; Stepped samples; Smooth; Sinc smoothed; Dots and sinc. |
| Highlight sample edits even when zoomed out | off |  | `peaksedges` (256) | Highlight peak areas where sample edits exist, even when zoomed out too far to see individual samples. |
| Draw waveform zero-lines above peaks/waveforms | off |  | `peaksedges` (128) | Draw the zero line overlaid on the audio peaks (otherwise the zero line is hidden behind the audio). |
| Fill waveforms to zero line | off |  | `peaksedges` (2048) | *Fills the waveform to its center line when zoomed in.* |
| Scale peaks by pre-fx volume/pan and per-take envelopes | on |  | `peaksedges` (512) | Adjust audio peak drawing to reflect any track or take envelope that will affect the audio item before FX are applied. |
| Draw faint peaks in folder tracks | on |  | `showpeaks` (16) | Draw faint audio peaks/waveforms and MIDI notes in folder tracks, to represent the contents of the child tracks. |
| Draw faint peaks in automation envelope lanes | on |  | `envlanes` (4) | Draw faint audio peaks/waveforms and MIDI notes in envelope lanes, for easier timing adjustment. |
| Display MIDI CC lanes in arrange view | Multiple lanes when space permits (default) |  | `peaksedges` | Choose how many of the CC/channel pressure/pitch lanes that are visible in the MIDI editor to display in the arrange view. Choices: Do not display CC data; Only the first lane visible in the MIDI editor; One lane combining all CC data; Multiple lanes when space permits (default). |
| Display MIDI: program names | on |  | `midipeaks` (1) | MIDI program names and text events can be displayed or hidden in the arrange view. |
| Display MIDI: text events | off |  | `midipeaks` (2) | MIDI program names and text events can be displayed or hidden in the arrange view. |
| Display high-resolution spectrogram when zoomed-in and spectrogram view | off |  | `showpeaks` (1048576) | Enable high-resolution spectrogram view when in spectrogram mode, if the item is sufficiently zoomed-in. |
| High-resolution spectrogram: maximum view width (seconds) | 20 |  | `hiresspec_maxl` | Maximum arrange view width (in seconds) where high-resolution spectrogram will be used. When zoomed out to viewing more than about 20 seconds, calculating high-resolution spectrogram can be very slow. |
| High-resolution spectrogram: minimum item height (%) | 25 |  | `hiresspec_minh` | Minimum item height, as a percentage of the total arrange view height, where high-resolution spectrogram will be used, if enabled. |
| Antialiased peak and waveform drawing | on |  |  | Draw smooth audio peaks and waveforms. Color theme may override this preference. |
| Draw edges on peaks | on |  |  | Draw a colored edge (defined in the color theme) around media item peaks. Color theme may override this preference. |
| Draw edges on waveforms | on |  |  | Draw a colored edge (defined in the color theme) around media item waveforms. Color theme may override this preference. |
| Draw edges on MIDI events | on |  |  | Draw a colored edge (defined in the color theme) around MIDI notes in media items. Color theme may override this preference. |
| Tint waveform peaks to: track color | on |  |  | Tint media item waveform peaks by the custom track color, if any. Color theme may override this preference. |
| Tint waveform peaks to: item color | on |  |  | Tint media item waveform peaks by the custom item color, if any. This overrides a custom track color. Color theme may override this preference. |
| Tint waveform peaks to: take color | on |  |  | Tint media item waveform peaks by the custom take color, if any. This overrides a custom track or item color. Color theme may override this preference. |
| Tint item background to: track color | on |  |  | Tint media item backgrounds by the custom track color, if any. Color theme may override this preference. |
| Tint item background to: item color | on |  |  | Tint media item backgrounds by the custom item color, if any. This overrides a custom track color. Color theme may override this preference. |
| Tint item background to: take color | on |  |  | Tint media item backgrounds by the custom take color, if any. This overrides a custom track or item color. Color theme may override this preference. |
| Tint strength for selected media item background (0-4) | 2 |  |  | How much custom color to blend into the selected media item background. Zero means do not use the custom color. Color theme may override this preference. |
| Tint strength, unselected (0-4) | 2 |  |  | How much custom color to blend into the unselected media item background. Zero means do not use the custom color. Color theme may override this preference. |

## Appearance > Fades/Crossfades

| Setting | Default | Mine | Key (bit) | Description |
|---|---|---|---|---|
| Prevent editing fades when item is less than (pixels wide) | 28 |  | `itemfade_minwidth` | Prevent accidentally editing media item fade-in/out when the media item is small. |
| Prevent editing fades when item is less than (pixels tall) | 8 |  | `itemfade_minheight` | Prevent accidentally editing media item fade-in/out when the media item is small. |
| Allow mouse to target: fade-in/out curve | on |  | `relativeedges` (1024) | Allow the mouse to target the fade curve itself. The top edge of the fade start/end line (where the fade handle is drawn) can always be targeted. |
| Allow mouse to target: fade start/end line | on |  | `relativeedges` (2048) | Allow the mouse to target the fade start/end line. The top edge of the fade start/end line (where the fade handle is drawn) can always be targeted. |
| S-curve for all fade shapes via bottom half of curve | off |  | `relativeedges` (131072) | Allow the mouse to target the bottom half of the fade curve to edit S-curvature for all fade shapes, when mouse modifier set to "adjust fade curve". |
| Show fade-in/out handle | never |  | `itemicons` | Edit the media item fade-in/out by grabbing a triangle in the corner of the media item. Choices: always; never; when fade is less than:. |
| Show fade-in/out handle when fade is less than (pixels wide) | 4 |  |  | Edit the media item fade-in/out by grabbing a triangle in the corner of the media item. |
| Show crossfade handle | when media items are not aligned vertically |  | `itemicons` | Edit overlapping media item fades (crossfades) by grabbing a diamond at the intersection of the fade curves. Choices: always; when media items are not aligned vertically. |
| Show S-curve handle for all fade shapes | off |  | `itemicons` (33554432) | Edit media item fade S-curvature by grabbing a diamond displayed on the bottom half of the fade curve. |
| Show fade curve handle | on |  | `itemicons` (16777216) | Edit media item fade curvature by grabbing a diamond displayed on the upper half of the fade curve. |
| Hide fade curve handles when fade is less than (pixels wide) | 64 |  | `itemfadecurve_minwidth` | Hide fade curve handles when the fade (not the item) is small to prevent accidentally grabbing them with the mouse. |
| Hide fade curve handles when fade is less than (pixels tall) | 64 |  | `itemfadecurve_minheight` | Hide fade curve handles when the fade (not the item) is small to prevent accidentally grabbing them with the mouse. |
| When editing crossfades with the mouse, use crossfade editor theme colors | off |  | `relativeedges` (4096) | Crossfades are drawn with custom theme colors when using the crossfade editor. These colors can be used when editing crossfades with the mouse. |
| In arrange view, apply crossfade editor theme colors to crossfaded area only | off |  | `relativeedges` (32768) | When using the crossfade editor, display the item in the arrange view using custom theme colors for the entire item, or just the crossfaded area. |

## Appearance > Track Control Panels

| Setting | Default | Mine | Key (bit) | Description |
|---|---|---|---|---|
| Set track label background to custom track colors | on |  |  | If a track has a custom color set, set the background color of the track label field to be the track color. Color theme may override this preference. |
| Tint track panel backgrounds | off |  |  | If a track has a custom color set, tint the track's panel backgrounds to the custom color. Color theme may override this preference. |
| Align TCP controls when track icons or fixed item lanes are used | on |  | `tcpalign` (1) | When using track icons or fixed item lanes, align track controls on all tracks, which uses extra space but provides a cleaner appearance. |
| Track grouping indicators | Ribbons |  | `groupdispmode` | "Ribbons": When track controls are grouped (View -> Track Grouping Matrix), draw a matching colored ribbon across the corner of all grouped controls. "Lines on edge": When track controls are grouped (View -> Track Grouping Matrix), draw a matching colored line at the bottom edge of all grouped controls. "None": When track controls are grouped (View -> Track Grouping Matrix), don't draw any indication of which controls are grouped. Choices: Ribbons; Lines on edge; None. |
| Folder collapse button cycles track heights | Normal, small, collapsed | **Normal, hidden** | `tcpalign` | Tracks in a folder can be normal-sized, small, or collapsed. Collapsed tracks can be displayed as tiny, or not displayed at all. Choices: Normal, small, collapsed; Normal, small, hidden; Normal, collapsed; Normal, hidden. |
| Fixed lane collapse button changes display | Big/small lanes |  | `tcpalign` | The lane display button on fixed lane tracks controls whether lanes are big or small, and whether all lanes are displayed or only one lane at a time. Choices: Big/small lanes; One/many lanes. |
| Volume fader range: minimum (dB) | -72 |  |  | Decibels of attenuation applied when the volume fader is at the left/bottom. |
| Volume fader range: maximum (dB) | +12 |  | `slidermaxv` | Decibels of gain (attenuation if negative) applied when the volume fader is at the right/top. |
| Volume fader shape | Default |  | `slidershex` | Sensitivity of volume faders at the bottom and top. 1 is linear, lower gives more sensitivity at the bottom, higher gives more sensitivity at the top. Choices: Default; Linear dB (1.0); REAPER v3 (scale=2.3); Max precision at +0 dB (4.0). |
| Pan fader unit display | 100%L .. 100%R |  | `pandispmode` | Display pan values in percentage or decibels. Choices: 100%L .. 100%R; -90dB .. +90dB. |

## Appearance > Track Meters

| Setting | Default | Mine | Key (bit) | Description |
|---|---|---|---|---|
| Meter update frequency (Hz) | 30 |  | `vuupdfreq` | The refresh rate of the meters. The higher the rate, the faster the meters will redraw. |
| Meter minimum value (dB) | -62 |  | `vuminvol` | The minimum value of the meters in dB. |
| Meter decay (dB/sec) | 120 | **40** | `vudecay` | The decay rate of the meters. The higher the value, the faster the meters will decay and fall back to -inf. |
| Meter maximum value (dB) | 6 |  | `vumaxvol` | The maximum value of the meters in dB. |
| Scale gain reduction from plug-ins by | 2 |  | `grvuscale` | Right-click the track meter to enable displaying total gain reduction for any plugins that support reporting this value to the host. |
| Show track input when rec-armed | on |  | `nometers` (2) | Show the name of the active recording source on the track VU meters when the track is record-armed. |
| Make obvious that track input is clickable | on |  | `nometers` (4) | Draw a dropdown box graphic around the recording source name (when shown on track VU meters) to make it clear that the source can be changed there. |
| Show MIDI velocity on track meter | on |  | `midivu` (1) | When a track has MIDI input, show the MIDI note velocity as a thin line at the bottom of the track VU meters. |
| Show MIDI output activity on track meter | on |  | `midivu` (2) | When a track has MIDI output, show the activity on the track VU meters, as a thin line for note velocity and a small square for other activity. |
| Sticky clip indicators | on |  | `vuclipstick` (1) | Make the clip indicator stay on when clipping occurs (enabled by default). Click the red clipping indicator to clear it. |
| Reset meter peak indicators on play/seek | off |  | `resetvuplay` (1) | Automatically clear the VU meter peak indicators each time the transport is put into play, or playback is seeked to a new location. |
| Track meters display pre-fader levels | off |  | `nometers` (1024) | Display pre-fader levels on track VU meters (normally post-fader levels are displayed on track meters) |

## Appearance > Zoom/Scroll/Offset

| Setting | Default | Mine | Key (bit) | Description |
|---|---|---|---|---|
| Vertical zoom center | Track at view center (default) | **Track under mouse** | `vzoommode` | Where to center when zooming vertically. Choices: Track at view center (default); Top of view; Last selected track; Track under mouse. |
| Maximum vertical zoom (% of view height) | 100 |  | `maxvzoom` | Maximum vertical zoom. If greater than 100%, tracks may be taller than the visible arrange view height. |
| Envelope lane vertical zoom (% of track height) | 50 |  | `envvzoomscale` | When zooming vertically, envelope lane height is set to a percentage of the track height. 0% means vertical zoom does not affect envelope lanes. |
| Horizontal zoom center | Edit cursor or play cursor (default) | **Mouse cursor** | `zoommode` | Where to center when zooming horizontally. Choices: Edit cursor or play cursor (default); Edit cursor; Center of view; Mouse cursor; Edit cursor or play cursor, preserve position; Edit cursor, preserve position. |
| Limit horizontal zoom/scroll to project start | on |  | `vscrollflag` (4) | By default, horizontal zoom/scroll is limited to the start of the project, preventing the display of negative dead space. |
| Vertical scroll step: unit | % of track height |  | `vscrollflag` | When scrolling or auto-scrolling vertically, the maximum step size can be customized for a slower or faster scroll. Choices: % of track height; % of arrange view height. |
| Vertical scroll step (% of track height) | 50 |  | `vscrollstep` | When scrolling or auto-scrolling vertically, the maximum step size can be customized for a slower or faster scroll. |
| Vertical scroll step (% of arrange view height) | 10 |  | `vscrollstep2` | When scrolling or auto-scrolling vertically, the maximum step size can be customized for a slower or faster scroll. |
| Disable mousewheel vertical zoom for tracks that are pinned in arrange view | on |  | `vscrollflag` (2) | Enable or disable vertical zoom for tracks that are pinned in the arrange view. |
| Overlapping media items: offset (% of item height) | 100 |  | `itemoverlap_offspct` | When offsetting overlapping media items vertically, offset by this amount. Can be greater than 100. |
| Overlapping media items: draw as opaque | off |  | `itemoverlap_offspct` (256) | When offsetting overlapping media items vertically, draw overlapping items as opaque. |
| Arrange overlapping media items in the order they were created | off |  | `itemoverlap_offspct` (512) | When offsetting overlapping media items vertically, display earlier-created items above later-created items. |

## Appearance > Envelope Colors

List of envelope names with a color of your choice, instead of the one of the theme. Empty by default and in my configuration.
