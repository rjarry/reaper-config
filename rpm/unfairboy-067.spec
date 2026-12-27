%global commit c4758d3a7c236faba15dd6b516c2c15ae32bf797
%global date 20261124
%global shortcommit %{sub %{commit} 1 7}
%global juce_version 8.0.4

Name:           unfairboy-067
Version:        0.1.0^%{date}git%{shortcommit}
Release:        1%{?dist}
Summary:        Vari-mu tube compressor plugin (VST3)
# The other licenses come from JUCE and its bundled libraries
License:        GPL-3.0-only AND AGPL-3.0-only AND Apache-2.0 AND BSD-3-Clause AND HPND-sell-variant AND IJG AND ISC AND MIT AND Zlib
URL:            https://github.com/mfabbrj/unfairboy-067
Source0:        %{url}/archive/%{commit}/%{name}-%{commit}.tar.gz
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
Unfairboy 067 is a compressor modeled after the Fairchild vari-mu tube limiters. This
package contains the VST3 plugin.

%prep
%autosetup -n %{name}-%{commit} -a 1
# Texts of the licenses of the bundled sources, named after their folder
mkdir licenses
find JUCE-%{juce_version}/LICENSE.md JUCE-%{juce_version}/modules -type f \( -iname '*licen[cs]e*' \
	-o -iname 'copying' -o -iname '*ofl.txt' -o -path '*/jpglib/README' \) \
	-not -path '*/AAX/*' -not -path '*/asio/*' -not -path '*/oboe/*' |
while read -r file; do
	install -m 644 "$file" "licenses/$(echo "$file" | tr '/ ' '-_')"
done

%build
%cmake -G Ninja \
	-DBUILD_SHARED_LIBS=OFF \
	-DCMAKE_BUILD_TYPE=Release \
	-DFETCHCONTENT_FULLY_DISCONNECTED=ON \
	-DFETCHCONTENT_SOURCE_DIR_JUCE=$PWD/JUCE-%{juce_version} \
	-DTWINMU_BUILD_PLUGIN=ON \
	-DTWINMU_BUILD_TESTS=OFF
%cmake_build --target TwinMu_VST3

%install
mkdir -p %{buildroot}%{_prefix}/lib/vst3
# find-debuginfo does not support spaces in file names. The library must have
# the same name as its bundle.
cp -r "%{__cmake_builddir}/Plugin/TwinMu_artefacts/Release/VST3/Unfairboy 067.vst3" \
	%{buildroot}%{_prefix}/lib/vst3/Unfairboy-067.vst3
cd %{buildroot}%{_prefix}/lib/vst3/Unfairboy-067.vst3/Contents/x86_64-linux
mv "Unfairboy 067.so" Unfairboy-067.so

%files
%license LICENSE licenses
%doc README.md
%dir %{_prefix}/lib/vst3
%{_prefix}/lib/vst3/Unfairboy-067.vst3
