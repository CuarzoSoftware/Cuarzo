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
BuildRequires:  pkgconfig(cz-protocols)
BuildRequires:  pkgconfig(cz-heaven-client)

# Built on Qt's private API, whose symbols are versioned per Qt minor release (Qt_6.11_PRIVATE_API):
# any patch release of the Qt minor it was built with (6.11.x), not the next minor (rebuilt for it)
%global qt6_minor %{lua: local a, b = (rpm.expand("%{?_qt6_version}")):match("^(%d+)%.(%d+)"); if a then print(a .. "." .. b) end}
%global qt6_next_minor %{lua: local a, b = (rpm.expand("%{?_qt6_version}")):match("^(%d+)%.(%d+)"); if a then print(a .. "." .. (tonumber(b) + 1)) end}
%if "%{qt6_minor}" != ""
Requires:       %{_qt6}%{?_isa} >= %{qt6_minor}
Requires:       %{_qt6}%{?_isa} < %{qt6_next_minor}
%endif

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
