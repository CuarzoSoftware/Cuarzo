# @VERSION@, @COMMIT@ and @DATE@ are filled in by packaging/obs-release.py
%global somajor 2
%global indexer %{_bindir}/cz-xdgkit-icon-theme-indexer
# Quiet: it's run by the package manager
%global index XDGKIT_DEBUG=0 %{indexer} >/dev/null 2>&1 || :

Name:           cz-xdgkit
Version:        @VERSION@
Release:        1%{?dist}
Summary:        Cuarzo C++ library for XDG specifications (icon themes, desktop entries, MIME)
License:        LGPL-2.1-only
URL:            https://github.com/CuarzoSoftware/XDGKit
Source0:        %{name}-%{version}.tar.xz

BuildRequires:  meson
BuildRequires:  gcc-c++
BuildRequires:  pkgconfig(cz-core)

# Faster icon lookups (the cache), not required
Recommends:     %{name}-tools%{?_isa} = %{version}-%{release}

%description
XDG specifications for the Cuarzo desktop: icon themes, desktop entries, the
MIME database, user directories and the trash (commit @COMMIT@).

%package        devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    devel
Headers and pkg-config file for developing with %{name}.

%package        tools
Summary:        Icon theme cache of %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    tools
cz-xdgkit-icon-theme-indexer caches the icon themes in /var/cache/xdgkit, so
apps using %{name} find icons faster. It's run when this package is installed
and whenever icon themes change.

%prep
%autosetup -p1

%build
# The examples aren't for users
%meson --wrap-mode=nofallback -Dbuild_examples=false
%meson_build

%install
%meson_install

%post tools
%{index}

%transfiletriggerin tools -- %{_datadir}/icons
# Icon themes installed, updated or removed: indexed again
%{index}

%transfiletriggerpostun tools -- %{_datadir}/icons
%{index}

%postun tools
if [ $1 -eq 0 ]; then
    rm -rf %{_localstatedir}/cache/xdgkit
fi

%files
%license LICENSE
%{_libdir}/libcz-xdgkit.so.%{somajor}*

%files devel
%doc README.md
%{_includedir}/CZ/XDG
%{_libdir}/libcz-xdgkit.so
%{_libdir}/pkgconfig/cz-xdgkit.pc

%files tools
%{indexer}

%changelog
* @DATE@ Eduardo Hopperdietzel <ehopperdietzel@gmail.com> - @VERSION@-1
- Built from commit @COMMIT@.
