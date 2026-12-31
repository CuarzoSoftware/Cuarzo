# @VERSION@, @COMMIT@ and @DATE@ are filled in by packaging/obs-release.py
%global somajor 3

Name:           cz-louvre
Version:        @VERSION@
Release:        1%{?dist}
Summary:        Cuarzo C++ library for building Wayland compositors
License:        LGPL-2.1-only
URL:            https://github.com/CuarzoSoftware/Louvre
Source0:        %{name}-%{version}.tar.xz

BuildRequires:  meson
BuildRequires:  gcc-c++
BuildRequires:  wayland-devel
BuildRequires:  pkgconfig(cz-protocols)
BuildRequires:  pkgconfig(cz-core)
BuildRequires:  pkgconfig(cz-skia)
BuildRequires:  pkgconfig(cz-srm)
BuildRequires:  pkgconfig(cz-ream)
BuildRequires:  pkgconfig(wayland-server) >= 1.20.0
BuildRequires:  pkgconfig(wayland-client)
BuildRequires:  pkgconfig(egl) >= 1.5
BuildRequires:  pkgconfig(glesv2) >= 3.2
BuildRequires:  pkgconfig(libudev) >= 249
BuildRequires:  pkgconfig(xcursor) >= 1.2.0
BuildRequires:  pkgconfig(xkbcommon) >= 1.4.0
BuildRequires:  pkgconfig(libdrm) >= 2.4.113
BuildRequires:  pkgconfig(libinput) >= 1.20.0
BuildRequires:  pkgconfig(libseat) >= 0.6.4

%description
Louvre handles what every Wayland compositor needs (protocols, input, outputs,
rendering on DRM/KMS or nested in another compositor), the base of the Cuarzo
compositor (commit @COMMIT@).

%package        devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    devel
Headers and pkg-config file for developing with %{name}.

%prep
%autosetup -p1

%build
# The example compositor isn't for users
%meson --wrap-mode=nofallback -Dbuild_examples=false
%meson_build

%install
%meson_install

%files
%license LICENSE
%{_libdir}/libcz-louvre.so.%{somajor}*

%files devel
%doc README.md
%{_includedir}/CZ/Louvre
%{_libdir}/libcz-louvre.so
%{_libdir}/pkgconfig/cz-louvre.pc

%changelog
* @DATE@ Eduardo Hopperdietzel <ehopperdietzel@gmail.com> - @VERSION@-1
- Built from commit @COMMIT@.
