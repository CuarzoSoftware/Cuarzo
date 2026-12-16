# @VERSION@, @COMMIT@ and @DATE@ are filled in by packaging/obs-release.py
Name:           cz-mail
Version:        @VERSION@
Release:        1%{?dist}
Summary:        Mail for the Cuarzo desktop, for IMAP and POP accounts
# litehtml (BSD) and its HTML parser, gumbo (Apache, with a UTF-8 decoder under MIT), are built in
License:        LGPL-2.1-only AND BSD-3-Clause AND Apache-2.0 AND MIT
URL:            https://github.com/CuarzoSoftware/Mail
Source0:        %{name}-%{version}.tar.xz

# How it lays out messages in HTML: a copy with changes, built into the app (third_party/README.md)
Provides:       bundled(litehtml) = 0.9
Provides:       bundled(gumbo-parser)

BuildRequires:  meson
BuildRequires:  gcc-c++
BuildRequires:  desktop-file-utils
BuildRequires:  pkgconfig(cz-core)
BuildRequires:  pkgconfig(cz-skia)
BuildRequires:  pkgconfig(cz-ream)
BuildRequires:  pkgconfig(cz-kay)
BuildRequires:  pkgconfig(cz-marco)
BuildRequires:  pkgconfig(cz-heaven-client)
BuildRequires:  pkgconfig(cz-services)
BuildRequires:  pkgconfig(cz-taskd)
BuildRequires:  pkgconfig(libsystemd)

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
# With names of their own, for %%license
cp -p third_party/litehtml/LICENSE LICENSE.litehtml
cp -p third_party/litehtml/src/gumbo/LICENSE LICENSE.gumbo

%build
%meson --wrap-mode=nofallback
%meson_build

%install
%meson_install

%check
desktop-file-validate %{buildroot}%{_datadir}/applications/org.cuarzo.Mail.desktop

%files
%license LICENSE LICENSE.litehtml LICENSE.gumbo
%doc README.md
%{_bindir}/cz-mail
%{_datadir}/applications/org.cuarzo.Mail.desktop
%{_libdir}/cz-taskd/tasks/cz-mail-task.so

%changelog
* @DATE@ Eduardo Hopperdietzel <ehopperdietzel@gmail.com> - @VERSION@-1
- Built from commit @COMMIT@.
