# @VERSION@, @COMMIT@ and @DATE@ are filled in by packaging/obs-release.py
Name:           cz-shelf
Version:        @VERSION@
Release:        1%{?dist}
Summary:        The Cuarzo desktop's dock
License:        LGPL-2.1-only
URL:            https://github.com/CuarzoSoftware/Shelf
Source0:        %{name}-%{version}.tar.xz

BuildRequires:  meson
BuildRequires:  gcc-c++
BuildRequires:  systemd-rpm-macros
BuildRequires:  pkgconfig(cz-core)
BuildRequires:  pkgconfig(cz-skia)
BuildRequires:  pkgconfig(cz-ream)
BuildRequires:  pkgconfig(cz-kay)
BuildRequires:  pkgconfig(cz-marco)
BuildRequires:  pkgconfig(cz-xdgkit)
BuildRequires:  pkgconfig(cz-asset-broker)

# The Desk and trash tiles; gio: files of other disks to their trash, the trash without Desk
Recommends:     cz-desk
Recommends:     /usr/bin/gio

%description
Shelf is the dock of the Cuarzo desktop: the apps kept in it and those open,
the Desk and the trash (commit @COMMIT@).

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
%{_bindir}/cz-shelf
%{_userunitdir}/cz-shelf.service

%changelog
* @DATE@ Eduardo Hopperdietzel <ehopperdietzel@gmail.com> - @VERSION@-1
- Built from commit @COMMIT@.
