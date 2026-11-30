# @VERSION@, @COMMIT@ and @DATE@ are filled in by packaging/obs-release.py
%global somajor 1

Name:           cz-srm
Version:        @VERSION@
Release:        1%{?dist}
Summary:        Cuarzo C++ library for building DRM/KMS applications
License:        LGPL-2.1-only
URL:            https://github.com/CuarzoSoftware/SRM
Source0:        %{name}-%{version}.tar.xz

BuildRequires:  meson
BuildRequires:  gcc-c++
BuildRequires:  pkgconfig(cz-core)
BuildRequires:  pkgconfig(cz-ream)
BuildRequires:  pkgconfig(libudev) >= 249
BuildRequires:  pkgconfig(libdrm) >= 2.4.113
BuildRequires:  pkgconfig(gbm) >= 23.2.1
BuildRequires:  pkgconfig(libdisplay-info)

%description
SRM (Simple Rendering Manager) drives screens through DRM/KMS: GPUs, connectors,
modes, rendering on multiple GPUs and direct scanout, used by the Cuarzo
compositor (commit @COMMIT@).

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
%{_libdir}/libcz-srm.so.%{somajor}*

%files devel
%doc README.md
%{_includedir}/CZ/SRM
%{_libdir}/libcz-srm.so
%{_libdir}/pkgconfig/cz-srm.pc

%changelog
* @DATE@ Eduardo Hopperdietzel <ehopperdietzel@gmail.com> - @VERSION@-1
- Built from commit @COMMIT@.
