# @VERSION@, @COMMIT@ and @DATE@ are filled in by packaging/obs-release.py
Name:           cz-appmenu
Version:        @VERSION@
Release:        1%{?dist}
Summary:        GTK apps' menus in the global menu bar of the Cuarzo desktop
License:        LGPL-3.0-or-later
URL:            https://github.com/CuarzoSoftware/vala-panel-appmenu
Source0:        %{name}-%{version}.tar.xz

BuildRequires:  meson
BuildRequires:  gcc
BuildRequires:  glib2-devel
BuildRequires:  wayland-devel
BuildRequires:  pkgconfig(gio-unix-2.0)
BuildRequires:  pkgconfig(gdk-pixbuf-2.0)
BuildRequires:  pkgconfig(gtk+-3.0)
BuildRequires:  pkgconfig(gtk4)
BuildRequires:  pkgconfig(wayland-client)
BuildRequires:  pkgconfig(wayland-protocols)

# Not used by the module: Electron and Firefox load them, if they're installed, to export their menus
Requires:       libdbusmenu%{?_isa}
Requires:       libdbusmenu-gtk3%{?_isa}

%description
Shows the menus of other apps in the global menu bar of the Cuarzo desktop
(Heaven): a module for GTK 3 and GTK 4 apps, a fork of appmenu-gtk-module, and
the libraries Electron and Firefox need. It's only loaded in Cuarzo sessions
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
%doc README.md subprojects/appmenu-gtk-module/AUTHORS
%{_prefix}/lib/cz-appmenu/

%changelog
* @DATE@ Eduardo Hopperdietzel <ehopperdietzel@gmail.com> - @VERSION@-1
- Built from commit @COMMIT@.
