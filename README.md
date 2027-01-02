# reaper-config

My [REAPER](https://www.reaper.fm/) setup for Fedora, tools to bring my old
Logic songs into it, and RPM packages of the plugins I need.

## REAPER settings

Close REAPER, then give the folder of the projects and the one of the SFZ
instruments:

```
make install SONGS=/path/to/songs SAMPLES=/path/to/samples
```

They are saved in the settings of REAPER and sfizz. After that, `make install`
is enough, and uses the current ones even if they were changed in these
programs.

`make install` changes `~/.config/REAPER` (set `REAPER_DIR` to use another
folder):

- The settings of `config/prefs.ini` are merged into `reaper.ini`. All other
  settings are kept and the previous file is saved as `reaper.ini.bak`. Waveform
  caches (`.reapeaks`) go to `~/.cache/reaper/peaks` instead of next to the
  audio files. New projects go to `SONGS`. Recordings go to `REAPER` in the
  documents folder of `~/.config/user-dirs.dirs` only when their project is not
  saved.
  - Files recorded or imported in a project go to its `media` folder.
  - Projects are saved every 5 minutes to `~/.local/state/REAPER/autosave`, which
    replaces the `Backups` folder of each project. To restore a backup, copy it
    next to its project first, otherwise its audio files may not be found.
  - Dragging the edge of an item does not loop it, and stops at the end of the
    audio file. To loop an item, press L first.
  - No fades are added to split and recorded items, nor when playback starts.
  - REAPER starts with a new project, does not ask what to do with new
    recordings, and discards incomplete takes of loop recordings.
  - New tracks are not armed, even when they are selected. Audio tracks do not
    play their input, instruments do once they are armed. REAPER warns when
    recording starts without any armed track.
  - The piano roll shows the items that are selected in the arrange view.
  - The ruler shows bar numbers without time. Items have no buttons, and their
    name is inside.
- A dark theme that looks like Logic Pro X is created from the default theme of
  REAPER and selected. Its colors and text sizes are in `config/theme.ini`, the
  position of the buttons of the mixer in `config/mixer.rtconfig`. The ones of
  the menus and dialogs are in `config/libSwell-user.colortheme`. The mouse
  pointers in `config/cursors` replace the ones of REAPER.
- Most buttons are hidden, also in `config/theme.ini`. The ones left in the main
  toolbar are in `config/menu.ini`. Effects are added in the mixer.
- The scripts of `config/scripts` are linked in the `Scripts` folder. The ones
  that keep running are started with REAPER, the others have a shortcut:
  - `control-bar.lua` replaces the transport with a bar that looks like the one
    of Logic. Double-click on the position, tempo or signature to change them.
    The button on the right switches between the channel strips and the full
    mixer.
  - `inspector.lua` shows the channel strips of the selected track and its
    output in the mixer, on the left. Click on a send to show its destination
    instead of the output. This uses the mixer visibility of the tracks, which
    is saved in projects: the full mixer always shows all tracks.
  - `play.lua` (space bar) starts from the beginning of the loop if repeat is
    on.
  - `new-track.lua` (Ctrl+T) asks for the name and the type of the new track: mono
    or stereo audio, instrument, bus or track template. Buses are only visible in
    the mixer. `add-button.lua` opens the same dialog from the (+) button below
    the tracks.
  - `loop.lua` turns repeat on when a loop region is selected in the ruler.
    Click on the region or turn repeat off to clear it.
  - `space.py` makes the space bar work when a plugin window is focused, except
    in its text fields where spaces cannot be typed anymore. It needs
    `python3-xlib`.
  - `piano-roll.lua` changes the velocity of the selected notes when one is
    dragged up or down with the right button. Its value is shown next to the
    mouse and it plays with the instrument of its track. Double-click on the
    handle at the top of the piano roll to close it. The gestures of the left
    button are in `config/mouse.ini`, with those of the arrange view: Alt+click or
    Alt+drag on a track creates a MIDI item, Alt+drag on an item copies it, and
    dragging a fade changes the fades of all selected items.
    Clicks only move the edit cursor in the ruler. In the arrange view and the piano
    roll, a left drag on an empty area selects items or notes, and a right drag also
    selects the time and moves the edit cursor to its start.
  - `ruler.lua` shows the tempos and time signatures as boxes above the bar
    numbers. Drag a box to move its start. Double-click or right-click on its
    value to edit it, or elsewhere to insert a change under the mouse. Tempos
    move on the grid, and signatures from bar to bar. The lanes of markers and
    regions only appear in projects that have some.
- The plugin of the `extension` folder, when it is installed, replaces the
  scripts that keep running, except the control bar. It gets the events of REAPER
  instead of looking for changes 30 times per second. It can also copy notes when
  Ctrl is pressed after the start of a drag in the piano roll, and gives the notes
  added with Alt the velocity of the last selected one. Install the
  `reaper-logic` package, see below, then run `make install` again. Delete
  `UserPlugins/reaper_logic.so` to go back to the scripts.
- The effects of `config/effects`, used by the converted songs, are linked in
  the `Effects` folder.
- The track templates of `config/templates` are linked in the `TrackTemplates`
  folder, see below.
- `reaper-kb.ini`, where REAPER stores custom keyboard and mouse wheel
  shortcuts, becomes a symlink to the one in `config/`. Changes made in the
  REAPER action list then show up in `git diff`. An existing file is renamed to
  `reaper-kb.ini.~1~`.
  - In the arrange view, L turns the loop of the selected items on or off and J
    joins them. M and S mute and solo the selected items, or the selected tracks
    if a track was clicked last (`mute.lua` and `solo.lua`). B splits items at
    the time selection, or at the edit cursor if there is none. L, M and S do
    not lock the project, insert a marker and split items anymore.
  - R and T zoom out and in, C toggles repeat, K toggles the metronome, O shows
    the media explorer, Backspace deletes, and the parentheses go to the
    previous and next markers.
  - Alt+T shows or hides the tempo curve and the master track together. By
    default, it does not hide the track.
  - Two fingers on a trackpad, or the mouse wheel, scroll in both directions and
    zoom when Ctrl is held. With a mouse, hold Shift to scroll or zoom
    horizontally.
  - Enter goes to the start of the song, in the piano roll too (`start.lua`),
    instead of starting playback.
  - In the piano roll, B splits the selected notes, instead of S, M mutes them
    and J joins them. Ctrl+Shift+Up and Down move them by one octave.
- The [SWS](https://www.sws-extension.org/) and
  [js_ReaScriptAPI](https://github.com/juliansader/ReaExtensions) extensions are
  downloaded (x86_64 only) and their checksum is verified.
- The [TONE3000](https://github.com/tone-3000/tone3000-plugin) amplifier
  simulator is downloaded (x86_64 only) to `~/.vst3`, and its checksum is
  verified. It is not a package since builds without an API key cannot sign in.
  To update it, change its version and checksum in the `Makefile` and delete
  `~/.vst3/TONE3000.vst3`.
- The [Six Sines](https://github.com/baconpaul/six-sines) FM synthesizer, which
  replaces FM7, is downloaded to `~/.vst3` in the same way.
- The [QDelay](https://github.com/tiagolr/qdelay) delay, which replaces the ones
  of Logic, is downloaded to `~/.vst3` in the same way.
- [setBfree](https://github.com/pantherb/setBfree), an emulation of the Hammond
  B3, is installed from the Fedora repositories with `sudo dnf`.
- sfizz is set to search instruments in `SAMPLES`.

REAPER itself is not installed.

## Converting Logic songs

`logic_exporter` converts `.logicx` (Logic Pro X), `.logic` (Logic 7 to 9) and
`.lso` (Logic 5 and 6) songs to REAPER projects. It only needs Python 3.10 or
later and never changes the song:

```
python3 -m logic_exporter "My Song.logic" my-song.RPP
```

The output file must not exist. It refers to the audio files of the song where
they are, without copying them. Warnings and the list of plugins used on each
track are printed on the standard error.

Converted: tracks, buses, sends, volume, pan, mute, MIDI and audio regions,
loops, take folders (active take only), fades, tempo and time signature changes,
markers, volume and pan automation, colors of the MIDI regions. Audio regions
have the default blue of Logic and tracks have the main color of their regions.
Tracks that name the sections of old songs with empty regions become markers.
Apple Loops in AIFF files are played at the tempo of the song, without changing
their pitch.

GoldVerb, PlatinumVerb and Space Designer are replaced with
[Septima](https://github.com/chmaha/septima). For Space Designer, the name of
the impulse response gives the type of space and its decay. The level of these
reverbs is an estimate. Gated and personal impulse responses are played by
ReaVerb, if they are in the folders of `-s` (see below). AVerb, SilverVerb,
EnVerb, TrueVerb, UAD DreamVerb and Native Reverb become Septima too, with few
or none of their settings.

Stereo Delay and Tape Delay become QDelay, which follows the tempo when the
delay is a straight, dotted or triplet note. It has a single feedback for both
sides, and none from one side to the other. Chorus, Ensemble, Flanger, Phaser
and Tremolo become the JSFX of REAPER, the depth of their modulation is a guess.
Scanner Vibrato too, with a very short delay that moves. Modulation Delay
becomes QDelay, and Delay Designer too when its taps are evenly spaced: they are
replaced by a feedback. Sample Delay is a QDelay without feedback. Rotor Cabinet
becomes the rotary speaker of setBfree.

Fat EQ and the equalizer of URS Strip Pro become the British mode of Multi-Q.
The bands that it does not have, such as very narrow ones, go to a ReaEQ after
it. The levels of the compressor of Strip Pro are estimates. UAD Pultec becomes
PultEQFx, followed by a ReaEQ for the mids of the Pro version. The Q and REQ
equalizers of Waves become the digital mode of Multi-Q.

Channel EQ and Linear Phase EQ become ReaEQ and Limiter becomes ReaLimit. ReaEQ
has no cuts of 6 or 18 dB per octave, the closest slope is used and reported.
ReaLimit keeps its default release.

Gain is a ReaEQ without bands. On drums and vocals, Distortion becomes the JSFX
of REAPER with the same name, its curve is a guess. SubBass becomes "Sub bass",
in `config/effects`. The wah of Guitar Rig 2 is an equalizer with a moving bell.

The effects that only a few songs use become the ones of REAPER: S1 Imager and
Direction Mixer (Stereo Field Manipulator), Spreader (Pseudo-Stereo), Doubler
and Vocal Transformer (ReaPitch), Pitch Correction (ReaTune, to set by hand),
Exciter, DeEsser, Ringshifter (phaser). Bitcrusher becomes the one of
`config/effects`. REAPER only finds the effects of that folder after
`make install`.

Adaptive Limiter and L1 become ReaLimit, as well as UAD Precision Limiter and
Ozone, but without their settings. Multipressor becomes the multiband mode of
Multi-Comp.

Compressors become Multi-Comp, in its digital mode which has the same settings:
the ones of Logic (with ReaLimit after it when their limiter is on), Renaissance
Compressor and C1. The automatic gain of Silver Compressor was measured on the
bounce of a song. UAD 1176LN uses the FET mode and UAD LA2A the opto one. RVox
uses the classic VCA mode, followed by ReaLimit since it has a limiter. MJUC jr
and UAD Fairchild become Unfairboy 067. The ratio of RVox and the threshold of
MJUC jr are guesses. UAD plugins only store the position of the knobs, so set
their levels by ear.

blockfish becomes the soft clipper of REAPER, since its output is saturated.
Multi-Comp comes first if it also compresses, with estimated levels.

Gates become ReaGate, including the one of RVox which is approximate. C1 becomes
"Band dynamics" when it only works on one band. That effect is in
`config/effects`.

Guitar Amp Pro, Amp Designer, Bass Amp, Amplitube, Guitar Rig 2 and the
distortion pedals become TONE3000, with one of these factory presets. There is a
single one per track: the pedals are ignored when there is an amplifier. To use
another sound, save a preset in the plugin with one of these names:

- `bass`: "Ampeg Bass Drive", on tracks with "bass" in their name
- `lead`: "Bogner Fullstack", for lead amplifiers, or with "lead", "solo" or
  "kirk" in the name of the track or of the Logic preset
- `rhythm`: "Mesa Pitch Shift", with its pitch shift disabled, for the other
  high gain amplifiers
- `clean`: "Matchless Crunch", for the rest and for "Angus On SG"
- `overdrive`: "Marshall Bluesbreaker", for Overdrive and Distortion
- `fuzz`: "Stereo Fuzz", for Fuzz-Wah, whose wah is ignored

The gain knob of the song changes the input level of the preset. The other knobs
are ignored, since they were set for another amplifier. The captures are copied
into the project, which works without the presets. `~/.config/TONE3000/Presets`
is not in this repository, as most captures cannot be redistributed: make a
backup of it.

The electric pianos (EVP88, E-Piano) and the clavinet (EVD6) become ToneWerk.
The model, volume, equalizer, drive, release, tremolo, chorus and phaser of
EVP88 are converted. The clavinet is lowered by one octave, like in Logic. Its
wah, modulation and pickups are not converted. ToneWerk needs a few seconds
after the song is open before it makes any sound. The clavinets that imitate a
guitar become a sampled one, see below.

The ES1 and EFM1 synthesizers become Surge XT. Logic does not document the units
of their filter, drive, FM and modulations: these are estimates, check them by
ear. Filter FM and LFOs that follow the tempo in ES1, and the waveforms of the
modulator of EFM1 are reported and not converted.

ES2 becomes Surge XT too. Its manual documents the depths of the modulations,
but the detuning of doubled notes is an estimate. The Digiwaves become
triangles. The distortion and the modulations that Surge XT cannot do are
reported and not converted.

ES P and ES E become Surge XT with a simple patch, and so do the pads of
Sculpture. The settings of Pro-53 cannot be read, it always has the same sound.

The EVB3 organ becomes setBfree. The drawbars, scanner vibrato, volume and rotor
speed are converted, as well as the harmonic of the percussion. Its level and
decay, the distortion, reverb, equalizer and morphing are not. All notes go to
the upper manual, the ones above its 5 octaves are lowered.

FM7 becomes Six Sines. The matrix, tuning, envelopes, key scaling and velocity
come from the song. An operator of Six Sines only modulates the next ones: they
are reordered, and the modulations that loop back are reported and not
converted. There is no filter, the operators that go through it are only made
quieter. The strength of the modulations, the speed of the LFOs and most
waveforms are estimates. The effects, pitch envelope, portamento, noise and
saturator are ignored.

Plugins that are bypassed in the song are bypassed in the project too. The
automation of the bypass, the frequencies of Channel EQ and the wah of Guitar
Rig is converted, the one of the other settings is not.

Not converted yet:

- plugins and instruments other than the ones above, they are only listed
- fade and crossfade shapes
- automation of the plugins, except the one above

### Song folders

When the output is a new folder instead of a `.RPP` file, the audio files are
copied to it and the project uses relative paths, so the folder can be moved.
The files that are missing next to the song are searched by name in the folders
of `-s`:

```
python3 -m logic_exporter -s ~/samples "My Song.logic" ~/songs/jazz/my_song
```

This creates `my_song.RPP`, `audio/` and `report.txt`, which has the warnings
and the replaced plugins.

### Pro Tools sessions

The `.ptf` sessions of Pro Tools 7 are converted the same way. The output must be
a folder, because the two mono files of each stereo recording are merged into
one:

```
python3 -m logic_exporter "My Session.ptf" ~/songs/metal/my_session
```

Converted: audio clips, fades and crossfades with their curves, tracks, aux
inputs, buses, sends, master fader, volume, pan, mute, volume automation, manual
tempo, time signature changes and inserts. The Waves, URS and UAD plugins become
the same ones as for Logic songs. The mono tracks follow the pan law of Pro
Tools, which is 2.5 dB lower in the center.

Not converted, with a warning: MIDI, tempo changes, the width of stereo tracks,
the playlists that are not selected, and the automation of the pan, mute and
sends. The automation of the plugins is ignored without a warning. Tracks that
are not active are muted. L2007 Mastering Limiter becomes ReaLimit without its
settings, which are not in the session.

### EXS24 tracks

With `-s`, a folder where EXS24 instruments and their samples are searched in
all sub folders, the instruments are converted and loaded in sfizz (see below):

```
python3 -m logic_exporter -s ~/samples "My Song.logic" my-song.RPP
```

Other samplers also need `-s`. They play instruments of the library, chosen in
`logic_exporter/samplers.py`:

- Battery 2 and 3: the kit stored in the song, with its own samples. Only the
  layout, the volume, the pan, the pitch and the mute groups of the cells are
  used. `DrumKIT Diabeteman` if some samples are missing
- Drumkit From Hell: `DrumKIT Diabeteman`. Its layout is not documented, it was
  deduced from the rhythm of a few songs
- Ultrabeat and Stylus RMX: `EXS 808`, or `DrumKIT Diabeteman` for acoustic
  sounds
- Trilogy: a bass with a similar name
- Percussion: `Pop Kit`, with a layout that is a guess
- The Grand: Salamander
- Sculpture: mallets, harp and raw guitar, also for its default sound
- Clav, and EVD6 when "guitar" is in the name of the track or of the preset:
  raw guitar, one octave below the notes

The samples of the raw guitar have no effect. When the song has no amplifier
after it, TONE3000 is added with the `clean` preset, `lead` for the lost lead
guitar of Logic, or `rhythm` for its power chords, whose notes get a fifth. The
notes that this guitar does not have are moved by whole octaves.

The instruments are added to the library, which is shared by all songs. A song
has its own settings for each instrument: when they change the result, another
SFZ file is added next to the first one, such as `fender_jazz_1_my_song.sfz`.
Existing files are never changed, and used again by the songs with the same
settings. The settings are ignored for `DrumKIT Diabeteman`, which is the same
in all songs.

Instruments of the Logic library are replaced by the closest ones I have or by
free ones, see `logic_exporter/substitutes.py` and `samplers.py`. A warning is printed for each of
them, and for instruments which are not found.

## Instrument library

The library is in the SFZ folder of sfizz (`SAMPLES`), with one folder per
instrument which holds everything it needs, such as `drums/exs_909/exs_909.sfz`
and `drums/exs_909/samples/`. The names only have lower case letters, digits and
underscores.

```
make library EXS24=/path/to/exs24
```

This converts all EXS24 instruments of a folder, and adds the free ones that
replace the instruments of the Logic library. These are downloaded to
`~/.local/share/sfz` (2 GB):

- [Accurate-Salamander](https://www.ir.isas.jaxa.jp/~cyamauch/AccurateSalamander/)
  (CC-BY), a grand piano
- [Sonatina Symphonic Orchestra](https://github.com/peastman/sso) (CC Sampling
  Plus 1.0), for strings, brass, flute and choir
- [FreePats direct electric guitar](https://freepats.zenvoid.org/ElectricGuitar/clean-electric-guitar.html)
  (CC0)

The projects refer to the instruments with paths relative to the folder set in
sfizz ("User SFZ folder"). To work without the network, copy the library
anywhere and change this setting. It needs the sfizz-ui package of this
repository: other builds replace these paths with absolute ones when a project
is saved.

`exs2sfz` converts EXS24 instruments to the library. `-s` is a folder where the
samples are searched, in all sub folders. All instruments of `~/samples` are
converted, or only the ones given before the last argument. If several have the
same name, the first folder in alphabetical order wins:

```
python3 -m logic_exporter.exs2sfz -s ~/samples ~/library
```

The samples are copied, the original files are not changed.

Two things are guesses, compare with Logic when in doubt: how the volume follows
the velocity (`amp_velcurve_1` in the SFZ files) and the envelope times.
Filters, glide, unison, random selection, conditional groups and the modulation
matrix (including vibrato with the modulation wheel) are not converted.

## Track templates

`config/templates` has instruments of the library with their effects, ready to
insert from the `reaper-config` menu of the track templates:

- `drums_funk` and `drums_metal`: compressor, equalizer and reverb
- `bass_funk` (finger), `bass_metal` (pick, through an amplifier) and
  `bass_electro`
- `guitar_clean`, `guitar_blues`, `guitar_crunch`, `guitar_metal_rhythm` and
  `guitar_metal_lead`: the raw guitar through different amplifiers
- `guitar_nylon`
- `piano_grand`: Salamander without effects

To change one, save the track over it (Save tracks as track template), in the
`reaper-config` folder. The `.RTrackTemplate` files that REAPER uses contain the
captures of TONE3000, which cannot be redistributed, and git ignores them. Write
their versioned copies without the captures, then commit them:

```
make templates
```

This fails if a capture is not in one of the presets of TONE3000: save it there
first. `make install` creates the templates that do not exist from these copies,
with the captures of the presets. It never replaces an existing one: delete the
`.RTrackTemplate` file to go back to the versioned copy. To remove a template,
delete both files.

## Plugin packages

`rpm/` holds the packaging of `reaper-logic`, made from the `extension` folder,
and of VST3 plugins:

- [sfizz-ui](https://github.com/sfztools/sfizz-ui), a sampler for SFZ
  instruments, replaces EXS24
- [septima](https://github.com/chmaha/septima), an algorithmic reverb, replaces
  the ones of Logic
- [dusk-audio-plugins](https://github.com/dusk-audio/dusk-audio-plugins):
  Multi-Comp, a compressor that replaces most of the ones of Logic, Waves and
  UAD, and also 4K EQ 2, DuskVerb 2, Multi-Comp 2 (not used by the converted
  songs), Multi-Q, which replaces Fat EQ and the equalizers of URS and Waves,
  Spectrum Analyzer, Sunset Circuits (a synthesizer), Tape Echo 2 and
  TapeMachine 2
- [unfairboy-067](https://github.com/mfabbrj/unfairboy-067), a vari-mu
  compressor, replaces MJUC jr and the UAD Fairchild
- [apurrr2500](https://github.com/SpeakingColors/Apurrr2500), a bus compressor
  modeled after the API 2500
- [pulteqfx](https://github.com/BurningTreeC/pulteqfx), an equalizer modeled
  after the Pultec ones, replaces UAD Pultec
- [tonewerk](https://github.com/Michi71/ToneWerk), Rhodes, Wurlitzer, Clavinet
  and piano instruments, replaces EVP88, E-Piano and EVD6
- [surge-xt](https://github.com/surge-synthesizer/surge), a synthesizer,
  replaces ES1, ES2, EFM1, ES P, ES E, Pro-53 and some sounds of Sculpture

To install them from
[COPR](https://copr.fedorainfracloud.org/coprs/rjarry/audio-utils/):

```
sudo dnf copr enable rjarry/audio-utils
sudo dnf install apurrr2500 dusk-audio-plugins pulteqfx reaper-logic septima \
  sfizz-ui surge-xt tonewerk unfairboy-067
```

To work on the packages, from the `rpm` folder:

- `make srpm` builds the source packages. The first run downloads the sources.
- `make mock` builds them for all supported versions of Fedora, one at a time.
  `make mock-fedora-45-x86_64` only builds for one. Results are in `results/`.
- `make copr` uploads the source packages to COPR, which builds them. Log in
  first with `fkinit`.

Add `pkg=septima` to work on a single package.

COPR builds have no network access, so `vendor.sh` stores the dependencies of
sfizz-ui in a tarball, and `vendor-crates.sh` the ones of pulteqfx, which needs
`cargo`. The plugins made with JUCE each contain the version that their authors
use.

To update, change `Version`, or `commit` and `date`, in the spec. Then check the
version of the bundled sources:

- reaper-logic: `sdk_commit` and `wdl_commit` are the last commits of the SDK of
  REAPER and of WDL
- septima: `juce_commit` is the commit of its `libs/JUCE` submodule
- apurrr2500 and unfairboy-067: `juce_version` is in their `CMakeLists.txt`
- dusk-audio-plugins: `juce_version` is in `.github/workflows/build.yml`, and
  `daf_commit` is the last commit of [DAF](https://github.com/dusk-audio/DAF) at
  that date
- pulteqfx: `skia_version` is in the metadata of the `skia-bindings` crate, and
  `wuffs_commit` in the `DEPS` file of Skia
- tonewerk: `juce_commit` and `cmake_commit` are submodules
- surge-xt: `surge_commit`, in `rpm/Makefile`, is in the name of the source
  archive of the release. The archive is repacked without the Voxengo impulses,
  their license is not free.

To rebuild the same version, increase `Release`.

## Tests

```
make test
```

## License

GPL-3.0-only, see [LICENSE](LICENSE). The layout of the EXS24 files comes from
[ConvertWithMoss](https://github.com/git-moss/ConvertWithMoss) (LGPL-3.0) and
the one of the Logic Pro X songs from
[LogicProFormatWriter](https://github.com/jonkubis/LogicProFormatWriter) (MIT).
The encryption and the clips of the Pro Tools sessions come from
[ptformat](https://github.com/zamaudio/ptformat) (LGPL-2.1-or-later).

This project is not affiliated with Apple or Avid. Logic Pro and EXS24 are
trademarks of Apple Inc. Pro Tools is a trademark of Avid Technology, Inc.
