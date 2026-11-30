# @VERSION@, @COMMIT@ and @DATE@ are filled in by packaging/obs-release.py
%global somajor 0

Name:           cz-skia
Version:        @VERSION@
Release:        1%{?dist}
Summary:        Cuarzo's build of the Skia 2D graphics library
License:        BSD-3-Clause
URL:            https://github.com/CuarzoSoftware/Skia
Source0:        %{name}-%{version}.tar.xz

BuildRequires:  meson
BuildRequires:  gcc-c++
BuildRequires:  pkgconfig(gl)
BuildRequires:  pkgconfig(egl)
BuildRequires:  pkgconfig(glesv2)
BuildRequires:  pkgconfig(vulkan)
BuildRequires:  pkgconfig(harfbuzz)
BuildRequires:  pkgconfig(icu-uc)
BuildRequires:  pkgconfig(fontconfig)
BuildRequires:  pkgconfig(freetype2)
BuildRequires:  pkgconfig(zlib)
BuildRequires:  pkgconfig(libpng)
BuildRequires:  pkgconfig(libwebp)
BuildRequires:  pkgconfig(libwebpdemux)
BuildRequires:  pkgconfig(libwebpmux)
BuildRequires:  pkgconfig(libjpeg)
BuildRequires:  pkgconfig(epoxy)
BuildRequires:  pkgconfig(SPIRV-Tools)
BuildRequires:  pkgconfig(expat)

%description
A build of Google's Skia 2D graphics library (Ganesh with OpenGL and Vulkan,
SkParagraph, SkShaper, SVG) as a shared library, used by the Cuarzo desktop
(commit @COMMIT@).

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
%{_libdir}/libcz-skia.so.%{somajor}*

%files devel
%doc README.md
# Shared by the headers of every Cuarzo library (they all depend on this one)
%dir %{_includedir}/CZ
%{_includedir}/CZ/skia
%{_libdir}/libcz-skia.so
%{_libdir}/pkgconfig/cz-skia.pc

%changelog
* @DATE@ Eduardo Hopperdietzel <ehopperdietzel@gmail.com> - @VERSION@-1
- Built from commit @COMMIT@.
