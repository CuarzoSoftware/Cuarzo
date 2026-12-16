# @VERSION@, @COMMIT@ and @DATE@ are filled in by packaging/obs-release.py
%global somajor 0

Name:           cz-kay
Version:        @VERSION@
Release:        1%{?dist}
Summary:        Cuarzo C++ GUI toolkit powered by Skia and Yoga
License:        LGPL-2.1-only
URL:            https://github.com/CuarzoSoftware/Kay
Source0:        %{name}-%{version}.tar.xz

BuildRequires:  meson
BuildRequires:  gcc-c++
BuildRequires:  pkgconfig(cz-core)
BuildRequires:  pkgconfig(cz-skia)
BuildRequires:  pkgconfig(cz-ream)
BuildRequires:  pkgconfig(cz-asset-broker)
BuildRequires:  pkgconfig(cz-xdgkit)
BuildRequires:  pkgconfig(cz-yoga)
BuildRequires:  pkgconfig(xkbcommon)

Requires:       %{name}-data = %{version}-%{release}
# The text font (AKTheme)
Requires:       rsms-inter-fonts

%description
Kay is the GUI toolkit of the Cuarzo desktop: a scene of nodes laid out with
flexbox (Yoga) and drawn with Skia, with text, images, effects and controls
(commit @COMMIT@).

%package        devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    devel
Headers and pkg-config file for developing with %{name}.

%package        data
Summary:        Fonts and images of %{name}
License:        LGPL-2.1-only AND Apache-2.0
BuildArch:      noarch

%description    data
The icon font (Material Icons Round) and the images (e.g. window buttons) of
%{name}.

%prep
%autosetup -p1

%build
%meson --wrap-mode=nofallback
%meson_build

%install
%meson_install

%files
%license LICENSE
%{_libdir}/libcz-kay.so.%{somajor}*

%files devel
%doc README.md
%{_includedir}/CZ/AK
%{_libdir}/libcz-kay.so
%{_libdir}/pkgconfig/cz-kay.pc

%files data
%{_datadir}/Kay
%{_datadir}/fonts/cuarzo

%changelog
* @DATE@ Eduardo Hopperdietzel <ehopperdietzel@gmail.com> - @VERSION@-1
- Built from commit @COMMIT@.
