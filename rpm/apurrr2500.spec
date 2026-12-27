%global juce_version 8.0.16-security

Name:           apurrr2500
Version:        0.1.4
Release:        1%{?dist}
Summary:        Bus compressor plugin (VST3)
# The other licenses come from JUCE and its bundled libraries
License:        GPL-3.0-only AND AGPL-3.0-only AND Apache-2.0 AND BSD-3-Clause AND HPND-sell-variant AND IJG AND ISC AND MIT AND OFL-1.1 AND Zlib
URL:            https://github.com/SpeakingColors/Apurrr2500
Source0:        %{url}/archive/v%{version}/%{name}-%{version}.tar.gz
Source1:        https://github.com/juce-framework/JUCE/archive/%{juce_version}/JUCE-%{juce_version}.tar.gz

ExclusiveArch:  x86_64

BuildRequires:  alsa-lib-devel
BuildRequires:  cmake
BuildRequires:  fontconfig-devel
BuildRequires:  freetype-devel
BuildRequires:  gcc-c++
BuildRequires:  libX11-devel
BuildRequires:  libXcursor-devel
BuildRequires:  libXext-devel
BuildRequires:  libXinerama-devel
BuildRequires:  libXrandr-devel
BuildRequires:  ninja-build

# Loaded at run time
Requires:       libX11%{?_isa}
Requires:       libXcursor%{?_isa}
Requires:       libXext%{?_isa}
Requires:       libXinerama%{?_isa}
Requires:       libXrandr%{?_isa}

%description
Apurrr2500 is a bus compressor modeled after the API 2500. This package contains the
VST3 plugin.

%prep
%autosetup -n Apurrr2500-%{version} -a 1
# Texts of the licenses of the bundled sources, named after their folder
mkdir licenses
find JUCE-%{juce_version}/LICENSE.md JUCE-%{juce_version}/modules assets/fonts -type f \( -iname '*licen[cs]e*' \
	-o -iname 'copying' -o -iname '*ofl.txt' -o -path '*/jpglib/README' \) \
	-not -path '*/AAX/*' -not -path '*/asio/*' -not -path '*/oboe/*' |
while read -r file; do
	install -m 644 "$file" "licenses/$(echo "$file" | tr '/ ' '-_')"
done

%build
%cmake -G Ninja \
	-DBUILD_SHARED_LIBS=OFF \
	-DCMAKE_BUILD_TYPE=Release \
	-DAPURR_JUCE_DIR=$PWD/JUCE-%{juce_version}
%cmake_build --target Apurrr2500_VST3

%install
mkdir -p %{buildroot}%{_prefix}/lib/vst3
cp -r "%{__cmake_builddir}/Apurrr2500_artefacts/Release/VST3/Apurrr2500.vst3" \
	%{buildroot}%{_prefix}/lib/vst3/

%files
%license LICENSE licenses
%doc README.md
%dir %{_prefix}/lib/vst3
%{_prefix}/lib/vst3/Apurrr2500.vst3
