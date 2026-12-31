# @VERSION@, @COMMIT@ and @DATE@ are filled in by packaging/obs-release.py
%global somajor 0

Name:           cz-marco
Version:        @VERSION@
Release:        1%{?dist}
Summary:        Cuarzo C++ library for building Wayland applications
License:        LGPL-2.1-only
URL:            https://github.com/CuarzoSoftware/Marco
Source0:        %{name}-%{version}.tar.xz

BuildRequires:  meson
BuildRequires:  gcc-c++
BuildRequires:  wayland-devel
BuildRequires:  pkgconfig(cz-protocols)
BuildRequires:  pkgconfig(cz-core)
BuildRequires:  pkgconfig(cz-skia)
BuildRequires:  pkgconfig(cz-ream)
BuildRequires:  pkgconfig(cz-kay)
BuildRequires:  pkgconfig(cz-xdgkit)
BuildRequires:  pkgconfig(cz-yoga)
BuildRequires:  pkgconfig(cz-heaven-client)
BuildRequires:  pkgconfig(wayland-client)
BuildRequires:  pkgconfig(wayland-cursor)
BuildRequires:  pkgconfig(xkbcommon)

%description
Marco puts Kay's GUI on Wayland: windows (toplevels, popups, layer surfaces,
subsurfaces), menus, dialogs, drag and drop and the Cuarzo desktop's protocols,
used by the Cuarzo apps and shell (commit @COMMIT@).

%package        devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    devel
Headers and pkg-config file for developing with %{name}.

%prep
%autosetup -p1

%build
# The examples aren't for users
%meson --wrap-mode=nofallback -Dbuild_examples=false
%meson_build

%install
%meson_install

%files
%license LICENSE
%{_libdir}/libcz-marco.so.%{somajor}*

%files devel
%doc README.md
%{_includedir}/CZ/Marco
%{_libdir}/libcz-marco.so
%{_libdir}/pkgconfig/cz-marco.pc

%changelog
* @DATE@ Eduardo Hopperdietzel <ehopperdietzel@gmail.com> - @VERSION@-1
- Built from commit @COMMIT@.
