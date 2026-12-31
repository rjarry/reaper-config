# Preferences: Audio

[Index](../README.md)

- [Audio](#audio)
- [Audio > Device](#audio--device)
- [Audio > MIDI Inputs](#audio--midi-inputs)
- [Audio > MIDI Outputs](#audio--midi-outputs)
- [Audio > Buffering](#audio--buffering)
  - [Advanced disk I/O options](#advanced-disk-io-options)
- [Audio > Mute/Solo](#audio--mutesolo)
- [Audio > Playback](#audio--playback)
- [Audio > Scrub/Jog](#audio--scrubjog)
- [Audio > Seeking](#audio--seeking)
- [Audio > Recording](#audio--recording)
- [Audio > Loop/Lane Recording](#audio--looplane-recording)
- [Audio > Rendering](#audio--rendering)

## Audio

| Setting | Default | Mine | Key (bit) | Description |
|---|---|---|---|---|
| Close audio device when stopped and application is inactive | off |  | `audiocloseinactive_linux` (1) | When enabled, REAPER will share audio devices with other applications by closing the audio hardware not active. |
| Close audio device when inactive and tracks are record armed | off |  |  | When unchecked and any tracks are record armed, then REAPER will not share audio devices. |
| Close audio device when inactive and ReWire devices are open | off |  | `audiocloseinactive_linux` (4) | When unchecked and any ReWire devices are in use, then REAPER will not share audio devices. |
| Close audio device when stopped and active (less responsive) | off |  | `audioclosestop` (1) | When checked, REAPER will close the audio devices whenever not playing back audio. |
| Warn when unable to open audio devices | on |  | `errnowarn` (1) | Warn about audio devices that could not be opened. |
| Warn when unable to open MIDI devices | on |  | `errnowarn` (2) | Warn about MIDI devices that could not be opened. |
| Warn when enabled MIDI devices are not present | on |  | `errnowarn` (32) | Warn about MIDI devices that are enabled but could not be found. |
| Auto-bypass FX on record arm-affected tracks whose PDC exceeds | off |  | `optimizesilence` (32) | When checked, plug-ins with more than this PDC amount will by auto-bypassed when record-armed, reducing monitoring latency/improving performance. |
| Auto-bypass FX: PDC limit (ms) | 0.0 |  | `pdcautobypassms` | When checked, plug-ins with more than this PDC amount will by auto-bypassed when record-armed, reducing monitoring latency/improving performance. |
| Only bypass while actually recording (glitch on punch in/out) | off |  | `optimizesilence` (64) | PDC auto-bypass only while recording, PDC FX will be active in stop/playback. This can result in glitches when punch-in recording. |
| Temporarily bypass oversampling on record arm-affected tracks | off |  | `optimizesilence` (16) | Automatically disable oversampling on tracks that are record armed or receive from armed tracks. Oversampling changes only on playback start/stop. |
| Auto-bypass FX (when set via project or manual setting) even when FX configuration open | off |  | `optimizesilence` (4) | When auto-bypass is enabled in project settings or per-plug-in, this allows plug-ins to be auto-bypassed while the plug-in UI is open. |
| Stop processing audio while warning of failed disk writes/disk full | off |  | `errnowarn` (4096) | If checked, audio processing and output will be bypassed if a disk write error warning occurs (in order to draw attention to the issue) |
| Virtual loopback audio hardware channels | 0 |  | `loopback_size` | REAPER can support up to 128 virtual hardware loopback audio channels which can be used to route audio between projects. |
| Input channel name aliasing/remapping | off |  | `useinnc` (1) | Enables audio input name aliasing, letting you rename your inputs for easier selection. |
| Output channel name aliasing/remapping | off |  | `useinnc` (2) | Enables audio output name aliasing, letting you rename your outputs for easier selection. |
| Show non-standard stereo channel pairs (i.e. Input 2/Input 3 etc) | on |  | `allstereopairs` (1) | When checked, allows you to treat odd pairs of inputs/outputs as stereo pairs, i.e. not just Channels 1/2, but 2/3 as well. |

Options of the "Use all project master outs" button:

| Option | Default | Mine | Description |
|---|---|---|---|
| Use all project master outs | on |  | *Sends the click to all the outputs of the master.* |

## Audio > Device

| Setting | Default | Mine | Key (bit) | Description |
|---|---|---|---|---|
| Audio system | JACK |  | `linux_audio_mode` | *Interface used to access the sound card. With PipeWire, JACK and PulseAudio both work through its compatibility layers.* Choices: JACK; ALSA; Dummy Audio; PulseAudio. |
| Input channels | 2 | **0** | `linux_audio_nch_in` | *Number of input channels that are opened.* |
| Output channels | 2 |  | `linux_audio_nch_out` | *Number of output channels that are opened.* |
| Auto-start jackd | off |  | `jack_options` (1) | *Starts the JACK server when it is not running.* |
| jackd launch command | (empty) |  | `jack_launchcmd` | *Command that starts JACK. When empty, libjack chooses.* |
| Auto-connect jack audio channels to hardware | on |  | `jack_options` (2) | *Connects REAPER to the sound card in the JACK graph at startup.* |
| MIDI input ports | 62 |  | `jack_midiins` | *Number of JACK MIDI input ports.* |
| MIDI output ports | 64 |  | `jack_midiouts` | *Number of JACK MIDI output ports.* |
| Auto-connect jack MIDI channels to hardware | on |  | `jack_options` (4) | *Connects the JACK MIDI ports to the MIDI hardware at startup.* |
| Auto-suspend PulseAudio | on |  | `linux_auto_pasuspend` (1) | *Suspends PulseAudio while REAPER uses the sound card directly.* |
| Disable power management if supported (requires permissions to /dev/cpu_dma_latency) | off |  | `linux_disable_pm` (1) | *Keeps the processor awake to avoid audio dropouts at low latency. Uses more power.* |
| Lock process memory with mlockall() (CAUTION) | off |  | `linux_mlockall` (1) | *Prevents the memory of REAPER from being swapped. Can exhaust the memory of the computer.* |
| RT priority (JACK) | (automatic from JACK) |  | `jack_rtprio` | *Real-time priority of the audio threads.* Choices: (automatic from JACK); 0 (force non-RT); 10; 20; 30; 40; 50 (default hardware priority); 60; 70; 80; 90; 99 (maximum priority). |

With the ALSA audio system:

| Setting | Default | Mine | Description |
|---|---|---|---|
| Input channels | 2 | **0** | *Number of input channels that are opened.* |
| Input device | (empty) |  | *Sound card used for recording. Empty until one is chosen.* |
| Output channels | 2 |  | *Number of output channels that are opened.* |
| Output device | (empty) |  | *Sound card used for playback. Empty until one is chosen.* |
| Sample rate | 44100 | **48000** | *Samples per second.* Choices: 44100; 48000; 88200; 96000; 176400; 192000. |
| Blocksize | 512 |  | *Samples per block. Smaller has less latency but uses more CPU.* Choices: 16; 32; 64; 128; 256; 512; 1024; 2048. |
| Bit depth | 32 |  | *Precision of the samples sent to the card.* Choices: 16; 24; 32. |
| Periods | 3 |  | *Number of blocks in the buffer of the card. More is safer but adds latency.* Choices: 2; 3; 4; 5; 6; 7; 8. |
| RT priority | 0 (non-RT) |  | *Real-time priority of the audio thread.* Choices: 0 (non-RT); 10; 20; 30; 40 (suggested setting for RT use); 50 (default hardware priority); 60; 70; 80; 90; 99 (maximum priority). |
| Auto-suspend PulseAudio | on |  | *Suspends PulseAudio while REAPER uses the sound card directly.* |
| Disable power management if supported (requires permissions to /dev/cpu_dma_latency) | off |  | *Keeps the processor awake to avoid audio dropouts at low latency. Uses more power.* |
| Lock process memory with mlockall() (CAUTION) | off |  | *Prevents the memory of REAPER from being swapped. Can exhaust the memory of the computer.* |
| Allow projects to override device sample rate | on |  | *The sample rate of the project settings is used for the device.* |

With the PulseAudio audio system:

| Setting | Default | Mine | Description |
|---|---|---|---|
| Input channels | 2 | **0** | *Number of input channels that are opened.* |
| Output channels | 2 |  | *Number of output channels that are opened.* |
| Sample rate | 44100 | **48000** | *Samples per second.* Choices: 44100; 48000; 88200; 96000; 176400; 192000. |
| Blocksize | 512 |  | *Samples per block. Smaller has less latency but uses more CPU.* Choices: 16; 32; 64; 128; 256; 512; 1024; 2048. |
| Allow projects to override device sample rate | on |  | *The sample rate of the project settings is used for the device.* |

With the Dummy Audio audio system:

| Setting | Default | Mine | Description |
|---|---|---|---|
| Input channels | 2 | **0** | *Number of input channels that are opened.* |
| Output channels | 2 |  | *Number of output channels that are opened.* |
| Sample rate | 44100 | **48000** | *Samples per second.* Choices: 44100; 48000; 88200; 96000; 176400; 192000. |
| Blocksize | 512 |  | *Samples per block. Smaller has less latency but uses more CPU.* Choices: 16; 32; 64; 128; 256; 512; 1024; 2048. |
| Allow projects to override device sample rate | on |  | *The sample rate of the project settings is used for the device.* |

## Audio > MIDI Inputs

| Setting | Default | Mine | Key (bit) | Description |
|---|---|---|---|---|
| Filter | (empty) |  |  | Filter visible list of MIDI input devices - can use device name and/or &lt;avail> &lt;enabled> &lt;all> &lt;control> &lt;ignored> |

The list shows each MIDI input with its mode: enabled, used for shortcuts and controllers, included in "All MIDI Inputs". It was captured without MIDI hardware, so it has only the JACK ports, all with their default mode. The corresponding variables are `midiins`, `midiins_all`, `midiins_cs` and `midiinflags`.

## Audio > MIDI Outputs

| Setting | Default | Mine | Key (bit) | Description |
|---|---|---|---|---|
| Filter | (empty) |  |  | Filter visible list of MIDI output devices - can use device name and/or &lt;avail> &lt;enabled> &lt;ll> &lt;noreset> &lt;clock> &lt;nospp> &lt;ignored> |
| Reset by: all-notes-off | on |  |  | This will send MIDI all-notes-off and all-sound-off messages to reset. |
| Reset by: pitch/sustain | on |  |  | This will send MIDI Pitch and Sustain (CC#64) reset messages to reset. |
| Reset on: play | on |  |  | Send reset messages (according to by-preference) on playback start or when seeking playback. |
| Reset on: stop/stopped seek | off |  |  | Send reset messages (according to by-preference) on stop or when seeking while stopped. |

The list shows each MIDI output with its mode: enabled, sends the clock, low latency, offset. It was captured without MIDI hardware, so it has only the JACK ports, all with their default mode. The corresponding variables are `midiouts`, `midiouts_clock` and `midiouts_llmode`.

## Audio > Buffering

| Setting | Default | Mine | Key (bit) | Description |
|---|---|---|---|---|
| Auto-detect the number of needed audio processing threads | on |  | `autonbworkerthreads` (1)<br>`workthreads` | Auto-detect the number of CPU cores in your system and use all of them. |
| Audio reading/processing threads | 14 |  |  | The number of audio processing threads to create. This is usually set to the number of CPUs in your system. |
| Thread priority | Highest (recommended) |  | `threadpr` | The relative thread priority to use for audio processing. This is an advanced performance tweak and should probably be left on the default. Choices: Idle; Below Normal; Normal; Above Normal; Highest (recommended); Time Critical. |
| Behavior | Automatic (default) |  | `workbehvr` | How aggressive audio processing threads are. A more relaxed setting will use less CPU but will be less stable at low latencies. Choices: Automatic (default); 0 - Relaxed; 1; 2; 3 - Medium; 4; 5; 6; 7; 8 - Aggressive; 9; 10; 11; 12; 13; 14; 15 - Very Aggressive. |
| Media buffer size (ms) | 1200 |  | `workbufmsex` | Media buffering uses RAM and CPU to avoid having to wait for disk IO. For systems with slower disks this should be set higher. Zero disables buffering. |
| Prebuffer (%) | 100 |  | `prebufperb` | How full source media buffers should be before starting playback. Lower numbers will give faster response time. |
| Disable media buffering for tracks with open MIDI editors (recommended) | on |  | `workrender` (512) | Disable buffering on tracks with MIDI editors open, which allows faster playback response to MIDI edits (recommended). |
| Disable media buffering for tracks that are selected | off |  | `workrender` (256) | Disable buffering on selected tracks, which allows faster audio playback response to edits. |
| Media buffer size when per-take FX UI open (ms) | 200 |  | `workbuffxuims` | When per-take FX are showing, use a lower media buffer size to minimize lag between audio playback and the visual response of the plugin. |
| Anticipative FX processing - superior multiprocessing and lower interface latencies | on |  | `workrender` (1) | Use spare CPU to render FX ahead of time. This is beneficial regardless of CPU count, but may need to be disabled for use with some plug-ins (UAD). |
| Render-ahead (ms) | 200 |  | `renderaheadlen` | Higher render-ahead times will use multiple processors more efficiently.  Lower render-ahead times will lower response time for FX tweaks. |
| Allow on tracks without FX (may give higher multiprocessor utilization) | off |  | `workrender` (2) | Use anticipative (render-ahead) processing on all tracks (even tracks without FX). This can help performance at the lowest latencies but uses more CPU. |
| Allow on tracks with open MIDI editors (will increase MIDI preview latency) | off |  | `workrender` (16) | Use anticipative (render-ahead) FX processing on tracks with open MIDI editors. Disable this for lower preview latency while editing. |
| Allow on tracks in touch/latch/write automation mode | on |  | `workrender` (131072) | Use render-ahead on tracks that have automation write enabled. Disable this to improve the timing of recorded automation. |
| Allow live FX multiprocessing | on |  | `syncsmpuse` (1) | Live FX multiprocessing allows live monitoring to be multiprocessed in addition to media/FX, but isn't ideal for low latency performance. |
| Allow live FX multiprocessing: CPUs | 14 |  | `syncsmpmax2` | How many threads to use for Live FX multiprocessing. |

### Advanced disk I/O options

Window of the "Advanced Disk I/O options..." button of this page.

| Setting | Default | Mine | Key (bit) | Description |
|---|---|---|---|---|
| Preferred disk read mode | Unbuffered (default) |  | `disk_rdmodeexmac` | *Unbuffered bypasses the cache of the system.* Choices: Buffered; Unbuffered (default). |
| Read buffers | 3 |  | `disk_rdblksex` | *Number of read buffers for each file.* |
| Read buffer size (bytes) | 16384 |  | `disk_rdsize_l` | *Size of these buffers. Larger is better for slow disks.* |
| Preferred disk write mode | Unbuffered (default) |  | `disk_wrmode` | *Unbuffered bypasses the cache of the system.* Choices: Buffered; Unbuffered (default). |
| Write buffers | 8 |  | `disk_wrblks` | *Number of write buffers for each file.* |
| Write buffer size (bytes) | 65536 |  | `disk_wrsize` | *Size of these buffers.* |
| Fully-buffer peak files smaller than (KB) | 16 |  | `disk_peaks_ramkb` | *Keeps small waveform caches in memory.* |
| Memory-map peak files smaller than (KB) | 0 |  | `disk_peaks_mmapkb` | *Maps waveform caches in memory instead of reading them.* |
| Periodically close excess file handles | off |  |  | *Keeps fewer files open, for very large projects.* |

## Audio > Mute/Solo

| Setting | Default | Mine | Key (bit) | Description |
|---|---|---|---|---|
| Automatic mute | Automatically mute any track |  | `automute` | The master track, or any track, can be automatically muted (like a circuit breaker) when the volume exceeds a certain level, to protect speakers and ears. Choices: No automatic muting; Automatically mute master track; Automatically mute any track. |
| Automatic mute: level (dB) | +18 |  | `automuteval` | The master track, or any track, can be automatically muted (like a circuit breaker) when the volume exceeds a certain level, to protect speakers and ears. |
| Reset on playback start | on |  | `automuteflags` (1) | Reset auto-muted tracks when starting playback |
| Track mute fade (ms) | 5.0 |  | `mutefadems10` | Apply a small fade to mutes to avoid clicks, this controls how long that fade is. Must be no more than 100ms. |
| Do not process muted tracks (muted tracks take no CPU time, etc) | on |  | `norunmute` (1) | Do not process tracks that are muted, allowing less CPU/disk usage for these tracks. Unmuting may not be instant with this checked. |
| Even if FX UI is open | off |  | `norunmute` (2) | Muted tracks that have their FX UIs visible will still be processed unless this option is checked. |
| Pre-fader sends survive their track being muted | off |  | `soloip` (4) | Enable to make pre-fader sends still be active when their track is muted. |
| Pre-fader hardware outputs survive their track being muted/unsoloed | off |  | `soloip` (8) | Enable to make pre-fader hardware outputs still be active when their track is muted or another track is soloed. |
| Solo in front dimming (dB) | -18.0 |  | `solodimdb10` | If solo in front is enabled (via options menu or action), dim unsoloed tracks by this amount. |
| Solos default to in-place solo (alt+click for ignore-routing solo) | on |  | `soloip` (1) | Makes soloing a track also solo the routing of that track, Toggle which behavior is used by holding alt while clicking a solo button. |
| Unsolo parent/hardware sends when a soloed-in-place track sends to another soloed track | off |  | `soloip` (2) | If a soloed-in-place track sends to a soloed track, this option makes the parent/hardware sends effectively unsoloed. |
| Solo via dedicated solo bus (master outputs can be configured with respect to bus) | off |  | `soloip` (16) | If enabled, soloed tracks do not affect the master mix, instead solo is routed via a dedicated solo bus. |
| Apply master fader/mute to solo bus | off |  | `soloip` (32) | If dedicated solo bus is enabled, controls whether the master fader affects the solo bus. |
| Ignore solo on child tracks when parent is soloed | off |  | `soloip` (64) | *Solo on a folder plays all its tracks, even if some of them are not soloed.* |
| Show metering on unsoloed tracks | off |  | `nometers` (4096) | Show metering on tracks even if another track is soloed, when project is dedicated solo bus mode. |

## Audio > Playback

| Setting | Default | Mine | Key (bit) | Description |
|---|---|---|---|---|
| Stop/repeat playback at end of project | on | **off** | `stopprojlen` (1) | Makes playback stop and/or loop at the end of the project. |
| Stop playback at end of loop if repeat is disabled | off |  | `stopendofloop` (1) | Stop the playback at the end of the time selection if loop is disabled. |
| Scroll view to edit cursor on stop | off |  | `viewadvance` (8) | Select this option to make the view scroll to the edit cursor on stop. |
| Max MIDI playback speed when applying negative media playback offset | 2.0 |  | `maxplayoffsrate` | When track media playback offset is negative, a max play speed higher than 1 will ensure that all MIDI notes are played. |
| Flush FX when looping | off |  | `loopstopfx` (1) | Clears the FX buffers at the end of a loop. This is not recommended for VSTi plug-ins, but may provide better performance for plug-ins like AutoTune. |
| Run FX when stopped | on |  | `runallonstop` (1) | Allows you to preview sounds from your instrument plug-ins when stopped. |
| Flush FX on stop | off |  | `runallonstop` (8) | Clears the FX buffers when stopping playback, preventing reverb tails etc. |
| Run FX after stopping for (ms) | 4000 |  |  | If "Run FX when stopped" is unchecked, you can define the amount of time a FX will run after playback is stopped. |
| Tiny fade out on playback stop | on |  | `hwfadex` (1) | Apply a buffer block length fade-out to the monitor signal only, when stopping playback. N/A if FX configured to play back unflushed when stopped. |
| Tiny fade in on playback start | on | **off** | `hwfadex` (2) | Apply a buffer block length fade-in to the monitor signal only, when starting playback. |
| Reduce mixing CPU use of silent tracks during playback | off |  | `optimizesilence` (1) | Reduce CPU use on silent tracks by detecting silence during playback and avoiding additional processing (raises CPU use of non-silent tracks). |
| Send MIDI note-offs when un-record-arming a track | on |  | `midisendflags` (8) | Send note-offs to all track destinations when disabling record-arm (to prevent hanging notes). |
| Reset MIDI CC/Pitch on: playback start | on |  | `midisendflags` (16) | Reset MIDI CC/Pitch to neutral on playback start and/or stop. |
| Reset MIDI CC/Pitch on: playback stop | on |  | `midisendflags` (1024) | Reset MIDI CC/Pitch to neutral on playback start and/or stop. |
| Reset MIDI CC/Pitch on: playback loop/skip | on |  | `midisendflags` (256) | Reset MIDI CC/Pitch to neutral when looping playback. |
| CC reset overrides | (empty) |  | `ccresettab` | Override CC resets for various CCs here. Syntax is 'cc7=127 cc39=127' to set maximum volume, for example. -1 prevents reset, cc0-120= sets all |

## Audio > Scrub/Jog

| Setting | Default | Mine | Key (bit) | Description |
|---|---|---|---|---|
| Only play selected tracks when scrubbing/jogging | off |  | `scrubmode` (2) | Either the master mix, or only the selected tracks, may be scrubbed/jogged. |
| Scrub/jog when moving edit cursor via action or control surface | on |  | `scrubmode` (1) | Moving the edit cursor via an action or when using a control surface can jog/scrub audio, or simply move the cursor. |
| Use one-shot segment playback scrub when moving edit cursor (action to toggle) | off |  | `scrubmode` (16384) | When checked, scrubbing by moving the edit cursor will use a one-shot segment playback rather than a tape-scrub. There is an action to toggle this. |
| Play one-shot segment when adjusting the edges of items/time selection | off |  | `scrubmode` (32768) | When enabled, plays a one-shot segment when adjusting item and time selection edges (via mouse or action), to either begin or end at the edited edge. |
| Max jog rate | 2x |  | `scrubmode` | When jogging, choose whether to limit the playback rate to 1x/2x/4x/8x Choices: 1x; 2x; 4x; 8x. |
| Limit jog rate when near cursor | off |  | `scrubmode` (256) | The jog rate can be limited to 1.0 or slower only when jogging near the playback cursor. |
| Faster responding jog | off |  | `scrubmode` (64) | Jog can respond more immediately to mouse/edit cursor moves. |
| Limit scrub rate to 1.0x | on |  | `scrubmode` (4) | When scrubbing, the playback rate can be limited to 1.0 or slower. |
| Engage scrub when playing (stopping playback) | off |  | `scrubmode` (512) | Scrub/jog can be disabled while playing back, or enabled, in which case normal playback will stop when scrub/jog is engaged. |
| Looped-segment mode: start (ms) | -88 |  | `scrubloopstart` | Set the bounds of the looped section, when scrubbing or jogging in looped-segment mode. |
| Looped-segment mode: end (ms) | 0 |  | `scrubloopend` | Set the bounds of the looped section, when scrubbing or jogging in looped-segment mode. |
| Scrub-mode controller sensitivity | 1.00 |  | `scrubrelgain` | Adjust the sensitivity and responsiveness when scrubbing via a controller. |
| Scrub/jog volume gain (dB) | +0 |  | `scrubgain` | Adjust the volume of scrub/jog by this amount. |

## Audio > Seeking

| Setting | Default | Mine | Key (bit) | Description |
|---|---|---|---|---|
| Seek playback when clicked: top ruler | on |  | `seekmodes` (1) | Define which areas of the REAPER window will trigger playback seek when clicked with the mouse. |
| Seek playback when clicked: empty areas of tracks | on |  | `seekmodes` (4) | Define which areas of the REAPER window will trigger playback seek when clicked with the mouse. |
| Seek playback when clicked: empty area below tracks | on |  | `seekmodes` (2) | Define which areas of the REAPER window will trigger playback seek when clicked with the mouse. |
| Seek playback when clicked: media items | off |  | `seekmodes` (131072) | Seek playback when clicking on media items, but only if the mouse modifier moves the edit cursor. |
| Seek on loop point change | on |  | `seekmodes` (8) | By default, playback will seek to the loop start or end point when you edit that point, and repeat is enabled. |
| Only when repeat is enabled | on |  | `seekmodes` (16) | By default, playback will seek to the loop start or end point when you edit that point, and repeat is enabled. |
| Seek on loop point change: pre-roll (ms) | 1000 |  | `loopselpr` | How far before the loop start or end playback should begin, when seeking is triggered by a loop point edit. |
| Seek playback on item move/size/fade adjustment | off |  | `seekmodes` (65536) | By default, playback will not seek to a media item when you edit that item's position, length, or fade-in/fade-out. |
| Seek on item edit: pre-roll (ms) | 1000 |  |  | How far before the media item end playback should begin, when seeking is triggered by a media item edit. |
| Playback position follows project timebase (time or beats) when changing tempo | on |  | `seekmodes` (32) | By default, if the project timebase is in beats, adjusting tempo (including tapping tempo) will preserve the beat-based playback position. |
| Do not change playback position immediately when seeking (smooth seek) | off |  | `smoothseek` (1) | Smooth seek enables a more natural-sounding transition. This setting can also be toggled via the Actions list. |
| Smooth seek: when | Play to end of |  |  | "Play to end of": Wait until the current measure ends before changing the playback position, for a smoother sounding transition. "Play to next project marker, end of current region, or start of next region, before seeking": This setting can be used to enable sequencing of audio blocks for live playback. Also search the Actions list for "seek". Choices: Play to end of; Play to next project marker, end of current region, or start of next region, before seeking. |
| Smooth seek: measures | 1 |  |  | Wait until the current measure ends before changing the playback position, for a smoother sounding transition. |

## Audio > Recording

| Setting | Default | Mine | Key (bit) | Description |
|---|---|---|---|---|
| Scroll arrange view while recording (if enabled for playback in options menu) | on |  | `viewadvance` (2) | While recording, respect the options menu setting to automatically scroll the arrange view when the record cursor moves offscreen. |
| Show preview of recording items while recording, update frequency | on |  | `showrecitems` (1) | Display a medium-resolution peak/waveform preview of audio items while recording. Regardless, a high-resolution display will be shown afterwards. |
| Preview update frequency (Hz) | 3 | **30** | `recupdatems` | Update speed of peak/waveform preview for recording items, in frames per second (lower values leave more resources free for the actual recording). |
| Build peaks for recorded files | On the fly (recommended) |  | `peakrecbm` | "On the fly (recommended)": Create audio peak/waveform display data files while recording audio (recommended) "After recording": Create audio peak/waveform display data files only after recording stops. "Manually": Create audio peak/waveform display data files only when manually selecting the menu item item/peaks/build peaks. Choices: On the fly (recommended); After recording; Manually. |
| Always show full track control panel on armed tracks | on |  | `zoomshowarm` (1) | Record-armed tracks can automatically expand to show the recording source and input level meters. |
| Prompt to save/delete/rename new files: on stop | on | **off** | `promptendrec` (1) | Prompt to selectively save or delete new recorded files after recording stops. |
| Prompt to save/delete/rename new files: on punch-out/play | off |  | `promptendrec` (2) | Prompt to selectively save or delete new recorded files when punching out of recording (by pressing the play button). |
| Start new files | on |  | `maxrecsize_use` (1) | When recording a single, very long uninterrupted take, create new files (gaplessly) to avoid file-format size limitations. |
| Start new files every (MB) | 1024 |  | `maxrecsize` | When recording a single, very long uninterrupted take, create new files (gaplessly) to avoid file-format size limitations. |
| When recording multiple tracks, offset file switches for better performance | off |  | `maxrecsize_use` (2) | During lengthy recording, switching files creates a momentary CPU load, which can be lessened by offsetting file switches when recording multiple tracks. |
| Prevent recording from starting when no tracks armed | on | **off** | `errnowarn` (8) | Abort recording if no tracks are record-armed. Tracks can always be record-armed and unarmed after recording has started. |
| Recorded filenames | $tracknumber-$track-$year2$month$day_$hour$minute | **$track-$recpass00** | `rec_wildcard_0`<br>`recfile_wildcards` | Customize the filename that is automatically created for new recordings. |
| In-project MIDI items | $rectag-$tracknumber-$track-MIDI |  | `midi_wildcard_0`<br>`inprojmidi_wildcards` | Customize the name that is automatically applied to new in-project MIDI media items. |
| Check free disk space on record start | on |  | `diskcheck` (1) | Check the available disk space for recording when recording starts, and warn if the available recording space falls below a threshold. |
| Warn if less than (MB) | 1024 |  | `diskcheckmb` | Check the available disk space for recording when recording starts, and warn if the available recording space falls below a threshold. |
| Show free disk space in menu bar | off |  | `diskcheck` (2) | Always display the available disk space in the menu bar. |
| Show primary recording path in menu bar | off |  | `diskcheck` (4) | Display the project recording path (primary, if multiple) in the menu bar. |
| Record audio during pre-roll | on |  | `recopts` (2) | Record audio during pre-roll (if enabled in metronome settings). Allows access to parts played early, etc. |
| Output manual offset (ms) | 0.00 |  | `manuallat` | Set or adjust the recording latency compensation. If auto adjust is enabled, these values are added to the automatic offset. Offsets can be negative. |
| Output manual offset (samples) | 0 |  | `adjrecmanlat` | Set or adjust the recording latency compensation. If auto adjust is enabled, these values are added to the automatic offset. Offsets can be negative. |
| Use audio driver reported latency | on |  | `adjreclat` (1) | Automatically adjust recorded media positioning to compensate for the audio driver's reported latency. |
| Input manual offset (ms) | 0.00 |  | `manuallatin` | Set or adjust the recording latency compensation. If auto adjust is enabled, these values are added to the automatic offset. Offsets can be negative. |
| Input manual offset (samples) | 0 |  | `adjrecmanlatin` | Set or adjust the recording latency compensation. If auto adjust is enabled, these values are added to the automatic offset. Offsets can be negative. |

## Audio > Loop/Lane Recording

| Setting | Default | Mine | Key (bit) | Description |
|---|---|---|---|---|
| In loop recording, discard incomplete first or last takes if at least one full loop was recorded | off | **on** | `recaddatloop` (4) | Incomplete takes can be automatically discarded, as long as at least one complete pass through the loop selection was recorded. |
| Threshold for complete take (%) | 90 |  | `recaddatloop` | Threshold of length that a take has to exceed to be considered complete. The default is 90%, but 50% or 100% are also sensible values. |
| MIDI overdub/replace recording always creates selection-length media item | off |  | `recaddatloop` (8) | By default, MIDI recording that starts within a time selection will create a media item that starts when MIDI input begins. |
| When recording and looped, add recorded media to project | On stop (default, recommended) |  | `recaddatloop` | "On stop (default, recommended)": Add recorded media to project only when recording stops (default). "At each loop (creates new files, good for recording multiple audio layers on the fly etc)": Add recorded media to project after each loop, which can be used to build up layered recordings. Choices: On stop (default, recommended); At each loop (creates new files, good for recording multiple audio layers on the fly etc). |
| Create new files on loop | off |  |  | Create a separate file on disk for each loop (default is to record to a single, continuous file). |
| When new recording can add lanes, record into an existing lane if there is space | on |  | `takelanes` (2048) | Reuse existing lanes for new recording if space permits and doing so would not change the playback state significantly. |
| When auto-punch recording into a fixed lane track, add the whole recording | off |  | `takelanes` (128) | When recording into a fixed lane track, the normal behavior of trimming the recording to the auto-punch area can be overridden. |

## Audio > Rendering

| Setting | Default | Mine | Key (bit) | Description |
|---|---|---|---|---|
| Block size to use when rendering (samples) | (empty) | **1024** | `renderbsnew` | Sets the audio block size used when rendering. If blank, rendering will use the audio device block size (recommended for consistent FX playback). |
| Allow anticipative FX processing when rendering (better multiprocessing) | on |  | `workrender` (1024) | When checked, configured multiprocessing settings will be used for rendering. If unchecked, rendering will be slower but can be more reliable with some plug-ins. |
| Limit apply FX/render stems to realtime (good for some plug-ins) | off |  | `workrender` (8) | When checked, limit apply FX/render stems actions to realtime. This is good for certain plug-ins that fail when running faster than realtime. |
| Process all tracks during stem render (some hardware-based plugins may need this) | off |  | `workrender` (4096) | *Computes the whole project when rendering a stem, for effects that depend on hardware or on other tracks.* |
| Disable FX auto-bypass when using offline render/apply FX/render stems | off |  | `optimizesilence` (8) | Prevents auto-bypass project/FX setting from being used during offline renders, apply FX, stem renders, etc. |
| Default tail length (ms) | 1000 |  | `rendertail` | Rendering the project or stems, or freezing tracks, can run beyond the last media item in the project, to be sure to record any FX tails (like reverb). |
| Render tails when: stems for full project | on |  | `workrender` (2048) | When rendering stems for the entire project, apply the tail length setting. This also affects the default tail settings in the render window. |
| Render tails when: stems for time selection | off |  | `workrender` (8192) | When rendering stems for a time selection, apply the tail length setting. This also affects the default tail settings in the render window. |
| When freezing, render the entire track length if there are track or per-take FX | off |  | `workrender` (32) | By default, only media items will be rendered when freezing. If there are FX on the track, the entire track can be rendered, which may be slower. |
| Include tail when freezing entire tracks | on |  | `workrender` (64) | When freezing an entire track, apply the tail length setting. |
| Freeze muted items into muted silent items | off |  | `workrender` (65536) | If freezing a track with muted items, generate silent items so that the presence of muted items is known. |
| Incomplete files after canceling render | Prompt |  | `renderclosewhendone` | After canceling a render, the incompletely rendered files can automatically be saved or deleted, or REAPER can prompt every time. Choices: Save; Delete; Prompt. |
| After rendering: close render windows | off |  | `renderclosewhendone` (1) | After rendering, the render output/statistics window can remain open, or the render setup window can remain open, or both windows can close. |
| After rendering: return to render setup | off |  | `renderclosewhendone` (16384) | After rendering, the render output/statistics window can remain open, or the render setup window can remain open, or both windows can close. |
| Reopen render results window modelessly to allow focus to return to project | on |  | `renderpeaks` (128) | After rendering, the render output/statistics window can prevent focus from returning to the project, or reopen modelessly to allow focus to change. |

Options of the "Stats/Charts" button:

| Option | Default | Mine | Description |
|---|---|---|---|
| Keep render statistics in memory after render finishes | off |  | *Statistics can be shown later.* |
| Customize render statistics charts > Hide file paths | on |  | *Leaves out paths in statistics.* |
| Customize render statistics charts > Hide project regions/markers | on |  | *Leaves out regions and markers in statistics.* |
| Calculate statistics when rendering > Peak | on |  | *Measures the highest sample.* |
| Calculate statistics when rendering > True peak | off |  | *Measures the highest level between samples, slower.* |
| Calculate statistics when rendering > LUFS-M, LUFS-S, LUFS-I, LRA | on |  | *Measures the loudness.* |
| Calculate statistics when rendering > RMS-M, RMS-S, RMS-I, RMS-RA (faster) | off |  | *Measures the average level.* |
| Calculate statistics when rendering > No loudness statistics (fastest) | off |  | *Does not measure the loudness.* |
| Export HTML statistics after rendering > Export combined statistics to [outfile].render_stats.html | off |  | *Writes one report for all files.* |
| Export HTML statistics after rendering > Export per-file statistics to [each_outfile].render_stats.html | off |  | *Writes one report for each file.* |
| Export HTML statistics after rendering > Do not export statistics to file | on |  | *Writes no report.* |
| Render peaks display settings > Display momentary loudness graph | on |  | *Shows this curve over the rendered waveform.* |
| Render peaks display settings > Display short-term loudness graph | off |  | *Shows this curve over the rendered waveform.* |
| Render peaks display settings > Display file length in samples | off |  | *Shows lengths in samples instead of time.* |
| Render peaks display settings > Shade areas that do not contribute to LUFS-I | off |  | *Shows the quiet parts ignored by the loudness.* |
| Render peaks display settings > Mark overs in render peaks display | on |  | *Shows where the level is above 0 dB.* |
