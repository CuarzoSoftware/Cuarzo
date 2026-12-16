# @VERSION@, @COMMIT@ and @DATE@ are filled in by packaging/obs-release.py
Name:           cz-firmament
Version:        @VERSION@
Release:        1%{?dist}
Summary:        The Cuarzo desktop's top bar
License:        LGPL-2.1-only
URL:            https://github.com/CuarzoSoftware/Firmament
Source0:        %{name}-%{version}.tar.xz

BuildRequires:  meson
BuildRequires:  gcc-c++
BuildRequires:  systemd-rpm-macros
BuildRequires:  wayland-devel
BuildRequires:  pkgconfig(wayland-client)
BuildRequires:  pkgconfig(cz-core)
BuildRequires:  pkgconfig(cz-xdgkit)
BuildRequires:  pkgconfig(cz-skia)
BuildRequires:  pkgconfig(cz-ream)
BuildRequires:  pkgconfig(cz-kay)
BuildRequires:  pkgconfig(cz-marco)
BuildRequires:  pkgconfig(cz-heaven-bar)
BuildRequires:  pkgconfig(cz-heaven-client)
BuildRequires:  pkgconfig(cz-asset-broker)
BuildRequires:  pkgconfig(cz-services)

# What its menus open: System Settings, the lock screen
Recommends:     cz-settings
Recommends:     cz-doorman
# Dark Mode (gsettings, org.gnome.desktop.interface color-scheme)
Recommends:     gsettings-desktop-schemas
Recommends:     /usr/bin/gsettings

%description
Firmament is the top bar of the Cuarzo desktop: the global menu of the active
app, the status indicators (Wi-Fi, sound, battery), the control center and the
clock (commit @COMMIT@).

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
%{_bindir}/cz-firmament
%{_userunitdir}/cz-firmament.service
%{_datadir}/Firmament

%changelog
* @DATE@ Eduardo Hopperdietzel <ehopperdietzel@gmail.com> - @VERSION@-1
- Built from commit @COMMIT@.
