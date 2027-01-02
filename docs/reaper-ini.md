# Variables of reaper.ini

[Index](README.md)

All the variables of the configuration that REAPER gives to extensions, and the keys of `reaper.ini` found by changing each control. Many hold several options, one for each bit. The description names the controls that write them. Internal variables and the ones that only keep the last project or window positions are left out.

| Variable | Default | Mine | Description |
|---|---|---|---|
| `acidimport` | 2 |  | Controls: Media > Import: Media with embedded tempo: importing in general. |
| `actionmenu` | 1 |  | Number of recent actions listed in the Actions menu, and related options. |
| `adjreclat` | 1 |  | Controls: Audio > Recording: Use audio driver reported latency. |
| `adjrecmanlat` | 0 |  | Controls: Audio > Recording: Output manual offset (samples). |
| `adjrecmanlatin` | 0 |  | Controls: Audio > Recording: Input manual offset (samples). |
| `allstereopairs` | 1 |  | Controls: Audio: Show non-standard stereo channel pairs (i.e. Input 2/Input 3 etc). |
| `alsa_indev` | not read |  | ALSA input device. |
| `alsa_outdev` | not read |  | ALSA output device. |
| `alsa_rtprio` | not read |  | Real-time priority with ALSA. |
| `altpeaks` | 4 | **1** | Controls: General > Paths: Store all peak caches (.reapeaks) in alternate path; Media > Peaks Generation: Put new peak files in peaks/ subfolder relative to media; Media > Peaks Generation: Store peak caches in alternate path if unable to write to media file directory. |
| `altpeaksopathlist` | see control |  | Use alternate peak cache path for the following paths. Controls: General > Paths: Use alternate peak cache path for the following paths. |
| `altpeakspath` | (empty) | **`~/.cache/reaper/peaks`** | Controls: General > Paths: Alternate peak cache path. |
| `alwaysallowkb` | 0 |  | Allow keyboard commands even when mouse-editing (Advanced UI/system tweaks). |
| `aot` | 0 |  | Main window always on top. |
| `applyfxtail` | 1000 |  | Controls: Media: Tail length when using Apply FX to items (ms). |
| `ara` | 0 |  | Controls: Plug-ins > ARA: Enable ARA for plug-ins that support it (requires restarting REAPER); Plug-ins > ARA: Pool ARA edits for all copies of the same source media by default. |
| `areasel` | 0 |  | Controls: Editing Behavior: Clear existing media item/envelope selection when creating razor edit area; Editing Behavior: Stretching razor edit area adds stretch markers to audio items. |
| `audiocloseinactive_linux` | 0 |  | Controls: General: Prevent OS screensaver/screen blanking when audio is active or when rendering; Audio: Close audio device when stopped and application is inactive; Audio: Close audio device when inactive and ReWire devices are open; Control/OSC/web: Close control surface devices when stopped and not active application; Control/OSC/web: Close control surface devices when rendering. |
| `audioclosestop` | 0 |  | Controls: Audio: Close audio device when stopped and active (less responsive). |
| `audioprshift` (project) | 0 |  | Pitch shift quality option of the project. Not documented. |
| `audiothreadpr` | -1 |  | Priority of the audio device thread, -1 is automatic. |
| `autoclosetrackwnds` | 1 |  | Closes the windows of a track when it is deleted. |
| `automute` | 2 |  | Controls: Audio > Mute/Solo: Automatic mute. |
| `automuteflags` | 0 |  | Controls: Audio > Mute/Solo: Reset on playback start. |
| `automuteval` | 8 |  | Controls: Audio > Mute/Solo: Automatic mute: level (dB). |
| `autonbworkerthreads` | 1 |  | Controls: Audio > Buffering: Auto-detect the number of needed audio processing threads. |
| `autoreturntime` | 0.1 |  | Controls: Editing Behavior > Automation: Automation recording return speed (ms). |
| `autoreturntime_action` | 0.1 |  | Controls: Editing Behavior > Automation: Action transition time (ms). |
| `autosavebackuplimit` | 50 |  | Number of backups kept (Project > Backups). |
| `autosavebackuplimit2` | 50 |  | Number of copies kept in the additional folder (Project > Backups). |
| `autosavedir` | see control | **`~/.local/state/REAPER/autosave`** | Additional folder for automatic saves. Controls: Project > Backups: Additional auto-save directory. |
| `autosavedir_unsaved` | see control |  | Folder of automatic saves of projects without name. Controls: Project > Backups: Auto-save path for unsaved projects. |
| `autosaveint` | 15 | **5** | Minutes between two automatic saves (Project > Backups). |
| `autosavemode` | 0 |  | When automatic saves are allowed: 0 not recording, 1 stopped, 2 any time. |
| `autoxfade` (project) | 129 | **131** | Bits: 1 auto-crossfade, 2 trim content behind items. 128 is set by default. |
| `bigwndframes` | 0 |  | Style of window frames. |
| `bpminfnimport` | 32 |  | Controls: Media > Import: Media with embedded tempo: from Media Explorer with tempo-match; Media > Import: Media with estimated tempo: importing in general; Media > Import: Media with estimated tempo: from Media Explorer with tempo-match; Media > Import: After adjusting tempo, set imported media to auto-stretch at tempo changes. |
| `bpmprojadj` | 2 |  | Controls: Media > Import: Prompt to adjust empty project to embedded media tempo. |
| `ccresettab` | see control |  | CC reset overrides. Controls: Audio > Playback: CC reset overrides. |
| `clap_path_linux-x86_64` | see control |  | Controls: Plug-ins > LV2/CLAP: CLAP plug-in paths. |
| `copyimpmedia` | 1 |  | Controls: Media > Import: Copy imported media to project media directory (can be overridden in project settings); Media > Import: Also copy media when pasting items into project; Media > Import: Automatically name unnamed tracks; Media > Import: Remove trailing numbers; Media > Import: Target top part of track to insert new track; Media > Import: Insert empty space when ripple is enabled. |
| `csurfrate` | 15 |  | Controls: Control/OSC/web: Control surface display update frequency (Hz). |
| `ctrlcopyitem` | 1 |  | Old option: copy items with Ctrl. Replaced by the mouse modifiers. |
| `cueitems` | 1 |  | Whether cues of WAV files are shown on items. |
| `customfadecurve` | 0 |  | Curvature of the custom fade-in shape. |
| `customfadecurve2` | 0 |  | Curvature of the custom fade-out shape. |
| `customfadecurveshape` | -1 |  | Shape of the custom fade when it is a curve. |
| `customfadeshape` | 1 |  | Shape of the custom fade. |
| `custommenu` | see control |  | Controls: Appearance: Frameless floating toolbar windows; Appearance: Don't scale toolbar buttons below 1:1; Appearance: Don't scale toolbar buttons above 1:1; Appearance: Don't animate armed-action toolbar buttons; Appearance: Don't animate any toolbar buttons. |
| `customxfadecurve` | 0 |  | Curvature of the custom crossfade, first side. |
| `customxfadecurve2` | 0 |  | Curvature of the custom crossfade, second side. |
| `customxfadecurveshape` | -1 |  | Shape of the custom crossfade when it is a curve. |
| `customxfadeshape` | 7 |  | Shape of the custom crossfade. |
| `def_fx_filtgen` | see control |  | Controls: Plug-ins: Only show FX matching filter string. |
| `defautomode` | 0 |  | Controls: Project > Track/Send Defaults: Automation mode; Project > Track/Send Defaults: Arm new envelopes. |
| `defenvs` | 0 |  | Controls: Project > Track/Send Defaults: Visible envelopes: Volume; Project > Track/Send Defaults: Visible envelopes: Pan; Project > Track/Send Defaults: Visible envelopes: Volume (pre-FX); Project > Track/Send Defaults: Visible envelopes: Pan (pre-FX); Project > Track/Send Defaults: Visible envelopes: Mute; Project > Track/Send Defaults: Envelope point shape. |
| `deffadecurve` | 0 |  | Curvature of default fades-in. |
| `deffadecurve2` | 0 |  | Curvature of default fades-out. |
| `deffadecurveshape` | -1 |  | Shape of default fades when it is a curve. |
| `deffadelen` | 0.01 |  | Controls: Project > Item Fade Defaults: Default fade-in/fade-out. |
| `deffadeshape` | 1 |  | Shape of default fades (Project > Item Fade Defaults). |
| `defhwvol` | 1 |  | Controls: Project > Track/Send Defaults: Hardware output gain (dB). |
| `defpitchcfg` (project) | 589824 |  | Default pitch shift mode and its parameter (Project settings). |
| `defrecpath` | see control | **`$XDG_DOCUMENTS_DIR/REAPER`** | Default recording path of projects that are not saved. Controls: General > Paths: Default recording path. |
| `defrenderpath` | (empty) |  | Default render path. Controls: General > Paths: Default render path. |
| `defsavepath` | (empty) | **`$SONGS`** | Default path to save new projects. Controls: General > Paths: Default path to save new projects. |
| `defsendflag` | 0 |  | Controls: Project > Track/Send Defaults: Send/hardware output mode; Project > Track/Send Defaults: Sends send MIDI by default; Project > Track/Send Defaults: Sends send audio by default. |
| `defsendvol` | 1 |  | Controls: Project > Track/Send Defaults: Send gain (dB). |
| `defsplitxfadelen` | 0.01 |  | Controls: Project > Item Fade Defaults: Default crossfade. |
| `defstretchmode` (project) | 0 |  | Default stretch marker mode (Project settings). |
| `deftrackrecflags` | 256 | **1026** | Recording of new tracks. Bits: 1 armed, 2 armed when selected, the others are the record and monitoring modes. Controls: Project > Track/Send Defaults: Record arm. |
| `deftrackrecinput` | 0 |  | Input of new tracks (Project > Track/Send Defaults). |
| `deftrackvol` | 1 |  | Controls: Project > Track/Send Defaults: Track volume fader gain (dB). |
| `defvzoom` | 6 |  | Controls: Project > Track/Send Defaults: Track height in new projects. |
| `defxfadecurve` | 0 |  | Curvature of default crossfades, first side. |
| `defxfadecurve2` | 0 |  | Curvature of default crossfades, second side. |
| `defxfadecurveshape` | -1 |  | Shape of default crossfades when it is a curve. |
| `defxfadeshape` | 7 |  | Shape of default crossfades (Project > Item Fade Defaults). |
| `disabledxscan` | 1 |  | Does not scan DirectX plug-ins (Windows only). |
| `disk_peaks_mmapkb` | 0 |  | Memory-map peak files smaller than, in KB. |
| `disk_peaks_ramkb` | 16 |  | Fully-buffer peak files smaller than, in KB. |
| `disk_rdblksex` | 3 |  | Number of read buffers. |
| `disk_rdmodeexmac` | 1 |  | Preferred disk read mode. |
| `disk_rdsize_l` | 16384 |  | Size of read buffers, in bytes. |
| `disk_wrblks` | 8 |  | Number of write buffers. |
| `disk_wrblks2` | 128 |  | Maximum number of write buffers. |
| `disk_wrmode` | 2 |  | Preferred disk write mode. |
| `disk_wrsize` | 65536 |  | Size of write buffers, in bytes. |
| `diskcheck` | 1 |  | Controls: Audio > Recording: Check free disk space on record start; Audio > Recording: Show free disk space in menu bar; Audio > Recording: Show primary recording path in menu bar. |
| `diskcheckmb` | 1024 |  | Controls: Audio > Recording: Warn if less than (MB). |
| `dock_mini_tab_size` | 200 |  | Controls: Appearance: Hide docker tabs when single window and smaller than (pixels). |
| `dockheight` | not read |  | Height of the bottom docker, in pixels. |
| `dockheight_l` | not read | **250** | Width of the left docker, in pixels. |
| `dockheight_t` | not read | **60** | Height of the top docker, in pixels. |
| `dockposflags` | not read |  | Which dockers take the corners of the window. |
| `edit_flags` | 0 |  | Controls: Plug-ins > ReaScript: Double-clicking a function name jumps to function definition (control toggles). |
| `edit_fontsize` | 14 |  | Text size of the script and JSFX editor. |
| `edit_sug` | 50 |  | Controls: Plug-ins > ReaScript: Maximum visible autocomplete suggestions. |
| `env_autoadd` | 1 |  | Controls: Editing Behavior > Automation: Automatically add envelopes in automation write modes; Editing Behavior > Automation: Allow for mute; Editing Behavior > Automation: Hidden envelopes: display read automation feedback; Editing Behavior > Automation: Hidden envelopes: allow writing automation; Editing Behavior > Automation: Automatically remove envelopes when hiding and only containing a single point. |
| `env_deffoc` | 0 |  | Controls: Editing Behavior > Envelope Display: When adding envelopes or setting visible, set the focus to the envelope. |
| `env_ol_minh` | -41 |  | Controls: Editing Behavior > Envelope Display: When drawn over media, overlap envelopes if small; Editing Behavior > Envelope Display: Overlap envelopes if each is less than (pixels high). |
| `env_options` | 0 |  | Controls: Editing Behavior > Automation: If both pre-fx and post-fx envelopes armed, target; Editing Behavior > Automation: Reset latch state when looping; Editing Behavior > Automation: Do not automatically reset latches when in latch/write modes; Editing Behavior > Automation: Unselect all track envelope points on arrange view click; Editing Behavior > Automation: Unselect all take envelope points on arrange view click; Editing Behavior > Automation: Unselect all take envelope points on that item click. |
| `env_pt_scale` | 1 |  | Controls: Appearance: Envelope point size scaling. |
| `env_pt_scale2` | 1 |  | Controls: Appearance: Scale non-selected points. |
| `env_reduce` | 1031 |  | Controls: Editing Behavior > Envelope Display: Prevent mouse edits of single envelope points from moving past other envelope points; Editing Behavior > Envelope Display: Moving envelope points through other envelope points deletes the other points; Editing Behavior > Envelope Display: Automatically add edge points when editing: media items; Editing Behavior > Envelope Display: Automatically add edge points when editing: multiple points; Editing Behavior > Envelope Display: Automatically add edge points when: ripple editing or inserting time; Editing Behavior > Envelope Display: Use relative mouse edits for: fader-scaled volume envelopes; Editing Behavior > Envelope Display: Use relative mouse edits for: other envelopes; Editing Behavior > Automation: Reduce envelope point data when recording or drawing automation; Editing Behavior > Automation: When recording automation and stopped; Editing Behavior > Automation: When recording automation in playback. |
| `envclicksegmode` | 1 |  | Controls: Editing Behavior > Envelope Display: Envelope point selection follows time selection for the active envelope; Editing Behavior > Envelope Display: First click on unselected envelope can insert a point (depends on mouse modifier settings); Editing Behavior > Envelope Display: Automatically show affected envelopes when moving media items across tracks. |
| `envfadesz10` (project) | 40 |  | Smooth abrupt envelope changes, in tenths of milliseconds (Project settings). |
| `envlanes` | 23 |  | Controls: Appearance: Antialiased fades and envelopes; Appearance: Horizontal grid lines in automation lanes; Appearance: Filled automation envelopes; Appearance: Filled envelopes when drawn over media; Appearance > Peaks/Waveforms: Draw faint peaks in automation envelope lanes; Editing Behavior > Envelope Display: Show new envelopes in separate envelope lanes; Editing Behavior > Envelope Display: Changing envelope in lane. |
| `envmgropts` | 0 |  | Options of the envelope manager. |
| `envtranstime` | see control |  | Controls: Editing Behavior > Envelope Display: Transition time for automatic edge points (ms). |
| `envtrimadjmode` | 0 |  | Controls: Editing Behavior > Automation: When adding volume/pan envelopes, apply trim to envelope and reset trim. |
| `envvzoomscale` | 0.5 |  | Controls: Appearance > Zoom/Scroll/Offset: Envelope lane vertical zoom (% of track height). |
| `envwritepasschg` | 3 |  | Controls: Editing Behavior > Automation: After recording automation in write mode, on repeat/seek/stop. |
| `errnowarn` | 4 | **12** | Bits of warnings that are turned off (8: no track armed). Some bits are inverted. Controls: Project > Track/Send Defaults: Warn when changing volume envelope scaling will change envelope sound; Audio: Warn when unable to open audio devices; Audio: Warn when unable to open MIDI devices; Audio: Warn when enabled MIDI devices are not present; Audio: Stop processing audio while warning of failed disk writes/disk full; Audio > Recording: Prevent recording from starting when no tracks armed; Media > Import: Warn about potential incorrect playback when importing raw PCM audio (.SD2 files, etc); Control/OSC/web: Warn when errors opening surface MIDI devices. |
| `feedbackmode` (project) | 0 |  | Allow feedback in routing (Project settings). |
| `ffmpeg7` | see control |  | Controls: Media > Video: Video decoder priority. |
| `ffmpeg>vlc` | see control |  | Controls: Media > Video: Video decoder priority. |
| `fontscaling` | 0 | **1.05** | Font size adjustment for theme/arrange/ruler (Advanced UI/system tweaks). 0 is the same as 1. |
| `fxdenorm` | 1 |  | Controls: Plug-ins > Compatibility: Reduce denormalization from plug-ins (recommended). |
| `fxenvinterp` | 0 |  | Controls: Plug-ins > Compatibility: Automation rate when interpolating between points (ms). |
| `fxfloat_focus` | 1 |  | Controls: Plug-ins: Auto-float UI for FX created via FX browser; Plug-ins: Auto-float UI for FX created via right-click menu; Plug-ins: Auto-open UI after drag/drop entire FX chain; Plug-ins: Auto-open FX browser when opening empty FX chain; Plug-ins: Hide chain until added; Plug-ins: FX chain positioning; Plug-ins: Floating FX positioning; Plug-ins: Auto-dock new FX chain windows; Plug-ins: Only allow one FX chain window at a time; Plug-ins: Only allow one FX floating at a time; Plug-ins: Automatically foreground floating window, if open, when selecting FX in the FX chain; Plug-ins: Show FX list on right side of FX chain windows; Plug-ins: Show FX chain buttons above FX list; Plug-ins: Show comment field above FX UI; and 4 more. |
| `fxresize` | 3 |  | Controls: Plug-ins: Automatically resize FX windows: up; Plug-ins: Automatically resize FX windows: down. |
| `griddot` | 1 |  | Controls: Appearance > Ruler/Grid: Dotted grid lines. |
| `gridinbg` | 1 | **2** | Controls: Appearance > Ruler/Grid: Grid lines. |
| `gridinbg2` | 0 |  | Controls: Appearance > Ruler/Grid: Marker lines. |
| `groupdispmode` | 0 |  | Controls: Appearance > Track Control Panels: Track grouping indicators. |
| `grvuscale` | 2 |  | Controls: Appearance > Track Meters: Scale gain reduction from plug-ins by. |
| `guidelines2` | 1 |  | Controls: Appearance: Highlight edit cursor over last selected track; Appearance: Show guide lines when editing; Appearance: Display vertical line at mouse position. |
| `handzoom` | 0 |  | Options of the hand scroll and zoom. |
| `help` | 3 |  | What is shown in the help area under the track list. |
| `hiresspec_maxl` | 20 |  | Controls: Appearance > Peaks/Waveforms: High-resolution spectrogram: maximum view width (seconds). |
| `hiresspec_minh` | 25 |  | Controls: Appearance > Peaks/Waveforms: High-resolution spectrogram: minimum item height (%). |
| `hwfadex` | 3 | **1** | Controls: Audio > Playback: Tiny fade out on playback stop; Audio > Playback: Tiny fade in on playback start. |
| `hwoutfx_bypass` | 0 |  | Bypasses the monitoring effects. |
| `ide_colors` | `(binary data)` |  | Colors of the script and JSFX editor. |
| `ide_font_face` | `Courier New` |  | Font of the script and JSFX editor. |
| `inprojmidi_wildcards` | (empty) |  | Names of recorded MIDI items (Audio > Recording). Controls: Audio > Recording: In-project MIDI items. |
| `insertmtrack` | 3 |  | Controls: Media > Import: When importing multiple media items. |
| `insertusedir` | 1 |  | Inserts media from the last folder that was used. |
| `itemclickmovecurs` | 3 | **71** | Controls: Editing Behavior: Move edit cursor on: time selection change; Editing Behavior: Move edit cursor on: razor edit change; Editing Behavior: Move edit cursor on: pasting/inserting media; Editing Behavior: Move edit cursor on: clicking fixed lane comp area; Editing Behavior: Move edit cursor to end of recorded items on record stop; Editing Behavior: Clear loop points on click in ruler; Editing Behavior: Clear time selection when edit cursor moves on click in arrange view; Editing Behavior: Automatically delete empty tracks created by dragging items below the last track and back; Editing Behavior > Mouse Modifiers: When drawn above media items, treat item label area the same as empty track space. |
| `itemdblclk` | 1 |  | Old option: action of a double click on items. Replaced by the mouse modifiers. |
| `itemeditpr` | 1000 |  | Pre-roll of the seek after an item edit, in milliseconds (Audio > Seeking). |
| `itemfade_minheight` | 8 |  | Controls: Appearance > Fades/Crossfades: Prevent editing fades when item is less than (pixels tall). |
| `itemfade_minwidth` | 28 |  | Controls: Appearance > Fades/Crossfades: Prevent editing fades when item is less than (pixels wide). |
| `itemfadecurve_minheight` | 64 |  | Controls: Appearance > Fades/Crossfades: Hide fade curve handles when fade is less than (pixels tall). |
| `itemfadecurve_minwidth` | 64 |  | Controls: Appearance > Fades/Crossfades: Hide fade curve handles when fade is less than (pixels wide). |
| `itemfadehandle_maxwidth` | 4 |  | Maximum width of fades that have a handle, in pixels. |
| `itemfxtail` | 2000 |  | Controls: Media: Take FX tail length (ms). |
| `itemicons` | 16765 | **0** | Buttons and handles on items, one bit for each. Controls: Appearance > Media Items: Item take rate/pitch; Appearance > Media Item Buttons: Locked; Appearance > Media Item Buttons: Not locked; Appearance > Media Item Buttons: Muted; Appearance > Media Item Buttons: Not muted; Appearance > Media Item Buttons: Per-take FX; Appearance > Media Item Buttons: No FX; Appearance > Media Item Buttons: Automation envelopes; Appearance > Media Item Buttons: No active envelopes; Appearance > Media Item Buttons: Notes; Appearance > Media Item Buttons: No notes; Appearance > Media Item Buttons: Item Properties; Appearance > Media Item Buttons: Item Properties if resampled media; Appearance > Media Item Buttons: Item Properties if phase inverted; and 10 more. |
| `itemicons_minheight` | 36 |  | Controls: Appearance > Media Item Buttons: Hide buttons when take height is less than (pixels). |
| `itemlabel_hideheight` | 28 |  | Controls: Appearance > Media Items: Hide labels when media item height is less than (pixels). |
| `itemlabel_minheight` | 28 |  | Controls: Appearance > Media Items: Draw labels above the item: minimum height (pixels). |
| `itemlock` | 0 |  | Controls: Editing Behavior > Media Item Locking: Actions and Media Item Properties edits apply to locked items; Editing Behavior > Media Item Locking: Allow copying locked items; Editing Behavior > Media Item Locking: Region editing and inserting/removing time affects locked items. |
| `itemlowerhalf_minheight` | 44 |  | Height from which the lower half of items has its own mouse gestures, in pixels. |
| `itemmixflag` (project) | 1 |  | Item mix behavior (Project settings). |
| `itemoverlap_offspct` | 100 |  | Controls: Appearance > Zoom/Scroll/Offset: Overlapping media items: offset (% of item height); Appearance > Zoom/Scroll/Offset: Overlapping media items: draw as opaque; Appearance > Zoom/Scroll/Offset: Arrange overlapping media items in the order they were created. |
| `itemprops` | 0 |  | Options of the item properties window. |
| `itemprops_timemode` | 0 |  | Unit of time in the item properties window. |
| `itemranks` | 19 |  | Controls: Editing Behavior: Take marker ranking levels; Editing Behavior: Up/down/cycle actions skip 'no ranking'. |
| `itemsnap` | 4 |  | Snap distance, in pixels. |
| `itemtexthide` | 0 |  | Hides texts on items. |
| `itemtimelock` (project) | 1 |  | Project timebase: 0 time, 1 beats (position, length, rate), 2 beats (position only). |
| `itemvolmode` | 0 |  | Item volume handle (Appearance > Media Item Buttons). |
| `jack_launchcmd` | see control |  | Command that starts JACK. Controls: Audio > Device: jackd launch command. |
| `jack_midiins` | 62 |  | Controls: Audio > Device: MIDI input ports. |
| `jack_midiouts` | 64 |  | Controls: Audio > Device: MIDI output ports. |
| `jack_options` | 1 |  | Controls: Audio > Device: Auto-start jackd; Audio > Device: Auto-connect jack audio channels to hardware; Audio > Device: Auto-connect jack MIDI channels to hardware. |
| `jack_rtprio` | see control |  | Real-time priority with JACK, -1 is automatic. Controls: Audio > Device: RT priority (JACK). |
| `kbd_override_len` | 1000 |  | Controls: General > Keyboard/Multitouch: Timeout for momentary keyboard section override (ms). |
| `kbd_usealt` | 0 |  | Controls: General > Keyboard/Multitouch: Commit changes to some edit fields after 1 second of no typing; General > Keyboard/Multitouch: Use alternate keyboard section when recording. |
| `labelitems2` | 15 | **7** | Controls: Appearance > Media Items: Display media item take name; Appearance > Media Items: Display media item gain if set; Appearance > Media Items: Display media item pitch/playrate if set; Appearance > Media Items: Show labels for items when item edges are not visible; Appearance > Media Items: Draw labels above the item; Appearance > Media Items: Draw selection indicator on items; Media > Video: Still image thumbnail display mode. |
| `langpack` | not read |  | Language pack. |
| `lastthemefn5` | `~/.config/REAPER/ColorThemes/Default_7.0.ReaperThemeZip` | **`~/.config/REAPER/ColorThemes/Logic.ReaperThemeZip`** | File of the theme. |
| `leftpanewid` | not read |  | Width of the track list, in pixels. |
| `linux_audio_bits` | not read |  | Bit depth of ALSA. |
| `linux_audio_bsize` | not read |  | Block size of ALSA, PulseAudio and dummy audio, in samples. |
| `linux_audio_bufs` | not read |  | Number of periods of ALSA. |
| `linux_audio_mode` | 0 |  | Audio system: 0 is JACK. Controls: Audio > Device: Audio system. |
| `linux_audio_nch_in` | see control |  | Number of input channels. Controls: Audio > Device: Input channels. |
| `linux_audio_nch_out` | see control |  | Number of output channels. Controls: Audio > Device: Output channels. |
| `linux_audio_srate` | not read | **48000** | Sample rate of ALSA, PulseAudio and dummy audio, in Hz. |
| `linux_audio_srateor` | not read |  | Projects can change the sample rate of the device. |
| `linux_auto_pasuspend` | see control |  | Auto-suspend PulseAudio. Controls: Audio > Device: Auto-suspend PulseAudio. |
| `linux_disable_pm` | see control |  | Disable power management. Controls: Audio > Device: Disable power management if supported (requires permissions to /dev/cpu_dma_latency). |
| `linux_ime` | not read |  | Enable IME support (Advanced UI/system tweaks). |
| `linux_mlockall` | see control |  | Lock process memory. Controls: Audio > Device: Lock process memory with mlockall() (CAUTION). |
| `loadlastproj` | 17 | **18** | Controls: General: Open project(s) on startup. |
| `locklooptotime` | 1 | **0** | Controls: Editing Behavior: Link loop points to time selection. |
| `loop` (project) | 0 |  | State of repeat (project). |
| `loopback_size` | 0 |  | Virtual loopback audio hardware channels. Controls: Audio: Virtual loopback audio hardware channels. |
| `loopclickmode` | 0 |  | Controls: Editing Behavior > Mouse: Allow modifying edges of time selection over items in tracks; Editing Behavior > Mouse: Allow resizing ruler by dragging bottom edge (otherwise drag below toolbar). |
| `loopgran` (project) | 0 |  | Loop selections have a fixed step (project). |
| `loopgranlen` (project) | 4 |  | Length of this step (project). |
| `loopnewitems` | 14 | **32** | Controls: Project > Item Loop Defaults: Loop source for: imported items; Project > Item Loop Defaults: Loop source for: MIDI items; Project > Item Loop Defaults: Loop source for: recorded items; Project > Item Loop Defaults: Loop source for: glued items; Project > Item Loop Defaults: Time selection auto-punch audio recording creates loopable section. |
| `loopselpr` | 1000 |  | Controls: Audio > Seeking: Seek on loop point change: pre-roll (ms). |
| `loopstopfx` | 0 |  | Controls: Audio > Playback: Flush FX when looping. |
| `loudgraph_alpha` | 255 |  | Opacity of loudness graphs. |
| `loudpeak_alpha` | 192 |  | Opacity of loudness waveforms. |
| `lv2_opts` | 0 |  | Controls: Plug-ins > LV2/CLAP: LV2 names: append (Mono); Plug-ins > LV2/CLAP: LV2 names: append (Xch); Plug-ins > LV2/CLAP: LV2 names: append (MIDI); Plug-ins > LV2/CLAP: LV2 names: append (Maintainer name). |
| `lv2path_linux` | see control | **`~/.lv2;/usr/lib64/lv2`** | LV2 plug-in paths. Controls: Plug-ins > LV2/CLAP: LV2 plug-in paths. |
| `manuallat` | 0 |  | Controls: Audio > Recording: Output manual offset (ms). |
| `manuallatin` | 0 |  | Controls: Audio > Recording: Input manual offset (ms). |
| `mastermutesolo` (project) | 0 |  | Mute and solo state of the master (project). |
| `maxplayoffsrate` | 2 |  | Controls: Audio > Playback: Max MIDI playback speed when applying negative media playback offset. |
| `maxrecent` | 50 |  | Controls: General: Maximum projects in recent project list. |
| `maxrecentfx` | 30 |  | Controls: Plug-ins: Recently Used list max. |
| `maxrecsize` | 1024 |  | Controls: Audio > Recording: Start new files every (MB). |
| `maxrecsize_use` | 1 |  | Controls: Audio > Recording: Start new files; Audio > Recording: When recording multiple tracks, offset file switches for better performance. |
| `maxsnaptrack` | 0 |  | Snap media items to nearby media items: tracks away. |
| `maxspeakgain` | 64 |  | Maximum zoom of waveforms. |
| `maxvzoom` | 1 |  | Controls: Appearance > Zoom/Scroll/Offset: Maximum vertical zoom (% of view height). |
| `metronome_defout` | -1 |  | Default metronome output, -1 is all outputs of the master. |
| `metronome_flags` | 0 |  | Options of the metronome. |
| `midi_wildcard_0` | see control |  | Controls: Audio > Recording: In-project MIDI items. |
| `midiccdensity` | 32 |  | Controls: Editing Behavior > MIDI Editor: Events per quarter note when drawing in CC lanes; Editing Behavior > MIDI Editor: Events per quarter note: zoom dependent. |
| `midiccenv` | 16 |  | Controls: Editing Behavior > MIDI Editor: Default shape for CC segments; Editing Behavior > MIDI Editor: Reduce CC events when drawing; Editing Behavior > MIDI Editor: Prevent mouse edits of single CC events from moving past other events. |
| `midiccinterp` | 32 |  | Controls: Media > MIDI: CC segment interpolation resolution (PPQ). |
| `midicctouchtimeout` | 1000 |  | Controls: Media > MIDI: MIDI CC touch-replace recording timeout (ms). |
| `mididefcolormap` | (empty) |  | Controls: Editing Behavior > MIDI Editor: Default note color map. |
| `midieditor` | see control | **`196609`** | Controls: Editing Behavior > MIDI Editor: One MIDI editor per; Editing Behavior > MIDI Editor: Behavior for "open items in built-in MIDI editor"; Editing Behavior > MIDI Editor: Active MIDI item follows selection: scope; Editing Behavior > MIDI Editor: Make all MIDI items editable by default if they are visible in the editor; Editing Behavior > MIDI Editor: Avoid: setting items on other tracks editable; Editing Behavior > MIDI Editor: Avoid: setting items on non-playing lanes visible. |
| `midiinflags` | (empty) |  | Options of each MIDI input. |
| `midiins_all` | (empty) |  | MIDI inputs included in "All MIDI inputs". |
| `midiins_cs` | (empty) |  | MIDI inputs used for shortcuts and controllers. |
| `midiins_nowarn` | (empty) |  | MIDI inputs without a warning when they are missing. |
| `midioctoffs` | 1 |  | Controls: Media > MIDI: MIDI octave name display offset. |
| `midiouts_clock` | (empty) |  | MIDI outputs that receive the clock. |
| `midiouts_clock_nospp` | (empty) |  | MIDI outputs that do not receive the song position. |
| `midiouts_llmode` | (empty) |  | MIDI outputs in low latency mode. |
| `midiouts_noreset` | (empty) |  | MIDI outputs that are not reset. |
| `midiouts_nowarn` | (empty) |  | MIDI outputs without a warning when they are missing. |
| `midioutthread` | 1 | **0** | Enable this to drive all MIDI hardware from a single thread, which isn't ideal for performance but may be more compatible with some hardware. (help text of REAPER, the control is hidden on Linux) |
| `midipeaks` | 0 |  | Controls: Appearance > Peaks/Waveforms: Display MIDI: program names; Appearance > Peaks/Waveforms: Display MIDI: text events. |
| `midisendflags` | 0 |  | Controls: Audio > Playback: Send MIDI note-offs when un-record-arming a track; Audio > Playback: Reset MIDI CC/Pitch on: playback start; Audio > Playback: Reset MIDI CC/Pitch on: playback stop; Audio > Playback: Reset MIDI CC/Pitch on: playback loop/skip. |
| `miditicksperbeat` | 960 |  | Controls: Media > MIDI: Ticks per quarter note for new MIDI items. |
| `midivu` | 0 |  | Controls: Appearance > Track Meters: Show MIDI velocity on track meter; Appearance > Track Meters: Show MIDI output activity on track meter; Editing Behavior > MIDI Editor: Flash MIDI editor keys on track input; Editing Behavior > MIDI Editor: Horizontal grid lines in CC lanes; Editing Behavior > MIDI Editor: Display empty space at top/bottom of CC lanes; Editing Behavior > MIDI Editor: Double-click outside the bounds of any media item to extend the nearest media item; Editing Behavior > MIDI Editor: Opacity of inactive secondary items; Editing Behavior > MIDI Editor: Opacity of editable secondary items. |
| `minlooppx` | 0 |  | Controls: Editing Behavior: Minimum time selection/loop/razor edit length (pixels). |
| `miscopts` (project) | 0 |  | Various options of the project. |
| `mixerflag` | 0 |  | Old options of the mixer. |
| `mixeruiflag` (project) | 11 |  | What the mixer shows (project): folders, normal tracks, icons... |
| `mixrowflags` (project) | 48 |  | Number of rows of the mixer (project). |
| `mixwnd_dock` | not read |  | The mixer is docked. |
| `mixwnd_max` | not read |  | The mixer is maximized. |
| `mixwnd_vis` | 1 |  | The mixer is visible. |
| `mousemovemod` | 0 | **16** | Bits of options of mouse edits. 16: the edge of an item stops at the end of its file, unless it loops. |
| `mousewheelmode` | 2 |  | Controls: General > Keyboard/Multitouch: Prevent ALT key from focusing main menu; General > Keyboard/Multitouch: Allow space key to be used for navigation in various windows; General > Keyboard/Multitouch: When space key is pressed in plug-in text fields, send to main window; Editing Behavior > Mouse: Mousewheel targets; Editing Behavior > Mouse: Ignore mousewheel on all faders; Editing Behavior > Mouse: Ignore mouse click unless directly on fader handle; Editing Behavior > Mouse: Ignore mousewheel on all track control panel controls; Editing Behavior > Mouse: Ignore mousewheel on transport edit fields; Editing Behavior > Mouse: Treat scroll messages from some laptop trackpads as mousewheel; Editing Behavior > Mouse: Use pen/tablet-safe mode -- do not reposition mouse cursor while adjusting knobs/etc. |
| `multinst` | see control |  | Bits: 1 checks other instances when opening a file, 2 when launching, 4 new tab from the file manager. Controls: General: Create new project tab when opening media from explorer/finder; General: Check for multiple instances when launching; General: When launching with project/media. |
| `multiprojopt` | 0 |  | Options of project tabs, such as playing in the background. |
| `multitouch` | 7 |  | Controls: General > Keyboard/Multitouch: Enable multitouch swipe; General > Keyboard/Multitouch: Swipe: reverse; General > Keyboard/Multitouch: Swipe: suppress inertia; General > Keyboard/Multitouch: Enable multitouch zoom; General > Keyboard/Multitouch: Zoom: reverse; General > Keyboard/Multitouch: Zoom: suppress inertia; General > Keyboard/Multitouch: Enable multitouch rotate; General > Keyboard/Multitouch: Rotate: reverse; General > Keyboard/Multitouch: Rotate: suppress inertia; General > Keyboard/Multitouch: Reverse vertical scroll; General > Keyboard/Multitouch: Reverse horizontal scroll. |
| `multitouch_ignore_ms` | 100 |  | Controls: General > Keyboard/Multitouch: Ignore new gesture after multitouch gesture (ms). |
| `multitouch_ignorewheel_ms` | 100 |  | Controls: General > Keyboard/Multitouch: Ignore scroll after multitouch gesture (ms). |
| `multitouch_rotate_gear` | 1 |  | Controls: General > Keyboard/Multitouch: Rotate: gearing. |
| `multitouch_swipe_gear` | 1 |  | Controls: General > Keyboard/Multitouch: Swipe: gearing. |
| `multitouch_zoom_gear` | 1 |  | Controls: General > Keyboard/Multitouch: Zoom: gearing. |
| `mutefadems10` | 50 |  | Controls: Audio > Mute/Solo: Track mute fade (ms). |
| `mvu_rmsgain` | 0 |  | Master meter: gain of the RMS value. |
| `mvu_rmsmode` | 1 |  | Master meter: mode. |
| `mvu_rmsoffs2` | 140 |  | Master meter: offset of the RMS value. |
| `mvu_rmsred` | 40 |  | Master meter: level from which it is red. |
| `mvu_rmssize` | 300 |  | Master meter: RMS window, in milliseconds. |
| `nativedrawtext_linux` | 0 |  | Controls: Appearance: Faster text rendering. |
| `newfnopt` | 7 |  | Options to name new files. |
| `newprojdo` | 0 |  | Controls: Project: Prompt to save on new project; Project: Open properties on new project. |
| `newprojtmpl` | see control |  | Project template for new projects. Controls: Project: Project template for new projects. |
| `newtflag` | 16515 |  | Controls: Project > Track/Send Defaults: Enable main (parent) send; Project > Track/Send Defaults: Show in Mixer; Project > Track/Send Defaults: Free item positioning; Project > Track/Send Defaults: Fixed item lanes. |
| `nocopyfrompaths` | see control |  | Do not copy or move media from these paths. Controls: General > Paths: Do not copy or move media from the following paths. |
| `nometers` | 0 |  | Controls: Audio > Mute/Solo: Show metering on unsoloed tracks; Appearance > Track Meters: Show track input when rec-armed; Appearance > Track Meters: Make obvious that track input is clickable; Appearance > Track Meters: Track meters display pre-fader levels. |
| `norunmute` | 1 |  | Controls: Audio > Mute/Solo: Do not process muted tracks (muted tracks take no CPU time, etc); Audio > Mute/Solo: Even if FX UI is open. |
| `offlineinact` | 1 |  | Controls: Media: Set media items offline when application is not active; Media: Allow videos to go offline (slow); Media > Peaks Generation: Generate peak caches: when bringing media online. |
| `opencopyprompt` | 32 |  | Controls: Media: Prompt to confirm filename on "open copy in editor"; Media > MIDI: Create new MIDI items as; Media > MIDI: Import existing MIDI files as; Media > MIDI: Import multichannel MIDI files; Media > MIDI: Handle type 0 MIDI files containing meta-events as if they were multichannel MIDI files; Media > MIDI: Always prompt to import tempo from MIDI files with simple tempo maps (holding ctrl toggles). |
| `opendlgnewtab` | not read |  | "Open in new tab" was checked in the file window. |
| `opennotes` (project) | 2 |  | Shows notes when the project is opened, and word wrap. |
| `optimizesilence` | 0 |  | Controls: Audio: Auto-bypass FX on record arm-affected tracks whose PDC exceeds; Audio: Only bypass while actually recording (glitch on punch in/out); Audio: Temporarily bypass oversampling on record arm-affected tracks; Audio: Auto-bypass FX (when set via project or manual setting) even when FX configuration open; Audio > Playback: Reduce mixing CPU use of silent tracks during playback; Audio > Rendering: Disable FX auto-bypass when using offline render/apply FX/render stems. |
| `pandispmode` | 0 |  | Controls: Appearance > Track Control Panels: Pan fader unit display. |
| `pdcautobypassms` | 0 |  | Controls: Audio: Auto-bypass FX: PDC limit (ms). |
| `peakcachegenmode` | 3 |  | Controls: Media > Peaks Generation: Generate peak caches: on import; Media > Peaks Generation: Generate peak caches: on project load; Media > Peaks Generation: Ignore media file modified-timestamp changes for peak caches; Media > Peaks Generation: Prioritize peak building order for multiple files; Media > Peaks Generation: Allow building multiple peaks in parallel (faster). |
| `peakcachegenrs` | 300 |  | Controls: Media > Peaks Generation: Desired cache resolution (samples/sec). |
| `peakrecbm` | 0 |  | Controls: Audio > Recording: Build peaks for recorded files. |
| `peaks_minheight` | 8 |  | Controls: Appearance > Peaks/Waveforms: Minimum height (pixels). |
| `peaksedges` | 7 |  | Controls: Appearance > Media Items: Draw labels over solid background for easier reading; Appearance > Peaks/Waveforms: Highlight sample edits even when zoomed out; Appearance > Peaks/Waveforms: Draw waveform zero-lines above peaks/waveforms; Appearance > Peaks/Waveforms: Fill waveforms to zero line; Appearance > Peaks/Waveforms: Scale peaks by pre-fx volume/pan and per-take envelopes; Appearance > Peaks/Waveforms: Display MIDI CC lanes in arrange view. |
| `pitchenvrange` | 3 |  | Controls: Editing Behavior > Envelope Display: Default pitch envelope range (semitones); Editing Behavior > Envelope Display: Default pitch envelope snap. |
| `playcursormode` | 2 |  | Controls: Appearance: Play cursor width (pixels). |
| `playresamplemode` (project) | 0 |  | Playback resample mode (Project settings). |
| `pmfol` | 1 |  | Controls: Project: Prompt when files are not found on project load. |
| `pooledenvattach` (project) | 0 |  | How automation items attach to the envelope (Options > Automation items). |
| `pooledenvs` | 0 |  | Controls: Editing Behavior > Automation Items: Always record to automation items; Editing Behavior > Automation Items: Record to existing non-selected automation items; Editing Behavior > Automation Items: Loop new automation items by default; Editing Behavior > Automation Items: Editing baseline/amplitude in properties dialog affects pooled copies; Editing Behavior > Automation Items: Pool source data when pasting automation items; Editing Behavior > Automation Items: Pool source data when edit: copies automation items; Editing Behavior > Automation Items: Pool source data when edit: splits automation items; Editing Behavior > Automation Items: Trim content behind automation items when editing or writing automation; Editing Behavior > Automation Items: Automatically append envelope name to automation item label. |
| `pooledenvtranstime` | 0.012 |  | Controls: Editing Behavior > Automation Items: Default edge transition time for new automation items (ms). |
| `popclickflag` | 0 |  | Click detection: options. |
| `popclickfloor` | -60 |  | Click detection: lowest level, in dB. |
| `popclickfreq` | 12000 |  | Click detection: frequency, in Hz. |
| `popclicksensitivity` | 0.5 |  | Click detection: sensitivity. |
| `prebufperb` | 100 |  | Controls: Audio > Buffering: Prebuffer (%). |
| `prefspage` | not read |  | Page of the preferences shown last. |
| `prerollmeas` | 2 |  | Length of the pre-roll, in measures. |
| `projalignbeatsrate` (project) | 0 |  | Aligns the play rate to beats. |
| `projbeatbase` (project) | 0 |  | BPM basis (Project settings). |
| `projbpm` (project) | 120 |  | Tempo of new projects. |
| `projdefrecpath` (project) | `Media` | **`media`** | Path to save media files (Project settings). |
| `projdefrecpath2` (project) | (empty) |  | Secondary recording path (Project settings). |
| `projecttabs` | not read |  | Options of project tabs. |
| `projfrbase` (project) | 30 |  | Frame rate (Project settings). |
| `projfrdrop` (project) | 0 |  | Drop frame mode (Project settings). |
| `projgriddiv` (project) | 1 |  | Spacing of the grid, in quarter notes. |
| `projgriddivsnap` (project) | 1 |  | Spacing used to snap, in quarter notes. |
| `projgridframe` (project) | 0 |  | Grid in frames. |
| `projgridmin` (project) | 8 | **18** | Minimum space between grid lines, in pixels. |
| `projgridsnapmin` (project) | 8 |  | Minimum space between lines used to snap, in pixels. |
| `projgridswing` (project) | 0 |  | Strength of the swing. |
| `projgroupdisp` (project) | 0 |  | Display of the names of groups. |
| `projgroupover` (project) | 0 |  | Group override: ignores the groups. |
| `projgroupsel` (project) | 0 |  | Selecting one item selects its group. |
| `projintmix` (project) | 0 |  | Track mixing bit depth (Project settings). |
| `projmasternch` (project) | 2 |  | Number of channels of the master. |
| `projmasterpanlaw` (project) | -1 |  | Pan law of the project, -1 is 0 dB. |
| `projmasterpanlawflags` (project) | 3 |  | Taper and gain compensation of the pan law. |
| `projmasterpanmode` (project) | 3 |  | Pan mode of the project. |
| `projmastervuflags` (project) | 2 |  | Display of the master meter. |
| `projmaxlen` (project) | 0 |  | Maximum length of the project, in seconds. |
| `projmaxlenuse` (project) | 0 |  | Limits the length of the project. |
| `projmeaslen` (project) | 4 |  | Beats in a measure (time signature of new projects). |
| `projmeasoffs` (project) | 0 |  | Number of the first measure. |
| `projmeasoffsruler` (project) | 0 |  | Labels of the ruler do not start at measure 1. |
| `projmetrobeatlen` (project) | 4 |  | Length of the metronome pattern. |
| `projmetroclick` (project) | 1 |  | Beat multiplier of the metronome. |
| `projmetrocountin` (project) | 2 | **1** | Length of the count-in, in measures. |
| `projmetroen` (project) | 6 | **22** | Bits of the metronome: 1 on, 2 during playback, 4 during recording, 8 count-in before playback, 16 count-in before recording. |
| `projmetrov1` (project) | 0.25 |  | Volume of the accent of the metronome. |
| `projmetrov2` (project) | 0.125 |  | Volume of the other beats of the metronome. |
| `projmidieditor` (project) | 0 |  | MIDI editor options of the project. |
| `projpeaksgain` (project) | 1 |  | Zoom of waveforms. |
| `projrecforopencopy` (project) | 0 |  | Format used by "open copy in editor". |
| `projrecmode` (project) | 1 |  | Record mode: 0 selected items, 1 normal, 2 time selection. |
| `projrelpath` | 1 |  | Controls: Project: Save project file references with relative pathnames. |
| `projrenderaddtoproj` (project) | 0 |  | Render: adds the files to the project. |
| `projrenderbrickwall` (project) | 0 |  | Render: level of the limiter. |
| `projrenderdither` (project) | 0 |  | Render: dither and noise shaping. |
| `projrenderfadein` (project) | 0 |  | Render: length of the fade-in. |
| `projrenderfadeinshape` (project) | 1 |  | Render: shape of the fade-in. |
| `projrenderfadelpf` (project) | 0 |  | Render: low-pass filter of fades. |
| `projrenderfadeout` (project) | 0 |  | Render: length of the fade-out. |
| `projrenderfadeoutshape` (project) | 1 |  | Render: shape of the fade-out. |
| `projrenderlimit` (project) | 0 |  | Render: speed (full speed, 1x, offline). |
| `projrendernch` (project) | 0 |  | Render: number of channels, 0 is stereo. |
| `projrendernorm` (project) | 0 |  | Render: normalization mode. |
| `projrendernormtgt` (project) | 0 |  | Render: normalization target. |
| `projrenderpadend` (project) | 0 |  | Render: silence added at the end. |
| `projrenderpadstart` (project) | 0 |  | Render: silence added at the start. |
| `projrenderqdelay` (project) | 0 |  | Render: delay before queued renders. |
| `projrenderrateinternal` (project) | 1 |  | Render: uses the sample rate of the project for mixing. |
| `projrenderresample` (project) | 3 |  | Render: resample mode. |
| `projrenderspeedcap` (project) | 0 |  | Render: speed limit. |
| `projrendersrate` (project) | 2 |  | Render: sample rate, 0 to 2 for the one of the project. |
| `projrenderstems` (project) | 0 |  | Render: source (master, stems, items...). |
| `projrendertrimend` (project) | 1e-06 |  | Render: level under which the end is trimmed. |
| `projrendertrimstart` (project) | 1e-06 |  | Render: level under which the start is trimmed. |
| `projripedit` (project) | 0 |  | Ripple edit mode: 0 off, 1 per track, 2 all tracks. |
| `projripeditcfg` (project) | 0 |  | Ripple edit settings of the Options menu. |
| `projsaveaspattern` | see control |  | Controls: Project: Default save-as wildcard pattern. |
| `projsellock` (project) | 1 |  | Lock settings, one bit for each element. |
| `projshowgrid` (project) | 3327 |  | Snap and grid options, one bit for each. |
| `projsmpteahead` (project) | 1000 |  | Timecode: seek ahead, in milliseconds. |
| `projsmptefw_rec` (project) | 0 |  | Timecode: lack of timecode while recording, in milliseconds. |
| `projsmpteinput` (project) | 0 |  | Timecode: input. |
| `projsmptemaxfree` (project) | 300 |  | Timecode: freewheel, in milliseconds. |
| `projsmpteoffs` (project) | 0 |  | Timecode: offset. |
| `projsmpterate` (project) | 30 |  | Timecode: frame rate. |
| `projsmpterateuseproj` (project) | 1 |  | Timecode: uses the frame rate of the project. |
| `projsmpteresync` (project) | 100 |  | Timecode: drift before a new synchronization, in milliseconds. |
| `projsmpteresync_rec` (project) | 0 |  | Timecode: the same while recording, in milliseconds. |
| `projsmpteskip` (project) | 40 |  | Timecode: drift before frames are dropped, in milliseconds. |
| `projsmptesync` (project) | 0 |  | Timecode: synchronization on. |
| `projsrate` (project) | 44100 |  | Sample rate of the project, in Hz. |
| `projsrateuse` (project) | 0 |  | The project changes the sample rate of the device. |
| `projtakelane` (project) | 1 |  | Shows all takes in lanes. |
| `projtimemode` (project) | 1 | **6** | Time unit of the ruler: 0 time, 1 bars and time, 2 bars, 3 seconds, 4 samples, 5 frames, 6 bars (minimal). |
| `projtimemode2` (project) | -1 |  | Time unit of the transport, -1 is the one of the ruler. |
| `projtimemodeflags` (project) | 0 |  | Options of the time unit of the ruler. |
| `projtimeoffs` (project) | 0 |  | Time of the start of the project. |
| `projtrackgroupdisabled` (project) | 0 |  | Disables track groups. |
| `projtsdenom` (project) | 4 |  | Denominator of the time signature of new projects. |
| `projversuffix` | see control |  | Controls: Project: 'Save new version of project' suffix. |
| `projvidflags` (project) | 65792 |  | Video options of the project. |
| `projvidh` (project) | 0 |  | Height of videos. |
| `projvidw` (project) | 0 |  | Width of videos. |
| `promptendrec` | 1 | **0** | Controls: Audio > Recording: Prompt to save/delete/rename new files: on stop; Audio > Recording: Prompt to save/delete/rename new files: on punch-out/play. |
| `psmaxv` (project) | 4 |  | Highest value of the play rate slider. |
| `psminv` (project) | 0.25 |  | Lowest value of the play rate slider. |
| `pythonlibdll64` | see control |  | Controls: Plug-ins > ReaScript: Force ReaScript to use specific Python .so. |
| `pythonlibpath64` | see control |  | Controls: Plug-ins > ReaScript: Custom path to Python dll directory. |
| `quantflag` | 0 |  | Quantization window: options. |
| `quantolms` | 30 |  | Quantization window: tolerance, in milliseconds. |
| `quantolms2` | 30 |  | Quantization window: second tolerance, in milliseconds. |
| `quantsize2` | 0.25 |  | Quantization window: size, in quarter notes. |
| `rbn` | 0 |  | Controls: Media > MIDI: Snap time signature change events to whole bars when importing MIDI files; Media > MIDI: Snap tempo change events to whole beats when importing MIDI files; Media > MIDI: Character set for exported .MID text events. |
| `reascript` | 0 |  | Controls: Plug-ins > ReaScript: Clear ReaScript console on ShowConsoleMsg(""); Plug-ins > ReaScript: Clear ReaScript console before running any ReaScript; Plug-ins > ReaScript: Output ReaScript error messages to console when IDE is open; Plug-ins > ReaScript: Do not auto-open ReaScript console; Plug-ins > ReaScript: Enable Python for use with ReaScript. |
| `reascripttimeout` | 0 |  | Controls: Plug-ins > ReaScript: Timeout limit for Lua ReaScripts (seconds). |
| `reascriptwatchms` | 500 |  | Controls: Plug-ins > ReaScript: IDE watch window update interval (seconds). |
| `rec_wildcard_0` | see control |  | Controls: Audio > Recording: Recorded filenames. |
| `recaddatloop` | 0 | **4** | Controls: Audio > Loop/Lane Recording: In loop recording, discard incomplete first or last takes if at least one full loop was recorded; Audio > Loop/Lane Recording: Threshold for complete take (%); Audio > Loop/Lane Recording: MIDI overdub/replace recording always creates selection-length media item; Audio > Loop/Lane Recording: When recording and looped, add recorded media to project. |
| `recfile_wildcards` | `$tracknumber-$track-$year2$month$day_$hour$minute` | **`$track-$recpass00`** | Names of recorded files (Audio > Recording). Controls: Audio > Recording: Recorded filenames. |
| `recopts` | 0 |  | Controls: Audio > Recording: Record audio during pre-roll. |
| `recupdatems` | 333 | **33** | Controls: Audio > Recording: Preview update frequency (Hz). |
| `relativeedges` | 1 |  | Controls: Appearance > Fades/Crossfades: Allow mouse to target: fade-in/out curve; Appearance > Fades/Crossfades: Allow mouse to target: fade start/end line; Appearance > Fades/Crossfades: S-curve for all fade shapes via bottom half of curve; Appearance > Fades/Crossfades: When editing crossfades with the mouse, use crossfade editor theme colors; Appearance > Fades/Crossfades: In arrange view, apply crossfade editor theme colors to crossfaded area only; Editing Behavior: Allow dual trim (edit shared media item edges) only if both items are selected; Editing Behavior: Dragging the source start offset of the active take adjusts the offset for all takes; Editing Behavior: If no items are selected, some split/trim/delete actions affect all items at the edit cursor; Editing Behavior: Normalize actions affect all takes within a media item; Editing Behavior: Automatically zoom to time selection when running sample edit actions; Media: Duplicate take FX when splitting items (including splits caused by recording new takes). |
| `relsnap` (project) | 0 |  | Snap relative to grid. |
| `renderaheadlen` | 200 |  | Controls: Audio > Buffering: Render-ahead (ms). |
| `renderaheadlen2` | 100 |  | Second render-ahead value, in milliseconds. Not documented. |
| `renderbsnew` | 0 | **1024** | Controls: Audio > Rendering: Block size to use when rendering (samples). |
| `renderclosewhendone` | 4 |  | Bits of options after a render, incomplete files and names of files. Controls: General: Ensure auto-incremented filenames have a higher number than all similarly named files; General: Treat _ and - as interchangeable when auto-incrementing; Audio > Rendering: Incomplete files after canceling render; Audio > Rendering: After rendering: close render windows; Audio > Rendering: After rendering: return to render setup. |
| `rendermastertracksub` | `Master` |  | Name of the master track in rendered files. |
| `rendermetadataflags` | 0 |  | Options of metadata in renders. |
| `renderpeaks` | 17 |  | Controls: Audio > Rendering: Reopen render results window modelessly to allow focus to return to project. |
| `renderprvwvol` | 1 |  | Volume of the preview in the render window. |
| `rendertail` | 1000 |  | Controls: Audio > Rendering: Default tail length (ms). |
| `rendertaillen` (project) | 1000 |  | Render: length of the tail, in milliseconds. |
| `rendertails` (project) | 0 |  | Render: when the tail is added. |
| `resetvuplay` | 0 |  | Controls: Appearance > Track Meters: Reset meter peak indicators on play/seek. |
| `rewireslave` (project) | 1 |  | ReWire slave options (project). |
| `rewireslavedelay` (project) | 0 |  | ReWire slave delay (project). |
| `reximport` | 9 |  | Controls: Media > Import: Media with embedded slice information: import files as; Media > Import: Slice tails. |
| `rfprojfirst` | 0 |  | Controls: Project: Look for project media items in project directory before qualified path. |
| `rightclickemulate` | 0 |  | Controls: Editing Behavior > Mouse: Control+left-click emulates right-click (control key will be unavailable as a modifier). |
| `ripplelockmode` | 0 |  | Controls: Editing Behavior > Media Item Locking: Locked item ripple editing behavior. |
| `rulerlabelspacing` | 50 | **120** | Minimum space between the labels of the ruler, in pixels. |
| `rulerlayout` | 0 | **34820** | Bits of the ruler. 4: tempos and time signatures in separate lanes, 2048: hides their area when empty, 32768: collapses the lanes that do not fit. Controls: Appearance > Ruler/Grid: Show in arrange view: regions; Appearance > Ruler/Grid: Show in arrange view: markers; Appearance > Ruler/Grid: Show in arrange view: time signature changes; Appearance > Ruler/Grid: Allow resizing ruler small enough to hide all markers or regions; Appearance > Ruler/Grid: Resize ruler when lane count changes; Appearance > Ruler/Grid: Collapse ruler lanes when ruler is too small to display them; Appearance > Ruler/Grid: Hide region number if region is named; Appearance > Ruler/Grid: Hide marker number if marker is named; Appearance > Ruler/Grid: Display region number/name when region edge is not visible; Appearance > Ruler/Grid: Display regions with square edges; Appearance > Ruler/Grid: Display markers with square edges; Editing Behavior: Automatically select regions/markers when navigating via action or Jump To Time dialog. |
| `runafterstop` | 4000 |  | How long effects run after a stop, in milliseconds. |
| `runallonstop` | 1 |  | Controls: Audio > Playback: Run FX when stopped; Audio > Playback: Flush FX on stop. |
| `sampleedges` | 1 |  | Controls: Appearance > Peaks/Waveforms: Sample view. |
| `saveas_wildcard_0` | see control |  | Controls: Project: Default save-as wildcard pattern. |
| `saveopts` | 12977 | **4776** | Bits of backups and automatic saves, see Project > Backups. Controls: Project > Backups: Preserve previously-saved version of project as &lt;project>.rpp-bak; Project > Backups: Preserve all previously-saved versions of project in one (large) &lt;project>.rpp-bak; Project > Backups: Preserve previously-saved versions of project as &lt;project>-[timestamp].rpp-bak; Project > Backups: Auto-save to timestamped file in project directory; Project > Backups: Auto-save to timestamped file in additional directory; Project > Backups: Auto-save to project file (not recommended); Project > Backups: Auto-save unsaved projects to temporary file. |
| `saveundostatesproj` | 0 |  | Controls: General > Undo: Store multiple redo paths when possible (can use a lot of RAM); General > Undo: Save undo history with project files (in .RPP-UNDO file); General > Undo: Allow load of undo history; Project > Backups: Preserve all previously-saved versions of project in one (large) &lt;project>.rpp-bak. |
| `scnameedit` | 0 |  | Controls: Editing Behavior > Mouse: Edit track names on single click (otherwise doubleclick required). |
| `scnotes` | 128 |  | Notes of the piano roll. Not documented. |
| `scoreminnotelen` (project) | 0 |  | Notation: shortest note shown (project). |
| `scorequant` (project) | 0 |  | Notation: quantization of the display (project). |
| `screenset_as_views` | -1 |  | Screen set shown last, views. |
| `screenset_as_win` | -1 |  | Screen set shown last, windows. |
| `screenset_autosave` | 0 |  | Saves screen sets when changing them. |
| `scrubgain` | 1 |  | Controls: Audio > Scrub/Jog: Scrub/jog volume gain (dB). |
| `scrubloopend` | 0 |  | Controls: Audio > Scrub/Jog: Looped-segment mode: end (ms). |
| `scrubloopstart` | -88 |  | Controls: Audio > Scrub/Jog: Looped-segment mode: start (ms). |
| `scrubmode` | 1 |  | Controls: Audio > Scrub/Jog: Only play selected tracks when scrubbing/jogging; Audio > Scrub/Jog: Scrub/jog when moving edit cursor via action or control surface; Audio > Scrub/Jog: Use one-shot segment playback scrub when moving edit cursor (action to toggle); Audio > Scrub/Jog: Play one-shot segment when adjusting the edges of items/time selection; Audio > Scrub/Jog: Max jog rate; Audio > Scrub/Jog: Limit jog rate when near cursor; Audio > Scrub/Jog: Faster responding jog; Audio > Scrub/Jog: Limit scrub rate to 1.0x; Audio > Scrub/Jog: Engage scrub when playing (stopping playback). |
| `scrubrelgain` | 1 |  | Controls: Audio > Scrub/Jog: Scrub-mode controller sensitivity. |
| `seekmodes` | 65535 |  | Controls: Audio > Seeking: Seek playback when clicked: top ruler; Audio > Seeking: Seek playback when clicked: empty areas of tracks; Audio > Seeking: Seek playback when clicked: empty area below tracks; Audio > Seeking: Seek playback when clicked: media items; Audio > Seeking: Seek on loop point change; Audio > Seeking: Only when repeat is enabled; Audio > Seeking: Seek playback on item move/size/fade adjustment; Audio > Seeking: Playback position follows project timebase (time or beats) when changing tempo. |
| `selitemtop` | 0 |  | Draws selected items in front of the others. |
| `showctinmix` | 1 |  | Mixer option. Not documented. |
| `showlastundo` | 1 |  | Controls: General > Undo: Show last undo point in menu bar. |
| `showmaintrack` (project) | 0 |  | Shows the master in the track list (project). |
| `showpeaks` | 3 |  | Controls: Appearance > Peaks/Waveforms: Display peaks; Appearance > Peaks/Waveforms: Display while recording; Appearance > Peaks/Waveforms: Only display peaks for selected tracks; Appearance > Peaks/Waveforms: Only display peaks for tracks and items that are soloed or not muted; Appearance > Peaks/Waveforms: Draw faint peaks in folder tracks; Appearance > Peaks/Waveforms: Display high-resolution spectrogram when zoomed-in and spectrogram view; Media > Peaks Generation: Automatically rebuild peaks if necessary when enabling loudness/spectral/spectrogram; Media > Peaks Generation: Do not generate any enhanced peaks when in plain peaks view (faster); Media > Peaks Generation: Do not generate spectral peaks unless in spectral peaks view; Media > Peaks Generation: Do not generate spectrogram peaks unless spectrogram enabled. |
| `showpeaksbuild` | 1 |  | Controls: Media > Peaks Generation: Show status window while building peaks. |
| `showrecitems` | 1 |  | Controls: Audio > Recording: Show preview of recording items while recording, update frequency. |
| `silenceflags` (project) | 0 |  | Auto-bypass FX (project). |
| `silencethreshdb` (project) | -100 |  | Auto-bypass FX: threshold, in dB (project). |
| `slidermaxv` | 12 |  | Controls: Appearance > Track Control Panels: Volume fader range: maximum (dB). |
| `sliderminv` | -72 |  | Volume fader range: minimum, in dB. |
| `slidershex` | -1 |  | Controls: Appearance > Track Control Panels: Volume fader shape. |
| `smmaxsz` | 6 |  | Controls: Appearance > Media Items: Maximum stretch marker handle size (pixels). |
| `smmaxsz_pct` | 12 |  | Controls: Appearance > Media Items: Maximum stretch marker handle size (% of take height). |
| `smoothseek` | 0 |  | Controls: Audio > Seeking: Do not change playback position immediately when seeking (smooth seek). |
| `smoothseekmeas` | 1 |  | Smooth seek: number of measures. |
| `snapextrad` | 2 |  | Gap between items kept by "Snap media items apart", in seconds. |
| `snapextraden` | 0 |  | Snap media items apart: enabled. |
| `solodimdb10` | -180 |  | Controls: Audio > Mute/Solo: Solo in front dimming (dB). |
| `solodimen` | 0 |  | Solo in front (Options menu). |
| `soloip` | 1 |  | Controls: Audio > Mute/Solo: Pre-fader sends survive their track being muted; Audio > Mute/Solo: Pre-fader hardware outputs survive their track being muted/unsoloed; Audio > Mute/Solo: Solos default to in-place solo (alt+click for ignore-routing solo); Audio > Mute/Solo: Unsolo parent/hardware sends when a soloed-in-place track sends to another soloed track; Audio > Mute/Solo: Solo via dedicated solo bus (master outputs can be configured with respect to bus); Audio > Mute/Solo: Apply master fader/mute to solo bus; Audio > Mute/Solo: Ignore solo on child tracks when parent is soloed. |
| `specedit_compratio` | 1 |  | Controls: Editing Behavior > Spectral Edits: Compression ratio. |
| `specedit_compthresh` | 1 |  | Controls: Editing Behavior > Spectral Edits: Compression threshold (dB). |
| `specedit_fadehi` | 0 |  | Controls: Editing Behavior > Spectral Edits: High frequency fade (%). |
| `specedit_fadein` | 0 |  | Controls: Editing Behavior > Spectral Edits: Fade-in (%). |
| `specedit_fadelow` | 0 |  | Controls: Editing Behavior > Spectral Edits: Low frequency fade (%). |
| `specedit_fadeout` | 0 |  | Controls: Editing Behavior > Spectral Edits: Fade-out (%). |
| `specedit_fftsize` | 1024 |  | Controls: Editing Behavior > Spectral Edits: Default FFT size for take processors. |
| `specedit_flags` | 0 |  | Controls: Editing Behavior > Spectral Edits: Solo new spectral edits. |
| `specedit_gain` | 1 |  | Controls: Editing Behavior > Spectral Edits: Gain (dB). |
| `specedit_gatefloor` | 0 |  | Spectral edits: gate floor. |
| `specedit_gatethresh` | 0 |  | Spectral edits: gate threshold. |
| `specover_alpha` | 192 |  | Opacity of the spectrogram over the waveform. |
| `specpeak_alpha` | 192 |  | Opacity of spectral waveforms. |
| `specpeak_bv` | 96 |  | Spectral waveforms: brightness. |
| `specpeak_ftp` | 1 |  | Spectral waveforms: curve of colors. |
| `specpeak_hueh` | 1.585 |  | Spectral waveforms: color of high frequencies. |
| `specpeak_huel` | 0.513 |  | Spectral waveforms: color of low frequencies. |
| `specpeak_lo` | 0 |  | Spectral waveforms: options. |
| `specpeak_na` | 4 |  | Spectral waveforms: colors of noise. |
| `splash` | see control |  | Show splash screen on startup. Controls: General: Show splash screen on startup. |
| `splash2` | see control |  | Show load status while loading projects. Controls: Project: Show load status and splash while loading projects. |
| `splash_options` | see control |  | Bit 1: unload projects in background when quitting. Controls: General: Unload projects in background when quitting. |
| `splashanim` | see control |  | Skip the animation of the splash screen. Controls: General: Skip animation. |
| `splashimage` | not read |  | Custom splash screen image. |
| `splitautoxfade` | 0 | **16424** | Bits of automatic fades, see Project > Item Fade Defaults. 32 follows edits of the default fade length. Controls: Project > Item Fade Defaults: Default fade-in/fade-out; Project > Item Fade Defaults: Imported media items: fades; Project > Item Fade Defaults: Recorded media items: fades; Project > Item Fade Defaults: Recorded media items: crossfade; Project > Item Fade Defaults: Split media items: fades; Project > Item Fade Defaults: Split media items: crossfade; Project > Item Fade Defaults: Fixed lane comp areas: fades; Project > Item Fade Defaults: 'Trim content behind media edits' enabled; Project > Item Fade Defaults: 'Trim content behind razor edits' enabled; Project > Item Fade Defaults: Limit split-created fade/crossfade; Project > Item Fade Defaults: Right-click on crossfade sets fade shape for only one side of the crossfade (shift toggles); Project > Item Fade Defaults: Apply fade-in/fade-out/crossfade preferences to MIDI items; Editing Behavior: Crossfades stay together during fade edits when trim content behind media items is enabled. |
| `splitmaxpix` | 50 |  | Controls: Project > Item Fade Defaults: Limit split-created fade/crossfade to (pixels). |
| `stopendofloop` | 0 |  | Controls: Audio > Playback: Stop playback at end of loop if repeat is disabled. |
| `stopprojlen` | 1 | **0** | Stops at the end of the project (Audio > Playback). Controls: Audio > Playback: Stop/repeat playback at end of project. |
| `stretchmarkerfade` | 2.5 |  | Controls: Project > Item Fade Defaults: Default stretch marker fade size (ms). |
| `syncsmpmax2` | 14 |  | Controls: Audio > Buffering: Allow live FX multiprocessing: CPUs. |
| `syncsmpuse` | 1 |  | Controls: Audio > Buffering: Allow live FX multiprocessing. |
| `tabtotransflag` | 0 |  | Controls: Editing Behavior: Tab through MIDI notes; Editing Behavior: Treat media item edges as transients. |
| `takelanes` | 1032 |  | Controls: Audio > Loop/Lane Recording: When new recording can add lanes, record into an existing lane if there is space; Audio > Loop/Lane Recording: When auto-punch recording into a fixed lane track, add the whole recording; Editing Behavior > Fixed Lane Comping: Media item edge edits in comping lane can expand media items in source lane; Editing Behavior > Fixed Lane Comping: Allow comping empty track space when: clicking source lane; Editing Behavior > Fixed Lane Comping: Allow comping empty track space when: editing comp area edge; Editing Behavior > Fixed Lane Comping: Allow comping empty track space when: changing source lane via action; Editing Behavior > Fixed Lane Comping: Comping MIDI items creates pooled copies. |
| `tcpalign` | 1 | **769** | Controls: Appearance: Limit TCP spacer height to lane size; Appearance > Track Control Panels: Align TCP controls when track icons or fixed item lanes are used; Appearance > Track Control Panels: Folder collapse button cycles track heights; Appearance > Track Control Panels: Fixed lane collapse button changes display; Editing Behavior > Mouse: Reordering tracks via mouse drag, create folder if. |
| `tcpuiflag` (project) | 0 |  | Option of the track panels (project). Not documented. |
| `templateditcursor` | 0 |  | Moves the edit cursor when a track template is inserted. |
| `templateoptions` | 0 |  | Options of track templates. |
| `tempoenvmax` | 280 |  | Controls: Editing Behavior > Envelope Display: Default tempo envelope range: maximum (bpm). |
| `tempoenvmin` | 40 |  | Controls: Editing Behavior > Envelope Display: Default tempo envelope range: minimum (bpm). |
| `tempoenvsnap` | 0 |  | Controls: Editing Behavior > Envelope Display: Default tempo envelope snap. |
| `tempoenvtimelock` (project) | 1 |  | Timebase of the tempo envelope (project). |
| `textflags` | 0 |  | Controls: Appearance: Draw vertical text bottom-up. |
| `threadpr` | see control |  | Controls: Audio > Buffering: Thread priority. |
| `timebaseextra` (project) | 0 |  | Other timebase options (project). |
| `timeseledge` | 0 |  | Controls: Appearance: Solid edge on time selection highlight; Appearance: Solid edge on loop selection. |
| `tinttcp` | 1537 |  | Controls: Appearance > Media Items: Automatically color any recording pass that adds takes or lanes; Appearance > Media Items: Automatically color any media items that share pooled MIDI events; Appearance > Media Items: Faster/less precise item background display (requires theme reload). |
| `titlebarreghide` | 0 | **4** | Bits of the main title bar. 4 is set once REAPER is registered, its exact effect is not documented. |
| `tooltipdelay` | 200 |  | Tooltip delay, in milliseconds. |
| `tooltips` | 0 |  | Controls: Appearance: Tooltips: UI elements; Appearance: Tooltips: items/envelopes; Appearance: Tooltips: envs on hover; Appearance: Peak and loudness value when mouse is over media item. |
| `toppane` (project) | 86 |  | Height of the ruler, in pixels (project). State of the window, not compared. |
| `toppane_alt` (project) | 86 |  | Second height of the ruler, in pixels (project). State of the window, not compared. |
| `trackgapmax` | 16 |  | Controls: Appearance: Visual track spacer size (pixels). |
| `trackitemgap` | 4 |  | Controls: Appearance: Vertical space at bottom of track (pixels). |
| `trackselonmouse` | 1 |  | Controls: Editing Behavior > Mouse: Mouse click on volume/pan faders and track controls changes track selection; Editing Behavior > Mouse: Mouse click/edit in arrange view: selects track; Editing Behavior > Mouse: Mouse click/edit in arrange view: sets target track for insert/paste. |
| `transflags` | 0 |  | Controls: Editing Behavior > Mouse: Mousewheel moves transport time selection by beats (alt toggles). |
| `transientsensitivity` | 0.5 |  | Transient detection: sensitivity, 0 to 1. |
| `transientthreshold` | -24 |  | Transient detection: threshold, in dB. |
| `transport_dock` | not read | **1** | The transport is docked. |
| `transport_dock_pos` | not read | **3** | Position of the docked transport. |
| `transport_vis` | not read | **0** | The transport is visible. |
| `trimmidionsplit` | 1 |  | Controls: Media > MIDI: Allow trim of MIDI items when splitting (does not apply to pooled MIDI); Media > MIDI: Chase CC/PC; Media > MIDI: Pool MIDI source data when pasting or duplicating media items. |
| `uiscale` | 1 | **1.1** | Scale of the panels (Advanced UI/system tweaks). |
| `undomask` | 3 |  | Controls: General > Undo: Include selection: item; General > Undo: Include selection: track; General > Undo: Include selection: envelope point; General > Undo: Include selection: time; General > Undo: Include selection: cursor position; General > Undo: Include selection: MIDI events; General > Undo: When approaching full undo memory, keep newest undo states. |
| `undomaxmem` | 256 |  | Controls: General > Undo: Maximum undo memory use (MB). |
| `unselitem_tintalpha` | 2 |  | Tint strength of the items that are not selected. |
| `usedxplugs` | 1 |  | Loads DirectX plug-ins (Windows only). |
| `useinnc` | 0 |  | Controls: Audio: Input channel name aliasing/remapping; Audio: Output channel name aliasing/remapping. |
| `userewire` | 1 |  | Loads ReWire (Windows and macOS only). |
| `verchk` | 1 | **0** | Controls: General: Automatically check for new versions of REAPER on startup. |
| `vgrid` | see control |  | Controls: Appearance > Ruler/Grid: Divide arrange view vertically when ruler displays time, frames, or samples; Appearance > Ruler/Grid: Divide arrange view vertically when ruler displays beats; Appearance > Ruler/Grid: Reset grid labels and shading at the start of each region. |
| `video_colorspace` | 263171 |  | Controls: Media > Video: Output; Media > Video: Display low-resolution audio peaks for video items; Media > Video: Video window follows edits; Media > Video: When moving audio items, seek video frame to; Media > Video: Auto-rotate videos and images with orientation tags on import; Media > Video: Use standard edit control for video code editor (for accessibility, lacks many features). |
| `video_decprio` | `vlc ffmpeg` |  | Controls: Media > Video: Video decoder priority. |
| `video_defimglen` | 1000 |  | Controls: Media > Video: Still image default length (ms). |
| `video_delayms` | 0 |  | Controls: Media > Video: Video output delay (ms). |
| `viewadvance` | 3 |  | Controls: Audio > Playback: Scroll view to edit cursor on stop; Audio > Recording: Scroll arrange view while recording (if enabled for playback in options menu). |
| `volenvrange` | 2 |  | Controls: Project > Track/Send Defaults: Scaling for new volume envelopes: fader; Editing Behavior > Envelope Display: Volume envelope range. |
| `vscrollflag` | 0 |  | Controls: Appearance > Zoom/Scroll/Offset: Limit horizontal zoom/scroll to project start; Appearance > Zoom/Scroll/Offset: Vertical scroll step: unit; Appearance > Zoom/Scroll/Offset: Disable mousewheel vertical zoom for tracks that are pinned in arrange view. |
| `vscrollstep` | 0.5 |  | Controls: Appearance > Zoom/Scroll/Offset: Vertical scroll step (% of track height). |
| `vscrollstep2` | 0.1 |  | Controls: Appearance > Zoom/Scroll/Offset: Vertical scroll step (% of arrange view height). |
| `vst_scan` | 0 |  | Controls: Plug-ins > VST: Scan new/updated plug-ins on startup. |
| `vstfolder_settings` | 2 |  | Options of the folders of VST plug-ins. |
| `vstfullstate` | 837 | **25413** | Options of VST plug-ins, one bit for each. Bits 8192 and 16384 were set by REAPER after a scan and not by a choice in the preferences. Controls: Plug-ins: Preserve pin mappings when loading presets; Plug-ins > Compatibility: Pre-zero plug-in output buffers; Plug-ins > Compatibility: Disable saving full plug-in state (not recommended, set minimal undo for the plug-in instead); Plug-ins > VST: Default VST to generic UI (instead of plug-in UI); Plug-ins > VST: Knob mode; Plug-ins > VST: Don't flush synthesizer plug-ins on stop/reset; Plug-ins > VST: Don't send note-offs or pitch reset messages on stop/reset; Plug-ins > VST: Inform plug-ins of offline rendering state; Plug-ins > VST: Bypass audio while opening plug-in config window (good for some non-threadsafe VSTs); Plug-ins > VST: UAD-1 synchronous mode (reduces CPU munch) - requires anticipative FX disabled; Plug-ins > VST: Allow complete unload of VST plug-ins (reduces memory use, but may not be compatible); Plug-ins > VST: Parameter automation notifications. |
| `vstpath` | see control | **`~/.vst;~/.vst3;/usr/lib/vst3`** | VST plug-in paths. Controls: Plug-ins > VST: VST plug-in paths. |
| `vuclipstick` | 1 |  | Controls: Appearance > Track Meters: Sticky clip indicators. |
| `vudecay` | 120 | **40** | Controls: Appearance > Track Meters: Meter decay (dB/sec). |
| `vumaxvol` | 6 |  | Controls: Appearance > Track Meters: Meter maximum value (dB). |
| `vuminvol` | -62 |  | Controls: Appearance > Track Meters: Meter minimum value (dB). |
| `vuupdfreq` | 30 |  | Controls: Appearance > Track Meters: Meter update frequency (Hz). |
| `vzoom2` (project) | 6 |  | Vertical zoom (project). Controls: Project > Track/Send Defaults: Track height in new projects. |
| `vzoom3` (project) | 6 |  | Vertical zoom with decimals (project). Controls: Project > Track/Send Defaults: Track height in new projects. |
| `vzoommode` | 0 | **3** | Controls: Appearance > Zoom/Scroll/Offset: Vertical zoom center. |
| `warnmaxram64` | 0 |  | Controls: General: Warn when REAPER's memory use reaches (MB). |
| `windowflags` | 0 |  | Bits of options of windows, such as those that can stay open. |
| `wiring_options` | 0 |  | Display of the track wiring diagram. |
| `wnd_state` | not read |  | State of the main window: normal, maximized or full screen. |
| `workbehvr` | -1 |  | Controls: Audio > Buffering: Behavior. |
| `workbuffxuims` | 200 |  | Controls: Audio > Buffering: Media buffer size when per-take FX UI open (ms). |
| `workbufmsex` | 1200 |  | Controls: Audio > Buffering: Media buffer size (ms). |
| `workrender` | 17 |  | Controls: Audio > Buffering: Disable media buffering for tracks with open MIDI editors (recommended); Audio > Buffering: Disable media buffering for tracks that are selected; Audio > Buffering: Anticipative FX processing - superior multiprocessing and lower interface latencies; Audio > Buffering: Allow on tracks without FX (may give higher multiprocessor utilization); Audio > Buffering: Allow on tracks with open MIDI editors (will increase MIDI preview latency); Audio > Buffering: Allow on tracks in touch/latch/write automation mode; Audio > Rendering: Allow anticipative FX processing when rendering (better multiprocessing); Audio > Rendering: Limit apply FX/render stems to realtime (good for some plug-ins); Audio > Rendering: Process all tracks during stem render (some hardware-based plugins may need this); Audio > Rendering: Render tails when: stems for full project; Audio > Rendering: Render tails when: stems for time selection; Audio > Rendering: When freezing, render the entire track length if there are track or per-take FX; Audio > Rendering: Include tail when freezing entire tracks; Audio > Rendering: Freeze muted items into muted silent items. |
| `workthreads` | 14 |  | Number of audio threads, when it is not automatic (Audio > Buffering). Controls: Audio > Buffering: Auto-detect the number of needed audio processing threads. |
| `zoommode` | 0 | **3** | Controls: Appearance > Zoom/Scroll/Offset: Horizontal zoom center. |
| `zoomshowarm` | 1 |  | Controls: Audio > Recording: Always show full track control panel on armed tracks. |

