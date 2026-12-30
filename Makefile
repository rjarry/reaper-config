REAPER_DIR ?= $(HOME)/.config/REAPER
PLUGINS = $(REAPER_DIR)/UserPlugins
THEMES = $(REAPER_DIR)/ColorThemes
TEMPLATES = $(REAPER_DIR)/TrackTemplates
SCRIPTS = $(REAPER_DIR)/Scripts
EFFECTS = $(REAPER_DIR)/Effects
SWS = $(PLUGINS)/reaper_sws-x86_64.so
JS = $(PLUGINS)/reaper_js_ReaScriptAPI64.so
AMP = $(HOME)/.vst3/TONE3000.vst3
AMP_PRESETS = $(HOME)/.config/TONE3000/Presets/Factory
# without the space of the original name, which make does not support
FM = $(HOME)/.vst3/Six-Sines.vst3
DELAY = $(HOME)/.vst3/QDelay.vst3
ORGAN = /usr/lib64/lv2/b_synth
# from the reaper-logic package, optional
LOGIC = $(wildcard /usr/lib64/reaper-logic/reaper_logic.so)
SFZ = $(HOME)/.local/share/sfz
PIANO = $(SFZ)/AccurateSalamander
SSO = $(SFZ)/SonatinaSymphonicOrchestra
GUITAR = $(SFZ)/FreePatsDirectGuitar
# Folders of the projects and of the SFZ instruments. They are saved in the settings of
# REAPER and sfizz, and read from there when they are not given.
SONGS ?= $(shell sed -n 's/^defsavepath=//p' $(wildcard $(REAPER_DIR)/reaper.ini) /dev/null)
SAMPLES ?= $(shell python3 -B -m logic_exporter.library)

$(SWS): url = https://github.com/reaper-oss/sws/releases/download/v2.14.0.7/reaper_sws-x86_64.so
$(SWS): sha256 = 4cf0629aeeff346c1ed9a355ce826febfacf9775bd6f49f09b1b4f9f053b8644
$(JS): url = https://raw.githubusercontent.com/juliansader/ReaExtensions/master/js_ReaScriptAPI/v1.310/reaper_js_ReaScriptAPI64.so
$(JS): sha256 = 5b06fd605ebcfed82cea39dabec180fa9905edc58a0d08c629d0672eba5f49ae
$(AMP): url = https://github.com/tone-3000/tone3000-plugin/releases/download/v0.0.14/TONE3000-v0.0.14-linux-x64.tar.gz
$(AMP): sha256 = a498c699f5ad49574c9edd3654f91543d3735cdee40ffb05b201b00abb0adfae
$(FM): url = https://github.com/baconpaul/six-sines/releases/download/v1.2.1/six-sines-Linux-2026-07-20-18ecb36.zip
$(FM): sha256 = 9b5353eebfec3e462c80ed8c0f53c965e6262bb38537518159cce71de7eace41
$(DELAY): url = https://github.com/tiagolr/qdelay/releases/download/v1.2.3/qdelay-linux-v1.2.3.zip
$(DELAY): sha256 = c79035db01c072ac338bc5be54cc456588b47307722f3c0667995815c266794b
# official mirror, linked from https://www.ir.isas.jaxa.jp/~cyamauch/AccurateSalamander/
$(PIANO): url = https://archive.org/download/httpswww.ir.isas.jaxa.jpcyamauchaccuratesalamander/AccurateSalamanderGrandPianoV6.3a_48khz24bit_flac.zip
$(PIANO): sha256 = 06cce9a0056e4deb48f1b2af64b5104717090340c40dde75c7257c42aedceb00
$(SSO): url = https://github.com/peastman/sso/archive/refs/tags/v4.0.zip
$(SSO): sha256 = 5583e19482b0852ca735c6270a8a6106ad0eda29e9cff0292aec1355f8f69564
$(GUITAR): url = https://github.com/freepats/electric-guitar-FSBS-direct/releases/download/2022-09-11/EGuitarFSBS-direct-SFZ+FLAC-20220911.7z
$(GUITAR): sha256 = 7ab2a4551bb8847342d6fd10cc56e0642fcaf43f3be8d665269c4dc9bfbbd599

.PHONY: all
all:
	@echo "usage: make install [SONGS=folder] [SAMPLES=folder]"
	@echo "       make templates"
	@echo "       make library EXS24=folder"
	@echo "       make test"

# REAPER overwrites its config on exit
.PHONY: check-closed
check-closed:
	@if pgrep -x reaper; then echo "error: close REAPER first" >&2; exit 1; fi

.PHONY: check-folders
check-folders:
	$(if $(SONGS),,$(error set SONGS to the folder of your REAPER projects))
	$(if $(SAMPLES),,$(error set SAMPLES to the folder of your SFZ instruments))

