#!/bin/sh
# Download the sources that the build of sfizz-ui would fetch from the network
# and store them in a tarball.
#
# Usage: vendor.sh <sfizz-ui source tarball> <output tarball>

set -eu

src=$(realpath "$1")
out=$(realpath "$2")
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT

mkdir "$tmp/src" "$tmp/vendor"
tar -C "$tmp/src" --strip-components=1 -xf "$src"

# keep the options in line with sfizz-ui.spec, they select the dependencies
cmake -S "$tmp/src" -B "$tmp/build" -G Ninja \
	-DCMAKE_BUILD_TYPE=Release \
	-DCPM_SOURCE_CACHE="$tmp/vendor/cpm" \
	-DPLUGIN_CLAP=OFF \
	-DPLUGIN_LV2=OFF \
	-DSFIZZ_UI_STANDALONE=OFF

# visage does not use CPM for these
for name in freetype glslang spirv_cross; do
	mv "$tmp/build/_deps/$name-src" "$tmp/vendor/$name"
done

find "$tmp/vendor" -name .git -prune -exec rm -rf {} +
find "$tmp/vendor" -name '*.lock' -size 0 -delete

tar -C "$tmp" --sort=name --mtime=@0 --owner=0 --group=0 --numeric-owner \
	-cf - vendor | xz -T0 > "$out.tmp"
mv "$out.tmp" "$out"
