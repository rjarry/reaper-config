%global sdk_commit 61cc0d4ada1e4d8438186ed8ba5e5f9d72b148b9
%global wdl_commit 7e63ee35806a28d44cf02e7236a5c20ab34a5b2e

Name:           reaper-logic
Version:        0.1.2
Release:        1%{?dist}
Summary:        REAPER extension that makes it behave like Logic Pro
# Zlib is the license of the SDK of REAPER and of SWELL
License:        GPL-3.0-or-later AND Zlib
URL:            https://github.com/rjarry/reaper-config
# made from the extension folder by the Makefile
Source0:        %{name}-%{version}.tar.gz
Source1:        https://github.com/justinfrankel/reaper-sdk/archive/%{sdk_commit}/reaper-sdk-%{sdk_commit}.tar.gz
Source2:        https://github.com/justinfrankel/WDL/archive/%{wdl_commit}/WDL-%{wdl_commit}.tar.gz

# REAPER is not packaged and only this architecture is tested
ExclusiveArch:  x86_64

BuildRequires:  gcc-c++
BuildRequires:  libxcb-devel
BuildRequires:  make

%description
Tempo and time signature boxes in the ruler, loop regions that turn repeat on, a
mixer that follows the selected track, velocity changes with the right button and
late copies in the piano roll, and the space bar in plugin windows.

REAPER only loads extensions from its own folders. Link the library there:

  ln -s %{_libdir}/%{name}/reaper_logic.so ~/.config/REAPER/UserPlugins/

%prep
%autosetup -a 1
tar -xf %{SOURCE2}
cp reaper-sdk-%{sdk_commit}/sdk/LICENSE LICENSE.reaper-sdk

%build
%make_build SDK=reaper-sdk-%{sdk_commit}/sdk WDL=WDL-%{wdl_commit}/WDL \
	CXXFLAGS="%{build_cxxflags}" LDFLAGS="%{build_ldflags}"

%install
install -D -m 755 reaper_logic.so %{buildroot}%{_libdir}/%{name}/reaper_logic.so

%files
%license LICENSE LICENSE.reaper-sdk
%{_libdir}/%{name}