"See control" is a key that REAPER only has in the file: its default is the one of the control in [Preferences](README.md#preferences). "Not read" is the same for a key without a control on these pages: its default was not captured. "(project)" is a variable of the open project, whose default comes from the project settings.

## Settings of prefs.ini without a control

| Section | Key | Default | Mine | Description |
|---|---|---|---|---|
| `[reaper]` | `dockermode1` | not known | **1** | position of docker 1, which has the mixer (0: bottom, 1: left, 2: top, 3: right) |
| `[reaper]` | `dockermode2` | not known | **2** | position of docker 2, which has the control bar |
| `[reaper]` | `saveFlags` | 0 | **1** | 1: "Create subdirectory for project" is checked when saving a new project (default: 0) |
| `[midiedit]` | `dock` | not known | **1** | open the piano roll in a docker |
| `[midiedit]` | `lane0` | not known | **0 -1 0** | lane at the bottom, -1: velocity, and its height, 0: hidden |
| `[midiedit]` | `numlanes` | not known | **1** | number of lanes |
| `[midiedit]` | `lastvelhand` | not known | **0** | 0: hide the velocity handles of the notes |
| `[midiedit]` | `lastvelnum` | not known | **1** | 1: show the velocity numbers on the notes |
| `[midiedit]` | `uselastlen` | not known | **1** | new notes have the length of the last selected one |
| `[REAPERdockpref]` | `mixer` | not known | **0.5 1** | the mixer is in docker 1, on the left, 0.5: its order in the tabs |
