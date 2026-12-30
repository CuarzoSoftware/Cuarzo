# @VERSION@, @COMMIT@ and @DATE@ are filled in by packaging/obs-release.py
# cz-webkit isn't where the system looks for libraries: required by name
%global __requires_exclude ^libWPE.*$

Name:           cz-voyager
Version:        @VERSION@
Release:        1%{?dist}
Summary:        The web browser of the Cuarzo desktop
License:        LGPL-2.1-only
URL:            https://github.com/CuarzoSoftware/Voyager
Source0:        %{name}-%{version}.tar.xz

ExclusiveArch:  x86_64 aarch64

BuildRequires:  meson
BuildRequires:  gcc-c++
BuildRequires:  desktop-file-utils
BuildRequires:  cz-webkit-devel
BuildRequires:  pkgconfig(cz-core)
BuildRequires:  pkgconfig(cz-skia)
BuildRequires:  pkgconfig(cz-ream)
BuildRequires:  pkgconfig(cz-kay)
BuildRequires:  pkgconfig(cz-kay-webview)
BuildRequires:  pkgconfig(cz-marco)
BuildRequires:  pkgconfig(cz-heaven-client)
BuildRequires:  pkgconfig(cz-services)
BuildRequires:  pkgconfig(cz-taskd)
BuildRequires:  pkgconfig(libsystemd)
BuildRequires:  pkgconfig(libcurl)
BuildRequires:  pkgconfig(libcrypto) >= 3

Requires:       cz-webkit%{?_isa}
Requires:       hicolor-icon-theme
# Its task (cz-voyager-task: the sites' push notifications) is loaded by the daemon
Requires:       cz-taskd-daemon%{?_isa}
# The sites' notifications
Recommends:     cz-gazette
# Sharing the screen in video calls
Recommends:     xdg-desktop-portal-cz

%description
Voyager is a web browser with tabs, pinned tabs, bookmarks, history, downloads,
site notifications and video calls. WebKit draws the pages. Its task, run by
cz-taskd, receives the push notifications of the sites even while the browser is
closed (commit @COMMIT@).

%prep
%autosetup -p1

%build
export PKG_CONFIG_PATH=%{_libdir}/cz-webkit/pkgconfig
%meson --wrap-mode=nofallback
%meson_build

%install
%meson_install

%check
desktop-file-validate %{buildroot}%{_datadir}/applications/org.cuarzo.Voyager.desktop

%files
%license LICENSE
%doc README.md
%{_bindir}/cz-voyager
%{_datadir}/applications/org.cuarzo.Voyager.desktop
%{_datadir}/icons/hicolor/scalable/apps/org.cuarzo.Voyager.svg
%{_libdir}/cz-taskd/tasks/cz-voyager-task.so
%{_libdir}/cz-voyager/

%changelog
* @DATE@ Eduardo Hopperdietzel <ehopperdietzel@gmail.com> - @VERSION@-1
- Built from commit @COMMIT@.
