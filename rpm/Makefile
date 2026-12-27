# packages to build
pkg = $(patsubst %.spec,%,$(wildcard *.spec))
commit := $(shell sed -n 's/^%global commit //p' sfizz-ui.spec)
vendor = sfizz-ui-vendor-$(commit).tar.xz
pulteqfx := $(shell sed -n 's/^Version: *//p' pulteqfx.spec)
crates = pulteqfx-crates-$(pulteqfx).tar.xz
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

.PHONY: mock
mock: $(chroots:%=mock-%)

.PHONY: mock-%
mock-%: srpm
	mock -r $* --resultdir=$(CURDIR)/results/$* --rebuild $(pkg:%=srpm/%/*.src.rpm)

.PHONY: copr
copr: srpm
	copr-cli build $(copr) $(pkg:%=srpm/%/*.src.rpm)
