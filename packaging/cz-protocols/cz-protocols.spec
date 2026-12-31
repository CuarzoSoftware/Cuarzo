# @VERSION@, @COMMIT@ and @DATE@ are filled in by packaging/obs-release.py
Name:           cz-protocols
Version:        @VERSION@
Release:        1%{?dist}
Summary:        Wayland protocols used by the Cuarzo projects
License:        LGPL-2.1-only AND MIT
URL:            https://github.com/CuarzoSoftware/WaylandProtocols
Source0:        %{name}-%{version}.tar.xz
BuildArch:      noarch

BuildRequires:  meson

%description
The Wayland protocols used by the Cuarzo projects, as XML files, only needed to
build them (commit @COMMIT@).

%prep
%autosetup -p1

%build
%meson
%meson_build

%install
%meson_install

%files
%license LICENSE
%doc README.md
%{_datadir}/cz-protocols
%{_datadir}/pkgconfig/cz-protocols.pc

%changelog
* @DATE@ Eduardo Hopperdietzel <ehopperdietzel@gmail.com> - @VERSION@-1
- Built from commit @COMMIT@.
