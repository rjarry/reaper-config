# Submodules of the release
%global juce_commit 7b80acdfae01da3c1a116fad428dc60f2030d325
%global cmake_commit efeb343bc05fe40a775f10bb0497c2123df1bf43

Name:           tonewerk
Version:        0.5.4
Release:        1%{?dist}
Summary:        Electric and acoustic piano plugin (VST3)
# The other licenses come from JUCE, its bundled libraries, the font and the samples
License:        GPL-3.0-or-later AND AGPL-3.0-only AND Apache-2.0 AND BSD-3-Clause AND CC-BY-3.0 AND CC0-1.0 AND HPND-sell-variant AND IJG AND ISC AND LicenseRef-Fedora-Public-Domain AND MIT AND OFL-1.1 AND Zlib
URL:            https://github.com/Michi71/ToneWerk
Source0:        %{url}/archive/v%{version}/%{name}-%{version}.tar.gz
Source1:        https://github.com/juce-framework/JUCE/archive/%{juce_commit}/JUCE-%{juce_commit}.tar.gz
Source2:        https://github.com/sudara/cmake-includes/archive/%{cmake_commit}/cmake-includes-%{cmake_commit}.tar.gz

ExclusiveArch:  x86_64

BuildRequires:  alsa-lib-devel
BuildRequires:  cmake
BuildRequires:  fontconfig-devel
BuildRequires:  freetype-devel
BuildRequires:  gcc-c++
BuildRequires:  libX11-devel
BuildRequires:  libXcomposite-devel
BuildRequires:  libXcursor-devel
BuildRequires:  libXext-devel
BuildRequires:  libXi-devel
BuildRequires:  libXinerama-devel
BuildRequires:  libXrandr-devel
BuildRequires:  libXrender-devel
BuildRequires:  ninja-build

# Loaded at run time
Requires:       libX11%{?_isa}
Requires:       libXcursor%{?_isa}
Requires:       libXext%{?_isa}
Requires:       libXi%{?_isa}
Requires:       libXinerama%{?_isa}
Requires:       libXrandr%{?_isa}

%description
ToneWerk plays electric pianos (Rhodes, Wurlitzer, Pianet), a Clavinet, a grand and
an upright piano. This package contains the VST3 plugin.

%prep
%setup -q -n ToneWerk-%{version} -a 1 -a 2
rmdir JUCE cmake
mv JUCE-%{juce_commit} JUCE
mv cmake-includes-%{cmake_commit} cmake
# The tests download Catch2 and the CLAP plugin needs more submodules
sed -i -e '/^include(CPM)$/d' -e '/^pamplejuce_add_tests()$/d' \
	-e '/clap-juce-extensions/d' -e '/^clap_juce_extensions_plugin(/,/)$/d' \
	-e 's/COPY_PLUGIN_AFTER_BUILD TRUE/COPY_PLUGIN_AFTER_BUILD FALSE/' CMakeLists.txt
sed -i '/Tests.cmake/d' cmake/PamplejuceFunctions.cmake
# Texts of the licenses of the bundled sources, named after their folder
mkdir licenses
find JUCE/LICENSE.md JUCE/modules assets/fonts -type f \( -iname '*licen[cs]e*' \
	-o -iname 'copying' -o -iname '*ofl.txt' -o -path '*/jpglib/README' \) \
	-not -path '*/AAX/*' -not -path '*/asio/*' -not -path '*/oboe/*' |
while read -r file; do
	install -m 644 "$file" "licenses/$(echo "$file" | tr '/ ' '-_')"
done

%build
%cmake -G Ninja \
	-DBUILD_SHARED_LIBS=OFF \
	-DCMAKE_BUILD_TYPE=Release
%cmake_build --target ToneWerk_VST3

%install
mkdir -p %{buildroot}%{_prefix}/lib/vst3
cp -r %{__cmake_builddir}/ToneWerk_artefacts/Release/VST3/ToneWerk.vst3 \
	%{buildroot}%{_prefix}/lib/vst3/

%files
%license LICENSE licenses packaging/CREDITS.md
%doc README.md docs/INSTRUMENTS.md
%dir %{_prefix}/lib/vst3
%{_prefix}/lib/vst3/ToneWerk.vst3
