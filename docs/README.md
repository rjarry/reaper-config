# REAPER settings reference

All the settings of REAPER 7.86 for Linux, with their default value and mine.

- **Default** is what REAPER shows with an empty configuration folder.
- **Mine** is what it shows with my configuration, which `make install` of this repository sets up. The extension `reaper_logic.so` and the startup script were not loaded. It is only given, in bold, when it differs from the default.
- Names are the ones of the interface. A number after a key is the bit of this option in the value of the key. Some options are inverted: the bit is set when the box is not checked.
- The values were read from the program itself, in both configurations.
- **Descriptions**: in [Preferences](#preferences) they are the help texts that REAPER shows at the bottom of the window. The ones in italics are mine, where REAPER has none. In the other sections, action names, theme colors and theme parameters have the texts of REAPER, sometimes with an addition, and the rest is mine.
- `$SONGS` is the folder of the songs, see `Makefile`.

This is a snapshot: it does not change when `prefs.ini` and the other files do.

## Files

- [My changes](my-changes.md): all the options that I changed.
- [My shortcuts](my-shortcuts.md): all the shortcuts that I changed.
- [Options menu](options-menu.md): the menu, with the snap/grid, locking, metronome, peaks and timecode windows.
- [Project settings](project-settings.md): the settings saved in each project.
- [Mouse modifiers](mouse-modifiers.md): behavior of each mouse gesture, and the ones available.
- [Menus and toolbars](menus-toolbars.md): the menus and toolbars that can be customized.
- [Variables of reaper.ini](reaper-ini.md): keys of the configuration file.

## Preferences

Options > Preferences (Ctrl+P), in the order of its pages.

- [Preferences: General](preferences/general.md)
  - [General](preferences/general.md#general)
    - [Advanced UI/system tweaks](preferences/general.md#advanced-uisystem-tweaks)
  - [General > Undo](preferences/general.md#general--undo)
  - [General > Paths](preferences/general.md#general--paths)
  - [General > Keyboard/Multitouch](preferences/general.md#general--keyboardmultitouch)
- [Preferences: Project](preferences/project.md)
  - [Project](preferences/project.md#project)
  - [Project > Backups](preferences/project.md#project--backups)
  - [Project > Track/Send Defaults](preferences/project.md#project--tracksend-defaults)
  - [Project > Item Fade Defaults](preferences/project.md#project--item-fade-defaults)
  - [Project > Item Loop Defaults](preferences/project.md#project--item-loop-defaults)
- [Preferences: Audio](preferences/audio.md)
  - [Audio](preferences/audio.md#audio)
  - [Audio > Device](preferences/audio.md#audio--device)
  - [Audio > MIDI Inputs](preferences/audio.md#audio--midi-inputs)
  - [Audio > MIDI Outputs](preferences/audio.md#audio--midi-outputs)
  - [Audio > Buffering](preferences/audio.md#audio--buffering)
    - [Advanced disk I/O options](preferences/audio.md#advanced-disk-io-options)
  - [Audio > Mute/Solo](preferences/audio.md#audio--mutesolo)
  - [Audio > Playback](preferences/audio.md#audio--playback)
  - [Audio > Scrub/Jog](preferences/audio.md#audio--scrubjog)
  - [Audio > Seeking](preferences/audio.md#audio--seeking)
  - [Audio > Recording](preferences/audio.md#audio--recording)
  - [Audio > Loop/Lane Recording](preferences/audio.md#audio--looplane-recording)
  - [Audio > Rendering](preferences/audio.md#audio--rendering)
- [Preferences: Appearance](preferences/appearance.md)
  - [Appearance](preferences/appearance.md#appearance)
  - [Appearance > Ruler/Grid](preferences/appearance.md#appearance--rulergrid)
  - [Appearance > Media Items](preferences/appearance.md#appearance--media-items)
  - [Appearance > Media Item Buttons](preferences/appearance.md#appearance--media-item-buttons)
  - [Appearance > Peaks/Waveforms](preferences/appearance.md#appearance--peakswaveforms)
  - [Appearance > Fades/Crossfades](preferences/appearance.md#appearance--fadescrossfades)
  - [Appearance > Track Control Panels](preferences/appearance.md#appearance--track-control-panels)
  - [Appearance > Track Meters](preferences/appearance.md#appearance--track-meters)
  - [Appearance > Zoom/Scroll/Offset](preferences/appearance.md#appearance--zoomscrolloffset)
  - [Appearance > Envelope Colors](preferences/appearance.md#appearance--envelope-colors)
- [Preferences: Editing Behavior](preferences/editing.md)
  - [Editing Behavior](preferences/editing.md#editing-behavior)
    - [Transient detection](preferences/editing.md#transient-detection)
  - [Editing Behavior > Envelope Display](preferences/editing.md#editing-behavior--envelope-display)
  - [Editing Behavior > Automation](preferences/editing.md#editing-behavior--automation)
  - [Editing Behavior > Media Item Locking](preferences/editing.md#editing-behavior--media-item-locking)
  - [Editing Behavior > Automation Items](preferences/editing.md#editing-behavior--automation-items)
  - [Editing Behavior > Fixed Lane Comping](preferences/editing.md#editing-behavior--fixed-lane-comping)
  - [Editing Behavior > Mouse](preferences/editing.md#editing-behavior--mouse)
  - [Editing Behavior > Mouse Modifiers](preferences/editing.md#editing-behavior--mouse-modifiers)
  - [Editing Behavior > MIDI Editor](preferences/editing.md#editing-behavior--midi-editor)
  - [Editing Behavior > Spectral Edits](preferences/editing.md#editing-behavior--spectral-edits)
- [Preferences: Media](preferences/media.md)
  - [Media](preferences/media.md#media)
  - [Media > MIDI](preferences/media.md#media--midi)
  - [Media > Peaks Generation](preferences/media.md#media--peaks-generation)
  - [Media > Video](preferences/media.md#media--video)
  - [Media > Import](preferences/media.md#media--import)
- [Preferences: Plug-ins](preferences/plugins.md)
  - [Plug-ins](preferences/plugins.md#plug-ins)
  - [Plug-ins > Compatibility](preferences/plugins.md#plug-ins--compatibility)
  - [Plug-ins > VST](preferences/plugins.md#plug-ins--vst)
  - [Plug-ins > LV2/CLAP](preferences/plugins.md#plug-ins--lv2clap)
  - [Plug-ins > ARA](preferences/plugins.md#plug-ins--ara)
  - [Plug-ins > ReaScript](preferences/plugins.md#plug-ins--reascript)
  - [Plug-ins > Extensions](preferences/plugins.md#plug-ins--extensions)
- [Preferences: other pages](preferences/other.md)
  - [Control/OSC/web](preferences/other.md#controloscweb)
  - [External Editors](preferences/other.md#external-editors)
  - [Customization list](preferences/other.md#customization-list)

## Themes

- [Theme colors, modes and fonts](themes/colors.md): values of the theme file.
- [Theme parameters](themes/parameters.md): settings of the theme adjuster.
- [Theme images](themes/images.md): images that a theme can replace.
- [Layout elements](themes/layout.md): elements placed by a theme with WALTER.
- [Windows, menus and dialogs](themes/window-colors.md): colors and settings of the Linux window library.

## Actions

Actions > Show action list (?). Every action can have shortcuts, MIDI or OSC messages, toolbar buttons and menu entries. The name of an action is its description in REAPER, there is no other one. "State" is given for actions that turn something on or off. My shortcuts are in `reaper-kb.ini`.

The sections "Main (alt recording)" and "Main alt-1" to "Main alt-16" have the same actions as Main, with their own shortcuts, and are not repeated.

- [Actions: tracks](actions/main/track.md)
- [Actions: tracks by number](actions/main/track-numbers.md)
- [Actions: items and takes](actions/main/items.md)
- [Actions: automation and envelopes](actions/main/automation.md)
- [Actions: groups and selection sets](actions/main/groups.md)
- [Actions: time, transport and markers](actions/main/time.md)
- [Actions: interface](actions/main/interface.md)
- [Actions: other](actions/main/other.md)
- [Extension actions: SWS](actions/extensions/sws.md)
- [Extension actions: SWS/S&M](actions/extensions/sws-s-m.md)
- [Extension actions: Xenakios/SWS](actions/extensions/xenakios-sws.md)
- [Extension actions: SWS/BR](actions/extensions/sws-br.md)
- [Extension actions: others](actions/extensions/others.md)
- [Actions: MIDI Editor](actions/midi-editor.md)
- [Actions: MIDI Event List Editor](actions/midi-event-list-editor.md)
- [Actions: MIDI Inline Editor](actions/midi-inline-editor.md)
- [Actions: Media Explorer](actions/media-explorer.md)
