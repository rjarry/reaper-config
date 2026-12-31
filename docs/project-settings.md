# Project settings

[Index](README.md)

- [Project settings > General](#project-settings--general)
- [Project settings > Media](#project-settings--media)
- [Project settings > Video](#project-settings--video)
- [Project settings > Advanced](#project-settings--advanced)
- [Project settings > Notes](#project-settings--notes)

File > Project settings (Alt+Enter). They are saved in each project. The values are those of a new project.

## Project settings > General

| Setting | Default | Mine | Description |
|---|---|---|---|
| Project sample rate | off |  | Changes the sample rate of the audio device for this project. |
| Project sample rate: value (Hz) | 44100 |  | Sample rate used when the previous setting is on. Choices: 8000; 11025; 16000; 22050; 32000; 44100; 48000; 88200; 96000; 176400; 192000. |
| Force project tempo/time signature changes to occur on whole samples | off |  | Moves tempo changes very slightly, for exact edits. |
| BPM | 120 |  | Tempo of the project. |
| Time signature: numerator | 4 |  | Number of beats in a bar. |
| Time signature: denominator | 4 |  | Value of one beat. |
| BPM basis | 1/4 |  | Note that the tempo counts. Choices: 1/8; 1/4; 1/2; 1/8 dotted; 1/4 dotted; 1/2 dotted. |
| Project timebase for items/envelopes/markers | Beats (position, length, rate) |  | What elements do when the tempo changes: keep their time or follow the beats. Choices: Time; Beats (position, length, rate); Beats (position only); Beats (auto-stretch at tempo changes). |
| Timebase affects MIDI items | off |  | MIDI items also keep their time when the timebase is Time. |
| Timebase beats (position only) affects automation item length | on |  | Automation items keep their musical length. |
| Timebase for tempo/time signature envelope | Beats |  | What tempo markers do when the tempo is changed. Choices: Time; Beats; Time Signature:Beats, Tempo:Time. |
| Project start time | 0:00.000 |  | Time shown at the start of the project. |
| Start measure | 1 |  | Number of the first measure. |
| Base ruler label spacing on measure 1 | on |  | Labels are 1, 5, 9 even if the project starts at another measure. |
| Playback resample mode | Sinc Interpolation: 64pt (medium quality) |  | Quality of the conversion of files with another sample rate, during playback. Choices: Point Sampling (lowest quality, retro); Linear Interpolation (low quality); Linear Interpolation + IIR; Linear Interpolation + IIRx2; Sinc Interpolation: 16pt; Sinc Interpolation: 64pt (medium quality); Sinc Interpolation: 192pt; Sinc Interpolation: 384pt; Sinc Interpolation: 512pt (slow); Sinc Interpolation: 768pt (very slow); r8brain free (highest quality, fast). |
| Render resample mode | Sinc Interpolation: 192pt |  | The same during renders. Choices: Point Sampling (lowest quality, retro); Linear Interpolation (low quality); Linear Interpolation + IIR; Linear Interpolation + IIRx2; Sinc Interpolation: 16pt; Sinc Interpolation: 64pt (medium quality); Sinc Interpolation: 192pt; Sinc Interpolation: 384pt; Sinc Interpolation: 512pt (slow); Sinc Interpolation: 768pt (very slow); r8brain free (highest quality, fast). |
| Default pitch shift mode | élastique 3.3.3 Pro |  | Algorithm that changes pitch and speed. Some have a second list with their own variants. Choices: élastique 3.3.3 Pro; élastique 3.3.3 Efficient; élastique 3.3.3 Soloist; Rubber Band Library; Rrreeeaaa; SoundTouch; ReaReaRea; Simple windowed (fast). |
| Stretch marker mode | Balanced |  | Kind of sound that stretch markers preserve best. Choices: Balanced; Tonal-optimized; Transient-optimized; No pre-echo reduction. |

## Project settings > Media

| Setting | Default | Mine | Description |
|---|---|---|---|
| Path to save media files | Media | **media** | Folder of recordings and imported files, relative to the project. |
| Secondary recording path | (empty) |  | Second folder, to record the same audio twice. |
| On import of media to project | Use global preference (copy media to project path) |  | Overrides the choice of the preferences to copy files. Choices: Use global preference (copy media to project path); Copy media to project path; Do not copy media to project path. |
| Audio format for new recordings | WAV |  | File format of recordings. Choices: WAV; AIFF; CAF; FLAC; MP3 (encoder by LAME project); OGG Opus; OGG Vorbis; WavPack lossless compressor; Raw PCM data. |
| WAV bit depth | 24 bit PCM |  | Resolution of these files. Choices: 8 bit PCM; 16 bit PCM; 24 bit PCM; 32 bit PCM; 32 bit FP; 64 bit FP; 4 bit IMA ADPCM; 2 bit cADPCM; 8 bit u-Law. |
| Large files | Auto WAV/RF64 |  | Header of WAV files above 4 GB, which old programs cannot read. Choices: Auto WAV/Wave64; Auto WAV/RF64; Auto WAV/BW64; Force WAV; Force Wave64; Force RF64; Force BW64. |
| Embed tempo | off |  | Writes the tempo in files. |
| Write BWF metadata | on |  | Writes the original position in files, to put them back in place in other programs. |
| Project filename in BWF metadata | off |  | Also writes the name of the project. |
| Embed regions and markers | off |  | Writes regions and markers in files. |
| Format for Apply FX, Glue, Freeze, etc | Automatic .wav (recommended) |  | File format of the results of these commands. Choices: Automatic .wav (recommended); Recording format; Custom.... |

## Project settings > Video

| Setting | Default | Mine | Description |
|---|---|---|---|
| Frame rate | 30 |  | Frames per second of timecodes and videos. Choices: 23.976; 24; 25; 29.97DF; 29.97ND; 30; 48; 50; 60; 75. |
| Preferred video size: width | (empty) |  | Width of the video, empty for the one of the first video. |
| Preferred video size: height | (empty) |  | Height of the video. |
| Video item visibility | Items in lower numbered tracks replace higher |  | Which track is in front. Choices: Items in lower numbered tracks replace higher; Items in higher numbered tracks replace lower. |
| Video processor automation | Evaluate at middle of frame |  | Moment of each frame used to read envelopes. Choices: Evaluate at middle of frame; Evaluate at start of frame. |
| Video is affected by the solo state of other tracks | off |  | Solo also hides the video of the other tracks. |
| Video is affected by muted parent tracks | off |  | Muting a folder also hides its videos. |
| Video colorspace | Auto |  | Format of colors inside of REAPER. Choices: Auto; I420/YV12; YUY2; RGB. |
| Gamut | BT.709 (HDTV) |  | Standard used to convert colors. Choices: BT.601 (SDTV); BT.709 (HDTV); BT.2020 (UHDTV). |
| Always resize video sources to preferred video size | off |  | Scales each video before the effects. |
| Always resize output to preferred video size | off |  | Scales the final picture. |
| Use high quality filtering when resizing | on |  | Better pictures but slower. |
| Preserve aspect ratio (letterbox) when resizing | on |  | Adds black bars instead of stretching. |

## Project settings > Advanced

| Setting | Default | Mine | Description |
|---|---|---|---|
| Item mix behavior | Items always mix |  | What is heard when items overlap on a track. Choices: Enclosed items replace enclosing items; Items always mix; Items always replace earlier items. |
| Track mixing bit depth | 64 bit float (default) |  | Precision of the mixer. The lowest ones are special effects. Choices: 64 bit float (default); 32 bit float; 39 bit integer; 24 bit integer; 16 bit integer; 12 bit integer; 8 bit integer. |
| Allow feedback in routing | off |  | Tracks can send to each other in a circle. |
| Auto-bypass FX that report tail length or have auto-tail set | off |  | Stops effects that receive and produce silence, to save CPU. |
| Auto-bypass FX threshold (dB) | -100 |  | Level considered as silence. |
| External timecode synchronization | off |  | The same as the option of the menu. |
| Limit project length | off |  | Stops playback and recording at a fixed time. |
| Limit project length: time | 0:00.000 |  | This time. |
| Enable 'Preserve pitch when changing rate' for new items | on |  | Changing the speed of a new item does not change its pitch. |
| Bezier envelope segments are affected by surrounding non-bezier points | off |  | Smoother curves next to other shapes. |
| Smooth abrupt envelope changes by (ms) | 4.0 |  | Avoids clicks when an envelope jumps. |
| Default track channels | 2 |  | Number of channels of new tracks. Choices: 2; 4; 6; 8; 10; 12; 14; 16; 18; 20; 22; 24; 26; 28; 30; 32; 34; 36; 38; 40; 42; 44; 46; 48; and 40 more. |
| Default parent send channels | All |  | Channels that new tracks send to their parent. Choices: All; Mono; Stereo; 3 chan; 4 chan; 5 chan; 6 chan; 7 chan; 8 chan; 9 chan; 10 chan; 11 chan; 12 chan; 13 chan; 14 chan; 15 chan; 16 chan; 17 chan; 18 chan; 19 chan; 20 chan; 21 chan; 22 chan; 23 chan; and 105 more. |
| Pan mode | Stereo balance / mono pan (default) |  | How the pan knob works on new tracks. Choices: Stereo balance / mono pan (default); Stereo pan; Dual pan. |
| Pan law (dB) | +0.0 (default) |  | Attenuation at the center, to keep the same loudness while panning. Choices: +0.0 (default); -2.5; -3.0; -4.5; -6.0. |
| Gain compensation (boost pans) | off |  | Raises the sides instead of lowering the center. |
| Pan law taper | Hybrid taper (default) |  | Curve between the center and the sides. Choices: Sine taper; Linear taper; Hybrid taper (default). |
| Always load this project | Normally |  | Opens it without its effects, to repair a project that crashes. Choices: Normally; With FX offline; Bring FX online after load. |

## Project settings > Notes

| Setting | Default | Mine | Description |
|---|---|---|---|
| Title | (empty) |  | Title of the project, for metadata. |
| Author | (empty) |  | Author of the project, for metadata. |
| Notes | (empty) |  | Free text. |
| Show notes on project load | off |  | Opens the notes with the project. |
| Word wrap | on |  | Cuts long lines in the notes. |
