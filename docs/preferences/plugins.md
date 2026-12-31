# Preferences: Plug-ins

[Index](../README.md)

- [Plug-ins](#plug-ins)
- [Plug-ins > Compatibility](#plug-ins--compatibility)
- [Plug-ins > VST](#plug-ins--vst)
- [Plug-ins > LV2/CLAP](#plug-ins--lv2clap)
- [Plug-ins > ARA](#plug-ins--ara)
- [Plug-ins > ReaScript](#plug-ins--reascript)
- [Plug-ins > Extensions](#plug-ins--extensions)

## Plug-ins

| Setting | Default | Mine | Key (bit) | Description |
|---|---|---|---|---|
| Automatically resize FX windows: up | on |  | `fxresize` (1) | When showing a plugin that is too big to fit in the FX chain window, automatically make the window bigger. |
| Automatically resize FX windows: down | on |  | `fxresize` (2) | When showing a plugin that is smaller than the FX chain window, automatically make the window smaller. |
| Auto-float UI for FX created via FX browser | off |  | `fxfloat_focus` (4) | Automatically float FX UI windows when creating FX via the FX browser. |
| Auto-float UI for FX created via right-click menu | on |  | `fxfloat_focus` (128) | Automatically open the FX GUI when adding an FX using a right-click menu (e.g. track FX button). |
| Auto-open UI after drag/drop entire FX chain | on |  | `fxfloat_focus` (8388608) | Opens the destination FX chain UI when duplicating entire FX chain by dragging track/item FX button. |
| Auto-open FX browser when opening empty FX chain | on |  | `fxfloat_focus` (8) | When opening an empty FX chain, automatically show the add-FX window. |
| Hide chain until added | on |  | `fxfloat_focus` (524288) | Do not show the empty FX chain when showing the add-FX window. |
| FX chain positioning | Cascade |  | `fxfloat_focus` | Where to position newly-created FX chain windows (default is to cascade). Modal default is configured in Preferences/General: Advanced. Choices: Cascade; Automatic; Modal default. |
| Floating FX positioning | Cascade |  | `fxfloat_focus` | Where to position newly-created floating FX windows (default is to cascade). Modal default is configured in Preferences/General: Advanced. Choices: Cascade; Automatic; Modal default. |
| Auto-dock new FX chain windows | off |  | `fxfloat_focus` (16) | Automatically dock newly created FX chain windows. |
| Only allow one FX chain window at a time | off |  | `fxfloat_focus` (2) | When opening an FX chain window for a track or media item, close any other open FX chain window. |
| Open track FX window on track selection change | off |  |  | When changing track selection, automatically open the newly selected track's FX chain window. |
| Only if any FX window is open | off |  |  | When changing track selection, if there is already an FX chain window open, automatically open the newly selected track's FX chain. |
| Only allow one FX floating at a time | off |  | `fxfloat_focus` (16777216) | When enabled, closes any existing floating FX windows before opening a new window. |
| Exclude monitoring FX | off |  |  | Exclude monitoring FX from single-floating-FX mode, allowing monitoring FX windows to remain open. |
| Exclude master track FX | off |  |  | Exclude master track FX from single-floating-FX mode, allowing master FX windows to remain open. |
| One per track | off |  |  | Allow multiple floating FX, but only one per track/context. |
| Automatically foreground floating window, if open, when selecting FX in the FX chain | on |  | `fxfloat_focus` (1) | When selecting FX in the FX chain that has a floating FX window, focus that floating FX window. |
| Show FX list on right side of FX chain windows | off |  | `fxfloat_focus` (8192) | Show list of FX (and other UI elements) in the FX chain window on the right side of the window rather than the left. |
| Show FX chain buttons above FX list | off |  | `fxfloat_focus` (16384) | Show FX chain window add/remove buttons above FX list. |
| Show comment field above FX UI | on |  | `fxfloat_focus` (32768) | Show FX comment field above FX UIs in the chain view (the user may edit comments as desired). |
| Show FX state as accessible text in name | off |  | `fxfloat_focus` (1048576) | Include descriptive text in FX names for parallel/offline/bypassed FX, for improved usability screen readers. |
| Show current track FX in FX button right-click menu | on |  | `fxfloat_focus` (256) | List the current track FX in the FX button right-click menu. Clicking an FX name in the list will float/unfloat that FX window. |
| Do not create undo points when closing FX windows | off |  | `fxfloat_focus` (65536) | Undo points may be added when closing FX windows to catch changes in plug-in state that may not have been reported by the plug-in. |
| Prompt to create routing when inserting new multichannel instruments | on |  | `fxfloat_focus` (4194304) | When inserting instruments that have more than 2 outputs, prompt to create new tracks with routing for these outputs. |
| Preserve pin mappings when loading presets | off |  | `vstfullstate` (8388608) | Prevents pin mappings from being changed by loading (REAPER-native) presets, or default presets, for plug-ins. |
| Only show FX matching filter string | (empty) |  | `def_fx_filtgen` | Specify filter strings here to allow removing specific plug-ins from the FX browser, e.g.: 'NOT ( Cockos VSTi: )' to remove Cockos softsynths. |
| Recently Used list max | 30 |  | `maxrecentfx` | Maximum number of plugins to keep in the "Recently used" list in the add-FX window. |

## Plug-ins > Compatibility

| Setting | Default | Mine | Key (bit) | Description |
|---|---|---|---|---|
| Pre-zero plug-in output buffers | on |  | `vstfullstate` (4) | Clear plug-in output buffers before passing them to the plug-in. Some plug-ins can output occasional uninitialized buffers, which makes bad loud noises. |
| Reduce denormalization from plug-ins (recommended) | on |  | `fxdenorm` (1) | Test all plug-in input and output for denormalized sample values (meaninglessly small values that can cause very high CPU use). |
| Automation rate when interpolating between points (ms) | 0 |  | `fxenvinterp` | Optionally send automation messages more frequently than once per buffer block when interpolating between non-square-shaped envelope points. |
| Disable saving full plug-in state (not recommended, set minimal undo for the plug-in instead) | off |  | `vstfullstate` (1) | Save the plug-in's entire internal state, not just the position of the knobs. Recommended because many plug-ins store additional settings. |

## Plug-ins > VST

| Setting | Default | Mine | Key (bit) | Description |
|---|---|---|---|---|
| VST plug-in paths | ~/.vst;~/.vst3 | **~/.vst;~/.vst3;/usr/lib/vst3** | `vstpath` | Directories to scan for VST plug-ins. Subdirectories will also be scanned. |
| Scan new/updated plug-ins on startup | on |  | `vst_scan` (2) | Scan for new/updated VST plug-ins on startup (recommended). If disabled you can manually re-scan or choose the plug-ins to scan here. |
| Knob mode | Default |  | `vstfullstate` | Set the default VST knob behavior. Almost no plug-ins support this setting. Choices: Default; Circular; Relative; Linear. |
| Default VST to generic UI (instead of plug-in UI) | off |  | `vstfullstate` (32) | Use the generic slider view instead of the VST's custom GUI. You can switch views at any time using the UI button on the plug-in window. |
| Parameter automation notifications | Ignore when plug-in window is not open [default] |  | `vstfullstate` | Set how automation notifications are handled from VST plug-ins. You can also override this per-plugin, most people will want to leave this on the default. Choices: Ignore when plug-in window is not open [default]; Ignore when not from UI thread; Ignore all notifications; Process all notifications. |
| Don't flush synthesizer plug-ins on stop/reset | off |  | `vstfullstate` (128) | Don't inform VSTis that playback has stopped. Most synths (especially arpeggiators) want to know playback has stopped to avoid hanging notes. |
| Don't send note-offs or pitch reset messages on stop/reset | off |  | `vstfullstate` (1048576) | Preserve held notes and current pitch when resetting VSTis. This is probably needed when disabling Preferences/Audio/Playback/Reset MIDI CC/Pitch. |
| Inform plug-ins of offline rendering state | on |  | `vstfullstate` (256) | Some VSTs behave differently when rendering offline (not in realtime).  When deselected,  plugins always think they are online. |
| Bypass audio while opening plug-in config window (good for some non-threadsafe VSTs) | off |  | `vstfullstate` (512) | Some buggy plug-ins crash when the GUI is opened while a different thread is processing audio. This avoids the crash by interrupting audio. |
| UAD-1 synchronous mode (reduces CPU munch) - requires anticipative FX disabled | off |  | `vstfullstate` (16) | Special mode, applied to UAD plugins only, that reduces parallel processing benefits to avoid UAD-1 crashes. |
| Allow complete unload of VST plug-ins (reduces memory use, but may not be compatible) | off |  | `vstfullstate` (4096) | Allow unloading of VST DLLs, which gets them completely out of memory, but also may cause compatibility issues. |

## Plug-ins > LV2/CLAP

| Setting | Default | Mine | Key (bit) | Description |
|---|---|---|---|---|
| LV2 plug-in paths | /usr/lib/lv2;/usr/local/lib/lv2;~/.lv2 | **~/.lv2;/usr/lib64/lv2** | `lv2path_linux` | Directories to scan for LV2 plug-ins. Subdirectories will not be scanned and must be added manually. |
| LV2 names: append (Mono) | on |  | `lv2_opts` (1) | If a LV2 plug-in only outputs a single channel, append (Mono) to the name. |
| LV2 names: append (Xch) | on |  | `lv2_opts` (2) | If a LV2 plug-in outputs more than stereo, append (X channel) to the name. |
| LV2 names: append (MIDI) | on |  | `lv2_opts` (8) | If a LV2 plug-in is MIDI-only, append (MIDI) to the name. |
| LV2 names: append (Maintainer name) | on |  | `lv2_opts` (4) | Append the LV2 plug-in developer/maintainer name, if available. |
| CLAP plug-in paths | /usr/local/lib/clap;/usr/lib/clap;~/.clap;%CLAP_PATH% |  | `clap_path_linux-x86_64` | Directories to scan for CLAP plug-ins. Subdirectories are automatically scanned. |

## Plug-ins > ARA

| Setting | Default | Mine | Key (bit) | Description |
|---|---|---|---|---|
| Enable ARA for plug-ins that support it (requires restarting REAPER) | on |  | `ara` (1) | Enable or disable ARA globally for plugins that support it. |
| Pool ARA edits for all copies of the same source media by default | on |  | `ara` (2) | Edits can be automatically pooled (shared) between copies of the same source media. |

## Plug-ins > ReaScript

| Setting | Default | Mine | Key (bit) | Description |
|---|---|---|---|---|
| Clear ReaScript console on ShowConsoleMsg("") | on |  | `reascript` (2) | The ReaScript console can also be cleared with ClearConsole(). |
| Clear ReaScript console before running any ReaScript | off |  | `reascript` (4) | The ReaScript console can also be cleared with ClearConsole(). |
| Output ReaScript error messages to console when IDE is open | off |  | `reascript` (8) | By default, ReaScript compile-time error messages are displayed at the bottom of the IDE. The message can be output to the console as well. |
| Do not auto-open ReaScript console | off |  | `reascript` (16) | Prevent scripts/plug-ins from displaying the ReaScript console. In this case, a [MSG] or [ERR] appearsin the main menu bar, and you can click to open the console. |
| Double-clicking a function name jumps to function definition (control toggles) | off |  | `edit_flags` (1) | If enabled, doubleclicking a user-defined function name will jump to that functions implementation. |
| Timeout limit for Lua ReaScripts (seconds) | 0.0 |  | `reascripttimeout` | Lua ReaScripts can be automatically halted if they run for too long, to avoid scripts crashing REAPER. (The timeout limit is not foolproof.) |
| IDE watch window update interval (seconds) | 0.5 |  | `reascriptwatchms` | Update the ReaScript IDE watch window for deferred-running scripts at this interval (default 0.5 seconds) |
| Maximum visible autocomplete suggestions | 50 |  | `edit_sug` | Only show an autocomplete suggestion list of this many entries (you can still navigate the longer list with arrow keys). 0 to disable suggestions. |
| Enable Python for use with ReaScript | off |  | `reascript` (1) | ReaScript for EEL2 and Lua will always work. Python must be enabled here. |
| Custom path to Python dll directory | (empty) |  | `pythonlibpath64` | If REAPER cannot find Python automatically, enter the path here. See the Python installer readme for more information. |
| Force ReaScript to use specific Python .so | (empty) |  | `pythonlibdll64` | If you have multiple versions of Python installed, you can force REAPER to use a specific dynamic library if needed. |

## Plug-ins > Extensions

| Setting | Default | Mine | Key (bit) | Description |
|---|---|---|---|---|
| Show built-in extensions | off |  |  | *Also lists the extensions that are part of REAPER.* |

List of the extensions found in `UserPlugins`, each can be disabled. None is installed by default. I use SWS, js_ReaScriptAPI and `reaper_logic.so` (from this repository).
