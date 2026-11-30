# @VERSION@, @COMMIT@ and @DATE@ are filled in by packaging/obs-release.py
%global somajor 0

Name:           cz-asset-broker
Version:        @VERSION@
Release:        1%{?dist}
Summary:        Cuarzo icon and asset loading, shared between apps
License:        LGPL-2.1-only
URL:            https://github.com/CuarzoSoftware/AssetBroker
Source0:        %{name}-%{version}.tar.xz
# Enables the service's socket for every user (see %%post service)
Source1:        80-cz-asset-broker.preset

BuildRequires:  meson
BuildRequires:  gcc-c++
BuildRequires:  systemd-rpm-macros
BuildRequires:  pkgconfig(cz-core)
BuildRequires:  pkgconfig(cz-ream)
BuildRequires:  pkgconfig(cz-xdgkit)
BuildRequires:  pkgconfig(libdrm) >= 2.4.113

# Apps share icons through the service when it runs (they make their own without it)
Recommends:     %{name}-service%{?_isa} = %{version}-%{release}

%description
Loads icons and other assets for Cuarzo apps, optionally shared between them as
DMA-bufs through the cz-asset-broker service (commit @COMMIT@).

%package        devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    devel
Headers and pkg-config file for developing with %{name}.

%package        service
Summary:        The cz-asset-broker service
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    service
Renders icons and assets once for all the apps of a user session and shares
them as DMA-bufs. Started by systemd on the first connection (socket activation).

%prep
%autosetup -p1

%build
# The examples aren't for users
%meson --wrap-mode=nofallback -Dbuild_examples=false -Dsystemd_user_unit_dir=%{_userunitdir}
%meson_build

%install
%meson_install
install -Dm644 %{SOURCE1} %{buildroot}%{_userpresetdir}/80-cz-asset-broker.preset

%post service
%systemd_user_post cz-asset-broker.socket

%preun service
%systemd_user_preun cz-asset-broker.socket

%files
%license LICENSE
%{_libdir}/libcz-asset-broker.so.%{somajor}*

%files devel
%doc README.md
%{_includedir}/CZ/AssetBroker
%{_libdir}/libcz-asset-broker.so
%{_libdir}/pkgconfig/cz-asset-broker.pc

%files service
%{_bindir}/cz-asset-broker
%{_userunitdir}/cz-asset-broker.service
%{_userunitdir}/cz-asset-broker.socket
%{_userpresetdir}/80-cz-asset-broker.preset

%changelog
* @DATE@ Eduardo Hopperdietzel <ehopperdietzel@gmail.com> - @VERSION@-1
- Built from commit @COMMIT@.
