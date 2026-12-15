Name: obs-studio-plugin-audio-video-sync-dock
Version: @VERSION@
Release: @RELEASE@%{?dist}
Summary: Audio video sync dock plugin for OBS Studio
License: GPLv2+

Source0: %{name}-%{version}.tar.bz2
Source1: @submodule:deps/quirc/@
Requires: obs-studio
BuildRequires: cmake, gcc, gcc-c++
BuildRequires: obs-studio-devel
BuildRequires: qt6-qtbase-devel qt6-qtbase-private-devel

%description
This plugin measures latency difference between audio and video on OBS Studio.

%prep
%autosetup -p1
sed -i -e 's/project(obs-audio-video-sync-dock/project(audio-video-sync-dock/g' CMakeLists.txt
mkdir -p deps/quirc
tar -xjf %{SOURCE1}
cp deps/quirc/LICENSE quirc-LICENSE

%build
%{cmake} -DLINUX_PORTABLE=OFF -DLINUX_RPATH=OFF -DQT_VERSION=6 -DINSTALL_LICENSE_FILES:BOOL=OFF
%{cmake_build}

%install
%{cmake_install}

%files
%{_libdir}/obs-plugins/*.so
%{_datadir}/obs/obs-plugins/*/
%license LICENSE
%license quirc-LICENSE
