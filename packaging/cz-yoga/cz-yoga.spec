# @VERSION@, @COMMIT@ and @DATE@ are filled in by packaging/obs-release.py
%global somajor 3

Name:           cz-yoga
Version:        @VERSION@
Release:        1%{?dist}
Summary:        Cuarzo build of Yoga, the flexbox layout engine
License:        MIT
URL:            https://github.com/CuarzoSoftware/Yoga
Source0:        %{name}-%{version}.tar.xz

BuildRequires:  meson
BuildRequires:  gcc-c++

%description
Meta's Yoga flexbox layout engine as a shared library, used by the Cuarzo
desktop (commit @COMMIT@).

%package        devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    devel
Headers (included as <yoga/Yoga.h>) and pkg-config file for developing with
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
%{_libdir}/libcz-yoga.so.%{somajor}*

%files devel
%doc README.md
%{_includedir}/CZ/yoga
%{_libdir}/libcz-yoga.so
%{_libdir}/pkgconfig/cz-yoga.pc

%changelog
* @DATE@ Eduardo Hopperdietzel <ehopperdietzel@gmail.com> - @VERSION@-1
- Built from commit @COMMIT@.
