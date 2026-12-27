
Name:           surge-xt
Version:        1.4.1
Release:        1%{?dist}
Summary:        Hybrid synthesizer plugin (VST3)
# The other licenses come from JUCE and its bundled libraries
License:        GPL-3.0-or-later AND GPL-3.0-only AND AGPL-3.0-only AND 0BSD AND Apache-2.0 AND BSD-3-Clause AND BSL-1.0 AND HPND-sell-variant AND IJG AND ISC AND MIT AND Zlib
URL:            https://github.com/surge-synthesizer/surge
# Source archive of the release without the impulses that may not be sold, see Makefile
Source0:        %{name}-%{version}-free.tar.zst

ExclusiveArch:  x86_64

BuildRequires:  alsa-lib-devel
BuildRequires:  cmake
BuildRequires:  fontconfig-devel
BuildRequires:  freetype-devel
BuildRequires:  gcc-c++
BuildRequires:  git-core
BuildRequires:  libX11-devel
BuildRequires:  libXcursor-devel
BuildRequires:  libXext-devel
BuildRequires:  libXinerama-devel
BuildRequires:  libXrandr-devel
BuildRequires:  ninja-build
BuildRequires:  pkgconfig(jack)
BuildRequires:  zstd

# Loaded at run time
Requires:       libX11%{?_isa}
Requires:       libXcursor%{?_isa}
Requires:       libXext%{?_isa}
Requires:       libXinerama%{?_isa}
Requires:       libXrandr%{?_isa}

%description
Surge XT is a synthesizer with subtractive, wavetable and FM oscillators, many filters
and effects. This package contains the VST3 plugin, its presets and its wavetables.

%prep
%autosetup -c
# Texts of the licenses of the bundled sources, named after their folder
mkdir licenses
find libs -type f \( -iname '*licen[cs]e*' \
	-o -iname 'copying' -o -iname '*ofl.txt' -o -path '*/jpglib/README' \) \
	-not -path '*/AAX/*' -not -path '*/asio/*' -not -path '*/oboe/*' |
while read -r file; do
	install -m 644 "$file" "licenses/$(echo "$file" | tr '/ ' '-_')"
done

%build
%cmake -G Ninja \
	-DBUILD_SHARED_LIBS=OFF \
	-DCMAKE_BUILD_TYPE=Release \
	-DSURGE_BUILD_CLAP=OFF \
	-DSURGE_BUILD_TESTRUNNER=OFF \
	-DSURGE_COPY_TO_PRODUCTS=OFF \
	-DSURGE_SKIP_WERROR=ON
%cmake_build --target surge-xt_VST3

%install
mkdir -p %{buildroot}%{_prefix}/lib/vst3 %{buildroot}%{_datadir}/surge-xt
# find-debuginfo does not support spaces in file names. The library must have
# the same name as its bundle.
cp -r "%{__cmake_builddir}/src/surge-xt/surge-xt_artefacts/Release/VST3/Surge XT.vst3" \
	%{buildroot}%{_prefix}/lib/vst3/Surge-XT.vst3
cp -r resources/data/* %{buildroot}%{_datadir}/surge-xt/
cd %{buildroot}%{_prefix}/lib/vst3/Surge-XT.vst3/Contents/x86_64-linux
mv "Surge XT.so" Surge-XT.so

%files
%license LICENSE licenses
%doc README.md
%dir %{_prefix}/lib/vst3
%{_prefix}/lib/vst3/Surge-XT.vst3
%{_datadir}/surge-xt
