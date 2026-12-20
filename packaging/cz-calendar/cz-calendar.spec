# @VERSION@, @COMMIT@ and @DATE@ are filled in by packaging/obs-release.py
Name:           cz-calendar
Version:        @VERSION@
Release:        1%{?dist}
Summary:        A calendar for the Cuarzo desktop, with alerts even while it's closed
License:        LGPL-2.1-only
URL:            https://github.com/CuarzoSoftware/Calendar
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
BuildRequires:  pkgconfig(cz-asset-broker)
BuildRequires:  pkgconfig(libsystemd)

# Its alerts task (cz-calendar-alerts) is loaded by the daemon
Requires:       cz-taskd-daemon%{?_isa}
# Time zones of Internet accounts' events
Requires:       tzdata
# Internet accounts are added in System Settings, and it asks before Calendar uses them
Recommends:     cz-settings
# Alerts as notifications with Snooze and Close buttons
Recommends:     cz-gazette

%description
Calendar keeps your calendars and events in day, week, month and year views.
Its alerts task, run by cz-taskd, shows the alerts of events as notifications
even while the app is closed, and keeps the calendars of Internet accounts
(CalDAV) in sync (commit @COMMIT@).

%prep
%autosetup -p1

%build
%meson --wrap-mode=nofallback
%meson_build

%install
%meson_install

%check
desktop-file-validate %{buildroot}%{_datadir}/applications/org.cuarzo.Calendar.desktop

%files
%license LICENSE
%doc README.md
%{_bindir}/cz-calendar
%{_datadir}/applications/org.cuarzo.Calendar.desktop
%{_libdir}/cz-taskd/tasks/cz-calendar-alerts.so
%{_libdir}/cz-asset-broker/icon-plugins/org.cuarzo.Calendar.so

%changelog
* @DATE@ Eduardo Hopperdietzel <ehopperdietzel@gmail.com> - @VERSION@-1
- Built from commit @COMMIT@.
