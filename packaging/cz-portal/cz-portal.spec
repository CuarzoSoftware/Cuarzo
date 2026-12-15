# @VERSION@, @COMMIT@ and @DATE@ are filled in by packaging/obs-release.py
Name:           cz-portal
Version:        @VERSION@
Release:        1%{?dist}
Summary:        The Cuarzo desktop's session and portal backend
License:        LGPL-2.1-only
URL:            https://github.com/CuarzoSoftware/xdg-desktop-portal-cz
Source0:        %{name}-%{version}.tar.xz

BuildRequires:  meson
BuildRequires:  gcc-c++
BuildRequires:  systemd-rpm-macros
BuildRequires:  wayland-devel
BuildRequires:  pkgconfig(cz-core)
BuildRequires:  pkgconfig(wayland-client)
BuildRequires:  pkgconfig(libpipewire-0.3) >= 0.3.62
BuildRequires:  pkgconfig(gbm)
BuildRequires:  pkgconfig(libdrm)
BuildRequires:  pkgconfig(libsystemd)

%description
The session launcher of the Cuarzo desktop and its xdg-desktop-portal backend
(commit @COMMIT@).

%package -n     xdg-desktop-portal-cz
Summary:        xdg-desktop-portal backend of the Cuarzo desktop (screen casting)
Requires:       xdg-desktop-portal
Requires:       pipewire

%description -n xdg-desktop-portal-cz
Screen casting (org.freedesktop.impl.portal.ScreenCast) for the Cuarzo
desktop, through PipeWire: the screens and windows the compositor offers.

%package -n     cuarzo-session
Summary:        The Cuarzo desktop session
BuildArch:      noarch
Requires:       cz-crystals
Requires:       systemd
Requires:       /usr/bin/dbus-update-activation-environment
Requires:       /usr/bin/renice
# The portals of the session (see cuarzo-portals.conf): the Cuarzo backends,
# GTK's for the rest
Recommends:     xdg-desktop-portal
Recommends:     xdg-desktop-portal-cz
Recommends:     xdg-desktop-portal-gtk
Recommends:     cz-desk
# A high CPU priority for the desktop when the user may not renice
Recommends:     rtkit

%description -n cuarzo-session
Starts the Cuarzo desktop (the Crystals compositor) from a display manager
(the "Cuarzo" session) or a TTY (cuarzo-session), with its environment and
portals (cuarzo-portals.conf).

%prep
%autosetup -p1

%build
%meson --wrap-mode=nofallback -Dportal_data_dir=%{_datadir}/xdg-desktop-portal
%meson_build

%install
%meson_install

%post -n xdg-desktop-portal-cz
%systemd_user_post xdg-desktop-portal-cz.service

%preun -n xdg-desktop-portal-cz
%systemd_user_preun xdg-desktop-portal-cz.service

%files -n xdg-desktop-portal-cz
%license LICENSE
%{_libexecdir}/xdg-desktop-portal-cz
%{_datadir}/dbus-1/services/org.freedesktop.impl.portal.desktop.cz.service
%{_userunitdir}/xdg-desktop-portal-cz.service
%{_datadir}/xdg-desktop-portal/portals/cz.portal

%files -n cuarzo-session
%license LICENSE
%doc README.md
%{_bindir}/cuarzo-session
%{_datadir}/wayland-sessions/cuarzo.desktop
%{_datadir}/applications/cuarzo-mimeapps.list
%{_datadir}/xdg-desktop-portal/cuarzo-portals.conf
%{_userunitdir}/cuarzo-session.target

%changelog
* @DATE@ Eduardo Hopperdietzel <ehopperdietzel@gmail.com> - @VERSION@-1
- Built from commit @COMMIT@.
