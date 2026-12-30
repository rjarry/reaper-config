# packages to build
pkg = $(patsubst %.spec,%,$(wildcard *.spec))
commit := $(shell sed -n 's/^%global commit //p' sfizz-ui.spec)
vendor = sfizz-ui-vendor-$(commit).tar.xz
pulteqfx := $(shell sed -n 's/^Version: *//p' pulteqfx.spec)
crates = pulteqfx-crates-$(pulteqfx).tar.xz
logic := $(shell sed -n 's/^Version: *//p' reaper-logic.spec)
surge := $(shell sed -n 's/^Version: *//p' surge-xt.spec)
surge_commit = 0e34802
chroots = fedora-44-x86_64 fedora-45-x86_64 fedora-rawhide-x86_64
copr = audio-utils

.PHONY: srpm
srpm: $(pkg:%=srpm-%)

# download the sources and build the source package
.PHONY: srpm-%
srpm-%:
	spectool -g $*.spec
	rm -rf srpm/$*
	rpmbuild -bs -D "_sourcedir $(CURDIR)" -D "_srcrpmdir $(CURDIR)/srpm/$*" -D "dist %{nil}" \
		-D "_buildhost localhost" $*.spec

srpm-sfizz-ui: $(vendor)

$(vendor): vendor.sh
	spectool -g sfizz-ui.spec
	./vendor.sh sfizz-ui-$(commit).tar.gz $@

srpm-pulteqfx: $(crates)

$(crates): vendor-crates.sh
	spectool -g pulteqfx.spec
	./vendor-crates.sh pulteqfx-$(pulteqfx).tar.gz $@

srpm-surge-xt: surge-xt-$(surge)-free.tar.zst

# the license of the Voxengo impulses is not free
surge-xt-$(surge)-free.tar.zst:
	curl -fL -o surge-source-$(surge_commit).tar.gz https://github.com/surge-synthesizer/surge/releases/download/v$(surge)/surge-source-$(surge_commit).tar.gz
	gunzip -c surge-source-$(surge_commit).tar.gz | \
		tar --delete ./resources/data/impulses_3rdparty/Voxengo | zstd -T4 -10 -o $@.tmp
	mv $@.tmp $@

srpm-reaper-logic: reaper-logic-$(logic).tar.gz

reaper-logic-$(logic).tar.gz: ../LICENSE $(wildcard ../extension/*.cpp) ../extension/logic.h ../extension/Makefile
	tar -czf $@ --transform 's,^(.*/)?,reaper-logic-$(logic)/,x' $^

.PHONY: mock
mock: $(chroots:%=mock-%)

.PHONY: mock-%
mock-%: srpm
	mock -r $* --resultdir=$(CURDIR)/results/$* --rebuild $(pkg:%=srpm/%/*.src.rpm)

.PHONY: copr
copr: srpm
	copr-cli build $(copr) $(pkg:%=srpm/%/*.src.rpm)
