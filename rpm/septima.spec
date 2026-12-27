%global juce_commit dabd5ad13cd869cba41046947fffc8e5ce5cd662

Name:           septima
Version:        0.9.2
Release:        1%{?dist}
Summary:        Algorithmic reverb plugin (VST3)
# The other licenses come from JUCE and its bundled libraries
License:        GPL-3.0-only AND AGPL-3.0-only AND Apache-2.0 AND BSD-3-Clause AND HPND-sell-variant AND IJG AND ISC AND MIT AND OFL-1.1 AND Zlib
URL:            https://github.com/chmaha/septima
Source0:        %{url}/archive/v%{version}/%{name}-%{version}.tar.gz
Source1:        https://github.com/juce-framework/JUCE/archive/%{juce_commit}/JUCE-%{juce_commit}.tar.gz

ExclusiveArch:  x86_64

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
Septima is an algorithmic reverb with controls that follow the Bricasti M7. This
package contains the VST3 plugin. It needs a processor with AVX2.

%prep
%autosetup -a 1
rmdir libs/JUCE
mv JUCE-%{juce_commit} libs/JUCE
# only build the VST3 plugin, CLAP needs more sources
sed -i '/file(READ "${SEPTIMA_CLAP_DIR}/,/clap_juce_extensions_plugin(/d' CMakeLists.txt
! grep -q clap_juce CMakeLists.txt
# Texts of the licenses of the bundled sources, named after their folder
mkdir licenses
find libs/JUCE/LICENSE.md libs/JUCE/modules assets/fonts -type f \( -iname '*licen[cs]e*' \
	-o -iname 'copying' -o -iname 'ofl.txt' -o -path '*/jpglib/README' \) \
	-not -path '*/AAX/*' -not -path '*/asio/*' -not -path '*/oboe/*' |
while read -r file; do
	install -m 644 "$file" "licenses/$(echo "$file" | tr '/ ' '-_')"
done

%build
%cmake -G Ninja \
	-DBUILD_SHARED_LIBS=OFF \
	-DCMAKE_BUILD_TYPE=Release \
	-DSEPTIMA_BUILD_PLUGIN=ON
%cmake_build --target Septima_VST3

%install
mkdir -p %{buildroot}%{_prefix}/lib/vst3
cp -r %{__cmake_builddir}/Septima_artefacts/Release/VST3/Septima.vst3 \
	%{buildroot}%{_prefix}/lib/vst3/

# Refuse to install where the plugin would crash
%pre -p <lua>
local f = io.open("/proc/cpuinfo")
if f and not f:read("a"):find("%f[%w]avx2%f[%W]") then
	error("septima needs a processor with AVX2")
end

%files
%license LICENSE THIRD_PARTY_NOTICES.md licenses
%doc README.md
%dir %{_prefix}/lib/vst3
%{_prefix}/lib/vst3/Septima.vst3
