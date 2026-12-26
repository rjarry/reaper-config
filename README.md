# reaper-config

My [REAPER](https://www.reaper.fm/) setup for Fedora, tools to bring my old
Logic songs into it, and RPM packages of the plugins I need.

## REAPER settings

Close REAPER, then run:

```
make install
```

This changes `~/.config/REAPER` (set `REAPER_DIR` to use another folder):

- The settings of `config/prefs.ini` are merged into `reaper.ini`. All other
  settings are kept and the previous file is saved as `reaper.ini.bak`.
- `reaper-kb.ini`, where REAPER stores custom keyboard and mouse wheel
  shortcuts, becomes a symlink to the one in `config/`. Changes made in the
  REAPER action list then show up in `git diff`. An existing file is renamed to
  `reaper-kb.ini.~1~`.
- The [SWS](https://www.sws-extension.org/) and
  [js_ReaScriptAPI](https://github.com/juliansader/ReaExtensions) extensions are
  downloaded (x86_64 only) and their checksum is verified.

REAPER itself is not installed.

## Converting Logic songs

`logic2reaper` converts `.logicx` (Logic Pro X) and `.logic` (Logic 7 to 9)
songs to REAPER projects. It only needs Python and never changes the song:

```
python3 -m logic2reaper "My Song.logic" my-song.rpp
```

The output file must not exist. It refers to the audio files of the song where
they are, without copying them. Warnings and the list of plugins used on each
track are printed on the standard error.

Converted: tracks, volume, pan, mute, MIDI and audio regions, loops, take
folders (active take only), fades, tempo and time signature changes, markers,
volume and pan automation.

Not converted yet:

- plugins and instruments, they are only listed
- bus sends
- fade and crossfade shapes
- plugin automation
- `.lso` songs (older versions of Logic)
- EXS24 sampler instruments (`.exs`)

## Plugin packages

`rpm/` holds the packaging of [sfizz-ui](https://github.com/sfztools/sfizz-ui),
a VST3 sampler for SFZ instruments, meant to replace EXS24. To install it from
[COPR](https://copr.fedorainfracloud.org/coprs/rjarry/audio-utils/):

```
sudo dnf copr enable rjarry/audio-utils
sudo dnf install sfizz-ui
```

To work on the package, from the `rpm` folder:

- `make srpm` builds the source package. The first run downloads the sources.
- `make mock` builds it for all supported versions of Fedora, one at a time.
  `make mock-fedora-45-x86_64` only builds one. Results are in `results/`.
- `make copr` uploads the source package to COPR, which builds it. Log in first
  with `fkinit`.

COPR builds have no network access, so `vendor.sh` stores the dependencies of
sfizz-ui in a tarball. To update, change `commit` and `date` in
`sfizz-ui.spec`. To rebuild the same version, increase `Release`.

## Tests

```
make test
```