# The key map, the scripts, the effects and the track templates are symlinks: changes
# made in REAPER end up here.
.PHONY: install
install: check-folders check-closed $(SWS) $(JS) $(AMP) $(FM) $(DELAY) $(ORGAN)
	mkdir -p $(HOME)/.local/state/REAPER/autosave
	XDG_DOCUMENTS_DIR="$$(xdg-user-dir DOCUMENTS)" SONGS="$(SONGS)" \
		python3 config/merge-ini.py config/prefs.ini $(REAPER_DIR)/reaper.ini
	python3 config/merge-ini.py config/mouse.ini $(REAPER_DIR)/reaper-mouse.ini
	touch $(REAPER_DIR)/reaper-menu.ini
	python3 config/merge-ini.py config/menu.ini $(REAPER_DIR)/reaper-menu.ini
	python3 -B -m logic_exporter.library "$(SAMPLES)"
	python3 -B config/theme.py config/theme.ini $(THEMES)/Default_7.0.ReaperThemeZip \
		$(THEMES)/Logic.ReaperThemeZip
	cp config/libSwell-user.colortheme $(REAPER_DIR)/
	[ $(REAPER_DIR)/reaper-kb.ini -ef config/reaper-kb.ini ] || \
		ln -s --backup=numbered $(CURDIR)/config/reaper-kb.ini $(REAPER_DIR)/reaper-kb.ini
	mkdir -p $(REAPER_DIR)/Cursors
	cp config/cursors/*.cur $(REAPER_DIR)/Cursors/
	mkdir -p $(SCRIPTS)
	ln -sfn $(CURDIR)/config/scripts $(SCRIPTS)/reaper-config
	mkdir -p $(EFFECTS)
	ln -sfn $(CURDIR)/config/effects $(EFFECTS)/reaper-config
	mkdir -p $(TEMPLATES)
	ln -sfn $(CURDIR)/config/templates $(TEMPLATES)/reaper-config
	python3 -B -m logic_exporter.templates restore config/templates
	[ $(SCRIPTS)/__startup.lua -ef config/scripts/__startup.lua ] || \
		ln -s --backup=numbered $(CURDIR)/config/scripts/__startup.lua $(SCRIPTS)/__startup.lua
	$(if $(LOGIC),ln -sf $(LOGIC) $(PLUGINS)/)

# write the copies of the track templates that git tracks
.PHONY: templates
templates:
	python3 -B -m logic_exporter.templates strip config/templates

$(SWS) $(JS): | check-closed
	mkdir -p $(@D)
	curl -fL -o $@.tmp $(url)
	echo "$(sha256)  $@.tmp" | sha256sum -c
	mv $@.tmp $@

$(AMP): | check-closed
	mkdir -p $(@D) $(AMP_PRESETS)
	curl -fL -o $@.tar.gz $(url)
	echo "$(sha256)  $@.tar.gz" | sha256sum -c
	mkdir $@.tmp
	tar -xf $@.tar.gz -C $@.tmp --strip-components=1
	cp $@.tmp/factory-presets/* $(AMP_PRESETS)/
	mv $@.tmp/TONE3000.vst3 $@
	rm -r $@.tmp $@.tar.gz

# the library must have the same name as its folder
$(FM): | check-closed
	mkdir -p $(@D)
	curl -fL -o $@.zip $(url)
	echo "$(sha256)  $@.zip" | sha256sum -c
	unzip -qo $@.zip 'six-sines_assets/Six Sines.vst3/*' -d $@.tmp
	mv $@.tmp/six-sines_assets/Six\ Sines.vst3 $@.tmp/new
	mv $@.tmp/new/Contents/x86_64-linux/Six\ Sines.so $@.tmp/new/Contents/x86_64-linux/Six-Sines.so
	mv $@.tmp/new $@
	rm -r $@.tmp $@.zip

$(DELAY): | check-closed
	mkdir -p $(@D)
	curl -fL -o $@.zip $(url)
	echo "$(sha256)  $@.zip" | sha256sum -c
	unzip -qo $@.zip 'qdelay-linux/VST3/*' -d $@.tmp
	mv $@.tmp/qdelay-linux/VST3/QDelay.vst3 $@
	rm -r $@.tmp $@.zip

$(ORGAN): | check-closed
	sudo dnf install lv2-setBfree-plugins

$(PIANO) $(SSO):
	mkdir -p $(@D)
	curl -fL --retry 5 -o $@.zip $(url)
	echo "$(sha256)  $@.zip" | sha256sum -c
	unzip -qo $@.zip -d $@.tmp
	mv $@.tmp $@
	rm $@.zip

$(GUITAR):
	mkdir -p $(@D)
	curl -fL --retry 5 -o $@.7z $(url)
	echo "$(sha256)  $@.7z" | sha256sum -c
	7z x -o$@.tmp $@.7z
	mv $@.tmp/* $@
	rm -r $@.tmp $@.7z

# files that exist are kept
.PHONY: library
library: $(PIANO) $(SSO) $(GUITAR)
	$(if $(SAMPLES),,$(error set SAMPLES to the folder of your SFZ instruments))
	$(if $(EXS24),,$(error set EXS24 to the folder of your EXS24 instruments and samples))
	python3 -B -m logic_exporter.exs2sfz -s "$(EXS24)" "$(SAMPLES)"
	python3 -B -m logic_exporter.substitutes "$(SAMPLES)"

.PHONY: test
test:
	PYTHONPATH=.:config python3 -B -m unittest discover tests
