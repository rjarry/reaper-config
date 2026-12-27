#!/bin/sh
# Download the Rust crates that a build would fetch from the network and store them
# in a tarball.
#
# Usage: vendor-crates.sh <source tarball> <output tarball>

set -eu

src=$(realpath "$1")
out=$(realpath "$2")
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT

tar -C "$tmp" --strip-components=1 -xf "$src"
cd "$tmp"
cargo vendor --locked --versioned-dirs cargo-vendor > config.toml
mv config.toml cargo-vendor/

tar --sort=name --mtime=@0 --owner=0 --group=0 --numeric-owner \
	-cf - cargo-vendor | xz -T0 > "$out.tmp"
mv "$out.tmp" "$out"
