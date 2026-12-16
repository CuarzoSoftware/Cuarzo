# @VERSION@, @COMMIT@ and @DATE@ are filled in by packaging/obs-release.py
Name:           cz-launchpad
Version:        @VERSION@
Release:        1%{?dist}
Summary:        The Cuarzo desktop's app launcher
License:        LGPL-2.1-only
URL:            https://github.com/CuarzoSoftware/Launchpad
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

%description
Launchpad is the app launcher of the Cuarzo desktop: every app in pages over the
blurred desktop picture, with search and groups. Started hidden by the
compositor, shown with F4, a four finger pinch or its tile in the dock (commit
@COMMIT@).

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
%{_bindir}/cz-launchpad
%{_userunitdir}/cz-launchpad.service
%{_datadir}/applications/cz-launchpad.desktop

%changelog
* @DATE@ Eduardo Hopperdietzel <ehopperdietzel@gmail.com> - @VERSION@-1
- Built from commit @COMMIT@.
