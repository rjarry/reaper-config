# Preferences: General

[Index](../README.md)

- [General](#general)
  - [Advanced UI/system tweaks](#advanced-uisystem-tweaks)
- [General > Undo](#general--undo)
- [General > Paths](#general--paths)
- [General > Keyboard/Multitouch](#general--keyboardmultitouch)

## General

| Setting | Default | Mine | Key (bit) | Description |
|---|---|---|---|---|
| Language | &lt;prompt on load> |  |  | Choose language from installed languages (you must quit and restart REAPER for language changes to take effect. Choices: English [US] - default; &lt;prompt on load>. |
| Open project(s) on startup | Last project tabs | **New project, ignore default template** | `loadlastproj` | Select the project(s) to open on startup. Override this option by holding Shift (new project, default template) or Ctrl+Shift (empty project) while starting up. Choices: Last active project; Last project tabs; New project; New project, ignore default template; Prompt. |
| Automatically check for new versions of REAPER on startup | on | **off** | `verchk` | Deselect this option to prevent REAPER checking for new program updates once per day via the internet. |
| Create new project tab when opening media from explorer/finder | on |  | `multinst` (4) | When opening a REAPER project directly from the system file explorer/finder, the current project can be replaced, or a new project tab created. |
| Show splash screen on startup | on |  | `splash` (1) | Displays the splash screen and REAPER logo when the application starts. |
| Skip animation | on |  | `splashanim` (1) | Skips the REAPER logo animation and potentially slightly reduces startup time. |
| Check for multiple instances when launching | on |  | `multinst` (2) | *When REAPER is already running, asks whether to use that instance instead of starting a second one.* |
| When launching with project/media | on |  | `multinst` (1) | *Does the same check when REAPER is started by opening a project or a media file.* |
| Maximum projects in recent project list | 50 |  | `maxrecent` | The number of projects displayed in the "Recent Projects" menu and prompt can be limited. |
| Warn when REAPER's memory use reaches (MB) | 0 |  | `warnmaxram64` | Warn when REAPER's memory use exceeds the amount listed. Recommended values are 1800 for 32-bit, 0 (disabled) for 64-bit. |
| Prevent OS screensaver/screen blanking when audio is active or when rendering | off |  | `audiocloseinactive_linux` (128) | If enabled, REAPER will request that the OS not blank the screen or show any screensaver when REAPER is using an audio device, or when rendering. |
| Auto-increment filename suffix | -001 |  |  | When rendering or converting files, filename collisions may be resolved by adding a suffix to the filename. |
| Ensure auto-incremented filenames have a higher number than all similarly named files | off |  | `renderclosewhendone` (8388608) | If myfile_001 and myfile_003 already exist, enable this setting to auto-increment myfile as myfile_004 instead of myfile_002. |
| Treat _ and - as interchangeable when auto-incrementing | on |  | `renderclosewhendone` (16777216) | If the auto-increment suffix is _001, enable this setting to auto-increment myfile-001 as myfile_002 instead of myfile-001_001. |
| Unload projects in background when quitting | off |  | `splash_options` (1) | If enabled, projects will be unloaded in background on exit. REAPER may continue to use CPU and memory during this time. |

Options of the "Language pack options" button:

| Option | Default | Mine | Description |
|---|---|---|---|
| Include untranslated text after translated text in menus | off |  | *Shows both languages in menus.* |
| Ignore dialog scaling specified by language pack | off |  | *Keeps the normal size of dialogs.* |
| Show tooltip when mouse over translated controls | off |  | *Shows the original text, for translators.* |
| Show ID of control on mouseover | off |  | *Shows internal numbers, for translators.* |

Options of the "Recent project list display" button:

| Option | Default | Mine | Description |
|---|---|---|---|
| Display project title (as set in Project Settings / Notes) | off |  | *The list shows titles.* |
| Display file name | off |  | *The list shows file names.* |
| Display full path | on |  | *The list shows full paths.* |
| Display file name and full path | off |  | *The list shows both.* |
| Add to recent list when loading projects | on |  | *Opening a project adds it to the list.* |
| Add to recent list when using 'Save copy of project' | on |  | *Copies are added to the list.* |
| Remove old project from recent list when using 'Save new version of project' | off |  | *Only keeps the newest version.* |
| Remove missing projects from recent list | off |  | *Removes the projects that no longer exist.* |

### Advanced UI/system tweaks

Window of the "Advanced UI/system tweaks..." button of this page.

| Setting | Default | Mine | Key (bit) | Description |
|---|---|---|---|---|
| Custom splash screen image | (empty) |  | `splashimage` | *PNG shown at startup.* |
| Scale UI elements of track/mixer panels, transport, etc | off | **on** | `uiscale` | *Enables the scale below, on top of the one of the desktop.* |
| UI scale (0.3 to 3) | 1.0 | **1.10** | `uiscale` | *Size of the panels. Themes switch to larger images above some values.* |
| Font size adjustment for theme/arrange/ruler | 1.0 | **1.05** | `fontscaling` | *Size of texts, on top of the scale.* |
| Allow snap/grid/routing windows to stay open | off |  |  | *These windows no longer close when something else is clicked.* |
| Allow keyboard commands even when mouse-editing | off |  | `alwaysallowkb` | *Shortcuts work while a mouse button is held.* |
| Enable IME support | off |  | `linux_ime` | *Allows input methods for languages such as Japanese.* |
| Modal window positioning | Last window position (default) |  |  | *Where dialogs open.* Choices: Last window position (default); Center on current screen; Center on mouse cursor; OS positioning. |

## General > Undo

| Setting | Default | Mine | Key (bit) | Description |
|---|---|---|---|---|
| Maximum undo memory use (MB) | 256 |  | `undomaxmem` | Maximum undo memory (default: 256 MB). Enter 0 to disable the Undo function as well as the prompt to save modified projects on close. |
| Include selection: item | on |  | `undomask` (1) | This option, enabled by default, will create a new undo point each time you select an item. |
| Include selection: track | off |  | `undomask` (16) | This option, disabled by default, will create a new undo point each time you select a track. |
| Include selection: envelope point | off |  | `undomask` (32) | This option, disabled by default, will create a new undo point each time you select an envelope point. |
| Include selection: time | on |  | `undomask` (2) | This option, enabled by default, will create a new undo point each time you create a time selection. |
| Include selection: cursor position | off |  | `undomask` (8) | This option, disabled by default, will create a new undo point each time you move the edit cursor. |
| Include selection: MIDI events | on |  | `undomask` (128) | This option, enabled by default, creates a new undo point each time you change MIDI event selection in the MIDI editor. |
| When approaching full undo memory, keep newest undo states | off |  | `undomask` (4) | If this option is enabled, REAPER will discard the oldest undo points first. If this option is disabled, undo points from in between are removed. |
| Store multiple redo paths when possible (can use a lot of RAM) | off |  | `saveundostatesproj` (256) | Gives you more options when working your way back through the undo history; useful but does use a lot of memory. |
| Save undo history with project files (in .RPP-UNDO file) | off |  | `saveundostatesproj` (1) | Saves undo history in a file with your projects, so you can preserve the history across sessions. Slows down project saves and uses more disk space. |
| Allow load of undo history | on |  | `saveundostatesproj` (4) | Loads the undo history from disk when opening a project. |
| Show last undo point in menu bar | on |  | `showlastundo` (1) | Show the last user action in REAPER's menu bar. Clicking the action will open the undo window. |

## General > Paths

| Setting | Default | Mine | Key (bit) | Description |
|---|---|---|---|---|
| Default path to save new projects | (empty) | **$SONGS** | `defsavepath` | Set the default directory to browse when no project is loaded and you wish to load or save a project file. |
| Default render path | (empty) |  | `defrenderpath` | Set the default directory for rendered files. If blank, the current project directory will be used. |
| Default recording path | (empty) | **~/docs/REAPER** | `defrecpath` | Fallback recording path for all new files, if the project has not previously been saved, and no path is set in file/project settings. |
| Store all peak caches (.reapeaks) in alternate path | off | **on** | `altpeaks` (1) | Alternate path for REAPER peak cache files (.reapeaks). The alternate path may also be used even if not enabled here, see Preferences/Media. |
| Alternate peak cache path | (empty) | **~/.cache/reaper/peaks** | `altpeakspath` | Alternate path for REAPER peak cache files (.reapeaks). The alternate path may also be used even if not enabled here, see Preferences/Media. |
| Use alternate peak cache path for the following paths | (empty) |  | `altpeaksopathlist` | List of paths that will always have their peak cache files placed in the alternate path rather than with the media. Useful for sample libraries etc. |
| Do not copy or move media from the following paths | (empty) |  | `nocopyfrompaths` | List of paths that will not have media copied or moved from (on import if configured, or save-as with copy). Useful for sample libraries etc. |

## General > Keyboard/Multitouch

| Setting | Default | Mine | Key (bit) | Description |
|---|---|---|---|---|
| Commit changes to some edit fields after 1 second of no typing | on |  | `kbd_usealt` (2) | When typing new values in some edit fields, the new value can be committed after 1 second, or only after pressing enter. |
| Use alternate keyboard section when recording | off |  | `kbd_usealt` (1) | You can maintain a separate set of keyboard shortcuts for use only when recording. |
| Prevent ALT key from focusing main menu | off |  | `mousewheelmode` (16) | Prevent pressing/holding the ALT key in the main view from focusing the main menu (suppress the default Windows behavior). |
| Allow space key to be used for navigation in various windows | off |  | `mousewheelmode` (128) | Allows the space key to be used for checkboxes/etc in various windows including the media item properties. |
| When space key is pressed in plug-in text fields, send to main window | off |  | `mousewheelmode` (512) | Allows the space key to be used to start/stop transport (via default binding) when editing plug-in text fields. If enabled, insert a space character using shift+space. |
| Timeout for momentary keyboard section override (ms) | 1000 |  | `kbd_override_len` | When using actions that override keyboard sections momentarily, return to the active keyboard section if no key pressed within this time (default 1000ms) |
| Enable multitouch swipe | on |  | `multitouch` (1) | Enable the multitouch swipe action: two fingers moved together horizontally or vertically. |
| Swipe: reverse | off |  | `multitouch` (64) | Reverse the direction of this gesture. |
| Swipe: suppress inertia | on |  | `multitouch` (8) | Suppress inertia, so that each gesture triggers only one action, rather than a series of actions. |
| Swipe: gearing | 1 |  | `multitouch_swipe_gear` | Scale the magnitude of this gesture. |
| Enable multitouch zoom | on |  | `multitouch` (2) | Enable the multitouch zoom action: two fingers moved closer together (pinch) or farther apart. |
| Zoom: reverse | off |  | `multitouch` (128) | Reverse the direction of this gesture. |
| Zoom: suppress inertia | off |  | `multitouch` (16) | Suppress inertia, so that each gesture triggers only one action, rather than a series of actions. |
| Zoom: gearing | 1 |  | `multitouch_zoom_gear` | Scale the magnitude of this gesture. |
| Enable multitouch rotate | on |  | `multitouch` (4) | Enable the multitouch rotate action: rotate one finger around another stationary finger. |
| Rotate: reverse | off |  | `multitouch` (256) | Reverse the direction of this gesture. |
| Rotate: suppress inertia | off |  | `multitouch` (32) | Suppress inertia, so that each gesture triggers only one action, rather than a series of actions. |
| Rotate: gearing | 1 |  | `multitouch_rotate_gear` | Scale the magnitude of this gesture. |
| Ignore scroll after multitouch gesture (ms) | 100 |  | `multitouch_ignorewheel_ms` | Ignore mousewheel messages for a short time after a multitouch gesture is seen. |
| Ignore new gesture after multitouch gesture (ms) | 100 |  | `multitouch_ignore_ms` | Ignore multitouch gestures of a different type for a short time after a multitouch gesture is seen. |
| Reverse vertical scroll | off |  | `multitouch` (512) | Reverse the direction of the vertical scroll (standard mousewheel). |
| Reverse horizontal scroll | off |  | `multitouch` (1024) | Reverse the direction of the horizontal scroll (horizontal mousewheel). |
