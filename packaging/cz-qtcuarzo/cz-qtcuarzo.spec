# @VERSION@, @COMMIT@ and @DATE@ are filled in by packaging/obs-release.py
Name:           cz-qtcuarzo
Version:        @VERSION@
Release:        1%{?dist}
Summary:        Qt platform theme of the Cuarzo desktop
License:        GPL-3.0-only
URL:            https://github.com/CuarzoSoftware/QtCuarzo
Source0:        %{name}-%{version}.tar.xz

BuildRequires:  meson
BuildRequires:  gcc-c++
BuildRequires:  qt6-qtbase-devel
BuildRequires:  qt6-qtbase-private-devel
BuildRequires:  wayland-devel
BuildRequires:  pkgconfig(wayland-client)
BuildRequires:  pkgconfig(cz-core)
BuildRequires:  pkgconfig(cz-heaven-client)

# Built on Qt's private API: only for the Qt version it was built with
%{?_qt6:Requires: %{_qt6}%{?_isa} = %{_qt6_version}}

%description
The Qt 6 platform theme of the Cuarzo desktop (QT_QPA_PLATFORMTHEME=cuarzo):
Qt apps' menus in the global menu bar (Heaven), the desktop's double click
speed, and their Open/Save dialogs through the file chooser portal
(commit @COMMIT@).

%prep
%autosetup -p1

%build
%meson --wrap-mode=nofallback
%meson_build

%install
%meson_install

%files
%license LICENSE
%doc README.md
%{_qt6_plugindir}/platformthemes/libcuarzo.so

%changelog
* @DATE@ Eduardo Hopperdietzel <ehopperdietzel@gmail.com> - @VERSION@-1
- Built from commit @COMMIT@.
