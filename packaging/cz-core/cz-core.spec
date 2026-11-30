# @VERSION@, @COMMIT@ and @DATE@ are filled in by packaging/obs-release.py
%global somajor 0

Name:           cz-core
Version:        @VERSION@
Release:        1%{?dist}
Summary:        Cuarzo core C++ library
License:        LGPL-2.1-only
URL:            https://github.com/CuarzoSoftware/Core
Source0:        %{name}-%{version}.tar.xz

BuildRequires:  meson
BuildRequires:  gcc-c++
BuildRequires:  pkgconfig(cz-skia)
BuildRequires:  pkgconfig(xkbcommon)
BuildRequires:  pkgconfig(libsystemd)

%description
The core library of the Cuarzo desktop: event loop, timers, signals, events,
D-Bus helpers, keymaps and the shared desktop settings (commit @COMMIT@).

%package        devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    devel
Headers and pkg-config file for developing with %{name}.

%prep
%autosetup -p1

%build
%meson --wrap-mode=nofallback
%meson_build

%install
%meson_install

%files
%license LICENSE
%{_libdir}/libcz-core.so.%{somajor}*

%files devel
%doc README.md
%{_includedir}/CZ/Core
%{_libdir}/libcz-core.so
%{_libdir}/pkgconfig/cz-core.pc

%changelog
* @DATE@ Eduardo Hopperdietzel <ehopperdietzel@gmail.com> - @VERSION@-1
- Built from commit @COMMIT@.
