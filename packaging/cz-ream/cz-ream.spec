# @VERSION@, @COMMIT@ and @DATE@ are filled in by packaging/obs-release.py
%global somajor 0

Name:           cz-ream
Version:        @VERSION@
Release:        1%{?dist}
Summary:        Cuarzo C++ graphics library (OpenGL, Vulkan and software rendering)
License:        LGPL-2.1-only
URL:            https://github.com/CuarzoSoftware/Ream
Source0:        %{name}-%{version}.tar.xz

BuildRequires:  meson
BuildRequires:  gcc-c++
BuildRequires:  glslc
BuildRequires:  boost-devel
BuildRequires:  wayland-devel
BuildRequires:  pkgconfig(cz-core)
BuildRequires:  pkgconfig(cz-skia)
BuildRequires:  pkgconfig(wayland-client)
BuildRequires:  pkgconfig(wayland-egl)
BuildRequires:  pkgconfig(wayland-protocols) >= 1.24
BuildRequires:  pkgconfig(egl) >= 1.5
BuildRequires:  pkgconfig(glesv2) >= 3.2
BuildRequires:  pkgconfig(gbm) >= 23.2.1
BuildRequires:  pkgconfig(libdrm) >= 2.4.113
BuildRequires:  pkgconfig(vulkan) >= 1.1

%description
The graphics library of the Cuarzo desktop: buffers, images and a 2D painter over
OpenGL ES, Vulkan or software rendering, on DRM/KMS or Wayland (commit @COMMIT@).

%package        devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
# The headers use Boost.Container's flat_set (header-only, not in cz-ream.pc)
Requires:       boost-devel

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
%{_libdir}/libcz-ream.so.%{somajor}*

%files devel
%doc README.md
%{_includedir}/CZ/Ream
%{_libdir}/libcz-ream.so
%{_libdir}/pkgconfig/cz-ream.pc

%changelog
* @DATE@ Eduardo Hopperdietzel <ehopperdietzel@gmail.com> - @VERSION@-1
- Built from commit @COMMIT@.
