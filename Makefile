REAPER_DIR ?= $(HOME)/.config/REAPER
PLUGINS = $(REAPER_DIR)/UserPlugins
THEMES = $(REAPER_DIR)/ColorThemes
SWS = $(PLUGINS)/reaper_sws-x86_64.so
JS = $(PLUGINS)/reaper_js_ReaScriptAPI64.so

$(SWS): url = https://github.com/reaper-oss/sws/releases/download/v2.14.0.7/reaper_sws-x86_64.so
$(SWS): sha256 = 4cf0629aeeff346c1ed9a355ce826febfacf9775bd6f49f09b1b4f9f053b8644
$(JS): url = https://raw.githubusercontent.com/juliansader/ReaExtensions/master/js_ReaScriptAPI/v1.310/reaper_js_ReaScriptAPI64.so
$(JS): sha256 = 5b06fd605ebcfed82cea39dabec180fa9905edc58a0d08c629d0672eba5f49ae

.PHONY: all
all:
	@echo "usage: make install | make test"

# REAPER overwrites its config on exit
.PHONY: check-closed
check-closed:
	@if pgrep -x reaper; then echo "error: close REAPER first" >&2; exit 1; fi

# The key map is a symlink: changes made in the REAPER action list end up here.
.PHONY: install
install: check-closed $(SWS) $(JS)
	python3 config/merge-ini.py config/prefs.ini $(REAPER_DIR)/reaper.ini
	python3 -B config/theme.py config/theme.ini $(THEMES)/Default_7.0.ReaperThemeZip \
		$(THEMES)/Logic.ReaperThemeZip
	cp config/libSwell-user.colortheme $(REAPER_DIR)/
	[ $(REAPER_DIR)/reaper-kb.ini -ef config/reaper-kb.ini ] || \
		ln -s --backup=numbered $(CURDIR)/config/reaper-kb.ini $(REAPER_DIR)/reaper-kb.ini

$(SWS) $(JS): | check-closed
	mkdir -p $(@D)
	curl -fL -o $@.tmp $(url)
	echo "$(sha256)  $@.tmp" | sha256sum -c
	mv $@.tmp $@

.PHONY: test
test:
	PYTHONPATH=.:config python3 -B -m unittest discover tests
