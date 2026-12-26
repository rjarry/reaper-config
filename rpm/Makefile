spec = sfizz-ui.spec
commit := $(shell sed -n 's/^%global commit //p' $(spec))
source = sfizz-ui-$(commit).tar.gz
vendor = sfizz-ui-vendor-$(commit).tar.xz
chroots = fedora-44-x86_64 fedora-45-x86_64 fedora-rawhide-x86_64
copr = audio-utils

.PHONY: vendor
vendor: $(vendor)

$(source):
	curl -fL -o $@.tmp https://github.com/sfztools/sfizz-ui/archive/$(commit)/$@
	mv $@.tmp $@

$(vendor): $(source) vendor.sh
	./vendor.sh $< $@

.PHONY: srpm
srpm: $(source) $(vendor)
	rm -rf srpm
	rpmbuild -bs -D "_sourcedir $(CURDIR)" -D "_srcrpmdir $(CURDIR)/srpm" -D "dist %{nil}" \
		-D "_buildhost localhost" $(spec)

.PHONY: mock
mock: $(chroots:%=mock-%)

.PHONY: mock-%
mock-%: srpm
	mock -r $* --resultdir=$(CURDIR)/results/$* --rebuild srpm/*.src.rpm

.PHONY: copr
copr: srpm
	copr-cli build $(copr) srpm/*.src.rpm
