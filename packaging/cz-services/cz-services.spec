# @VERSION@, @COMMIT@ and @DATE@ are filled in by packaging/obs-release.py
%global somajor 0

Name:           cz-services
Version:        @VERSION@
Release:        1%{?dist}
Summary:        Cuarzo C++ clients of the system services a desktop needs
License:        LGPL-2.1-only
URL:            https://github.com/CuarzoSoftware/Services
Source0:        %{name}-%{version}.tar.xz

BuildRequires:  meson
BuildRequires:  gcc-c++
BuildRequires:  pkgconfig(cz-core)
BuildRequires:  pkgconfig(libsystemd)
BuildRequires:  pkgconfig(libcurl)
BuildRequires:  pkgconfig(libxml-2.0)

# What each service talks to (each one works without the others)
Recommends:     NetworkManager
Recommends:     upower
Recommends:     pulseaudio-utils
Recommends:     pipewire-utils
Recommends:     playerctl
Recommends:     curl
# Internet Accounts' passwords (any Secret Service; without one they're kept in a file)
Recommends:     gnome-keyring

%description
Clients of the system and session services the Cuarzo desktop needs: Wi-Fi
(NetworkManager), audio (PipeWire/PulseAudio), battery (UPower), media players
(MPRIS), notifications and Internet accounts (CalDAV) (commit @COMMIT@).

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
%{_libdir}/libcz-services.so.%{somajor}*

%files devel
%doc README.md
%{_includedir}/CZ/Services
%{_libdir}/libcz-services.so
%{_libdir}/pkgconfig/cz-services.pc

%changelog
* @DATE@ Eduardo Hopperdietzel <ehopperdietzel@gmail.com> - @VERSION@-1
- Built from commit @COMMIT@.
