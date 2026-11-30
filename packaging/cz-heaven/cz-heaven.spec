# @VERSION@, @COMMIT@ and @DATE@ are filled in by packaging/obs-release.py
%global somajor 0

Name:           cz-heaven
Version:        @VERSION@
Release:        1%{?dist}
Summary:        Cuarzo global menu libraries (bar, client and compositor)
License:        LGPL-2.1-only
URL:            https://github.com/CuarzoSoftware/Heaven
Source0:        %{name}-%{version}.tar.xz

BuildRequires:  meson
BuildRequires:  gcc-c++
BuildRequires:  pkgconfig(cz-core)
BuildRequires:  pkgconfig(libsystemd)
BuildRequires:  pkgconfig(xkbcommon)

%description
Heaven is the global menu protocol of the Cuarzo desktop (over D-Bus): apps
publish their menus with the client library, the top bar shows them with the
bar library and the compositor tells them apart with the compositor library
(commit @COMMIT@).

%package        devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    devel
Headers and pkg-config files (cz-heaven-bar, cz-heaven-client,
cz-heaven-compositor) for developing with %{name}.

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
%{_libdir}/libcz-heaven-bar.so.%{somajor}*
%{_libdir}/libcz-heaven-client.so.%{somajor}*
%{_libdir}/libcz-heaven-compositor.so.%{somajor}*

%files devel
%doc README.md
%{_includedir}/CZ/Heaven
%{_libdir}/libcz-heaven-bar.so
%{_libdir}/libcz-heaven-client.so
%{_libdir}/libcz-heaven-compositor.so
%{_libdir}/pkgconfig/cz-heaven-bar.pc
%{_libdir}/pkgconfig/cz-heaven-client.pc
%{_libdir}/pkgconfig/cz-heaven-compositor.pc

%changelog
* @DATE@ Eduardo Hopperdietzel <ehopperdietzel@gmail.com> - @VERSION@-1
- Built from commit @COMMIT@.
