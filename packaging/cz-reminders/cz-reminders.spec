# @VERSION@, @COMMIT@ and @DATE@ are filled in by packaging/obs-release.py
Name:           cz-reminders
Version:        @VERSION@
Release:        1%{?dist}
Summary:        Reminders for the Cuarzo desktop, in sync with the Internet accounts
License:        LGPL-2.1-only
URL:            https://github.com/CuarzoSoftware/Reminders
Source0:        %{name}-%{version}.tar.xz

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

# Its task (cz-reminders-task: alerts and sync) is loaded by the daemon
Requires:       cz-taskd-daemon%{?_isa}
# The web pages of the reminders are opened with other apps
Requires:       xdg-utils
# Internet accounts are added in System Settings, and it asks before Reminders uses them
Recommends:     cz-settings

%description
Reminders keeps the things to do, in lists, with dates, alerts, tags and
subtasks. Its task, run by cz-taskd, shows the alerts and keeps the reminders of
Internet accounts (CalDAV) up to date even while the app is closed (commit @COMMIT@).

%prep
%autosetup -p1

%build
%meson --wrap-mode=nofallback
%meson_build

%install
%meson_install

%check
desktop-file-validate %{buildroot}%{_datadir}/applications/org.cuarzo.Reminders.desktop

%files
%license LICENSE
%doc README.md
%{_bindir}/cz-reminders
%{_datadir}/applications/org.cuarzo.Reminders.desktop
%{_libdir}/cz-taskd/tasks/cz-reminders-task.so

%changelog
* @DATE@ Eduardo Hopperdietzel <ehopperdietzel@gmail.com> - @VERSION@-1
- Built from commit @COMMIT@.
