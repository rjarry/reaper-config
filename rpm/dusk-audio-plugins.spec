%global commit 9a4d594859cac7aa7fbc49e640e361da2f10a656
%global date 20261225
%global shortcommit %{sub %{commit} 1 7}
%global juce_version 8.0.4
# main branch on the date above, see .github/daf-ref
%global daf_commit ed518bbdb5bcfd53d8319fdeadb9e9f290098190

Name:           dusk-audio-plugins
Version:        1.0.0^%{date}git%{shortcommit}
Release:        1%{?dist}
Summary:        Mixing plugins and synthesizer (VST3)
# The other licenses come from JUCE, DAF, their bundled libraries and the fonts
License:        GPL-3.0-or-later AND GPL-3.0-only AND AGPL-3.0-only AND Apache-2.0 AND Bitstream-Vera AND BSD-3-Clause AND HPND-sell-variant AND IJG AND ISC AND MIT AND OFL-1.1 AND Zlib
URL:            https://github.com/dusk-audio/dusk-audio-plugins
Source0:        %{url}/archive/%{commit}/%{name}-%{commit}.tar.gz
Source1:        https://github.com/juce-framework/JUCE/archive/%{juce_version}/JUCE-%{juce_version}.tar.gz
Source2:        https://github.com/dusk-audio/DAF/archive/%{daf_commit}/DAF-%{daf_commit}.tar.gz

ExclusiveArch:  x86_64

BuildRequires:  alsa-lib-devel
BuildRequires:  cmake
BuildRequires:  dbus-devel
BuildRequires:  fontconfig-devel
BuildRequires:  freetype-devel
BuildRequires:  gcc-c++
BuildRequires:  libX11-devel
BuildRequires:  libXcursor-devel
BuildRequires:  libXext-devel
BuildRequires:  libXinerama-devel
BuildRequires:  libXrandr-devel
BuildRequires:  libXtst-devel
BuildRequires:  libglvnd-devel
BuildRequires:  lilv-devel
BuildRequires:  ninja-build

# Loaded at run time
Requires:       libX11%{?_isa}
Requires:       libXcursor%{?_isa}
Requires:       libXext%{?_isa}
Requires:       libXinerama%{?_isa}
Requires:       libXrandr%{?_isa}

%description
This package contains the VST3 version of these plugins of Dusk Audio:

- 4K EQ 2: British console equalizer
- DuskVerb 2: algorithmic reverb
- Multi-Comp and Multi-Comp 2: compressors with several modes (opto, FET, VCA,
  bus, digital and multiband)
- Multi-Q: equalizer with digital, British and tube modes
- Spectrum Analyzer: spectrum and loudness meter
- Sunset Circuits: synthesizer
- Tape Echo 2: tape delay with a spring reverb
- TapeMachine 2: tape emulation

%prep
%setup -q -n %{name}-%{commit} -a 1 -a 2
# Texts of the licenses of the bundled sources, named after their folder
mkdir licenses
find JUCE-%{juce_version}/LICENSE.md JUCE-%{juce_version}/modules DAF-%{daf_commit} -type f \( -iname '*licen[cs]e*' \
	-o -iname 'copying' -o -iname '*ofl.txt' -o -path '*/jpglib/README' \) \
	-not -path '*/AAX/*' -not -path '*/asio/*' -not -path '*/oboe/*' |
while read -r file; do
	install -m 644 "$file" "licenses/$(echo "$file" | tr '/ ' '-_')"
done
cp plugins/shared-daf/THIRD_PARTY_LICENSES.md licenses/

%build
%cmake -G Ninja \
	-DBUILD_SHARED_LIBS=OFF \
	-DCMAKE_BUILD_TYPE=Release \
	-DBUILD_4K_EQ=OFF \
	-DBUILD_CHORD_ANALYZER=OFF \
	-DBUILD_CLAP=OFF \
	-DBUILD_CONVOLUTION_REVERB=OFF \
	-DBUILD_DUSKAMP=OFF \
	-DBUILD_DUSKVERB=OFF \
	-DBUILD_LV2=OFF \
	-DBUILD_TAPE_ECHO=OFF \
	-DBUILD_TAPE_MACHINE=OFF \
	-DDUSK_COPY_AFTER_BUILD=OFF \
	-DJUCE_PATH=$PWD/JUCE-%{juce_version}
%cmake_build --target MultiComp_VST3 MultiQ_VST3 SpectrumAnalyzer_VST3

# These use DAF instead of JUCE and each have their own build
for plugin in 4k-eq:4k-eq-2 DuskVerb:duskverb-2 multi-comp:multi-comp-2 \
		sunset-circuits:sunset-circuits tape-echo:tape-echo-2 TapeMachine:tapemachine-2; do
	name=${plugin#*:}
	cmake -G Ninja -S plugins/${plugin%:*}/daf-plugin -B daf/$name \
		-DCMAKE_BUILD_TYPE=Release \
		-DDAF_PATH=$PWD/DAF-%{daf_commit}
	cmake --build daf/$name %{?_smp_mflags} --target $name-vst3
done

%install
mkdir -p %{buildroot}%{_prefix}/lib/vst3
cp -r %{__cmake_builddir}/bin/VST3/*.vst3 \
	%{__cmake_builddir}/plugins/spectrum-analyzer/*_artefacts/Release/VST3/*.vst3 \
	daf/*/bin/*.vst3 %{buildroot}%{_prefix}/lib/vst3/
# find-debuginfo does not support spaces in file names. The library must have
# the same name as its bundle.
cd %{buildroot}%{_prefix}/lib/vst3
mv "Spectrum Analyzer.vst3" Spectrum-Analyzer.vst3
mv "Spectrum-Analyzer.vst3/Contents/x86_64-linux/Spectrum Analyzer.so" \
	Spectrum-Analyzer.vst3/Contents/x86_64-linux/Spectrum-Analyzer.so

%files
%license LICENSE licenses
%doc README.md
%dir %{_prefix}/lib/vst3
%{_prefix}/lib/vst3/4k-eq-2.vst3
%{_prefix}/lib/vst3/Multi-Comp.vst3
%{_prefix}/lib/vst3/Multi-Q.vst3
%{_prefix}/lib/vst3/Spectrum-Analyzer.vst3
%{_prefix}/lib/vst3/duskverb-2.vst3
%{_prefix}/lib/vst3/multi-comp-2.vst3
%{_prefix}/lib/vst3/sunset-circuits.vst3
%{_prefix}/lib/vst3/tape-echo-2.vst3
%{_prefix}/lib/vst3/tapemachine-2.vst3
