%global shortcommit c314161

Name:           dexed
Version:        1.1.1
Release:        1%{?dist}
Summary:        FM synthesizer plugin modeled after the DX7 (VST3)
# The other licenses come from JUCE and its bundled libraries
License:        GPL-3.0-only AND AGPL-3.0-only AND 0BSD AND Apache-2.0 AND BSD-3-Clause AND HPND-sell-variant AND IJG AND ISC AND MIT AND Zlib
URL:            https://github.com/asb2m10/dexed
# Contains the submodules
Source0:        %{url}/releases/download/v%{version}/dexed-source-%{shortcommit}.tar.gz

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
Dexed is an FM synthesizer modeled after the Yamaha DX7. It loads the sound banks of
the DX7. This package contains the VST3 plugin.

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
	-DBUILD_ID=%{version} \
	-DBUILD_SHARED_LIBS=OFF \
	-DCMAKE_BUILD_TYPE=Release
%cmake_build --target Dexed_VST3

%install
mkdir -p %{buildroot}%{_prefix}/lib/vst3
cp -r %{__cmake_builddir}/source/Dexed_artefacts/Release/VST3/Dexed.vst3 \
	%{buildroot}%{_prefix}/lib/vst3/

%files
%license LICENSE licenses
%doc README.md
%dir %{_prefix}/lib/vst3
%{_prefix}/lib/vst3/Dexed.vst3
