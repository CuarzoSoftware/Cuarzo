# @VERSION@, @COMMIT@ and @DATE@ are filled in by packaging/obs-release.py
Name:           cz-doorman
Version:        @VERSION@
Release:        1%{?dist}
Summary:        The Cuarzo desktop's lock screen
License:        LGPL-2.1-only
URL:            https://github.com/CuarzoSoftware/Doorman
Source0:        %{name}-%{version}.tar.xz

BuildRequires:  meson
BuildRequires:  gcc-c++
BuildRequires:  pam-devel
BuildRequires:  pkgconfig(cz-core)
BuildRequires:  pkgconfig(cz-skia)
BuildRequires:  pkgconfig(cz-ream)
BuildRequires:  pkgconfig(cz-kay)
BuildRequires:  pkgconfig(cz-marco)
BuildRequires:  pkgconfig(cz-xdgkit)
BuildRequires:  pkgconfig(cz-asset-broker)

# Mutes what's playing while locked (pactl)
Recommends:     pulseaudio-utils

%description
Doorman is the lock screen of the Cuarzo desktop (cz-doorman-lock): it locks
the session (ext-session-lock-v1) until the user's password is typed, checked
through PAM (commit @COMMIT@).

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
%{_bindir}/cz-doorman-lock
# The same authentication as login (the user may change it)
%config(noreplace) %{_sysconfdir}/pam.d/cz-doorman

%changelog
* @DATE@ Eduardo Hopperdietzel <ehopperdietzel@gmail.com> - @VERSION@-1
- Built from commit @COMMIT@.
