# @VERSION@, @COMMIT@ and @DATE@ are filled in by packaging/obs-release.py
# cz-webkit isn't where the system looks for libraries: required by name
%global __requires_exclude ^libWPE.*$

Name:           cz-mail
Version:        @VERSION@
Release:        1%{?dist}
Summary:        Mail for the Cuarzo desktop, for IMAP and POP accounts
License:        LGPL-2.1-only
URL:            https://github.com/CuarzoSoftware/Mail
Source0:        %{name}-%{version}.tar.xz

ExclusiveArch:  x86_64 aarch64

BuildRequires:  meson
BuildRequires:  gcc-c++
BuildRequires:  desktop-file-utils
BuildRequires:  pkgconfig(cz-core)
BuildRequires:  pkgconfig(cz-skia)
BuildRequires:  pkgconfig(cz-ream)
BuildRequires:  pkgconfig(cz-kay)
# The messages are shown as web pages
BuildRequires:  pkgconfig(cz-kay-webview)
BuildRequires:  cz-webkit-devel
BuildRequires:  pkgconfig(cz-marco)
BuildRequires:  pkgconfig(cz-heaven-client)
BuildRequires:  pkgconfig(cz-services)
BuildRequires:  pkgconfig(cz-taskd)
BuildRequires:  pkgconfig(libsystemd)

Requires:       cz-webkit%{?_isa}
# Its task (cz-mail-task: receives and sends the mail) is loaded by the daemon
Requires:       cz-taskd-daemon%{?_isa}
# The links and the attachments of the messages are opened with other apps
Requires:       xdg-utils
# Internet accounts are added in System Settings, and it asks before Mail uses them
Recommends:     cz-settings

%description
Mail reads, writes and organizes the email of IMAP and POP accounts, with
formatted text, pictures and attachments. Its task, run by cz-taskd, receives
new messages, tells about them and sends yours even while the app is closed
(commit @COMMIT@).

%prep
%autosetup -p1

%build
export PKG_CONFIG_PATH=%{_libdir}/cz-webkit/pkgconfig
%meson --wrap-mode=nofallback
%meson_build

%install
%meson_install

%check
desktop-file-validate %{buildroot}%{_datadir}/applications/org.cuarzo.Mail.desktop

%files
%license LICENSE
%doc README.md
%{_bindir}/cz-mail
%{_datadir}/applications/org.cuarzo.Mail.desktop
%{_libdir}/cz-taskd/tasks/cz-mail-task.so

%changelog
* @DATE@ Eduardo Hopperdietzel <ehopperdietzel@gmail.com> - @VERSION@-1
- Built from commit @COMMIT@.
