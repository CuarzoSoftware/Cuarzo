# @VERSION@, @COMMIT@ and @DATE@ are filled in by packaging/obs-release.py
Name:           cz-contacts
Version:        @VERSION@
Release:        1%{?dist}
Summary:        Contacts for the Cuarzo desktop, in sync with the Internet accounts
License:        LGPL-2.1-only
URL:            https://github.com/CuarzoSoftware/Contacts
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

# Its sync task (cz-contacts-sync) is loaded by the daemon
Requires:       cz-taskd-daemon%{?_isa}
# Calls, messages, emails and addresses are opened with other apps
Requires:       xdg-utils
# Internet accounts are added in System Settings, and it asks before Contacts uses them
Recommends:     cz-settings

%description
Contacts keeps the people and companies you know, in lists and smart lists.
Its sync task, run by cz-taskd, keeps the contacts of Internet accounts
(CardDAV) up to date even while the app is closed (commit @COMMIT@).

%prep
%autosetup -p1

%build
%meson --wrap-mode=nofallback
%meson_build

%install
%meson_install

%check
desktop-file-validate %{buildroot}%{_datadir}/applications/org.cuarzo.Contacts.desktop

%files
%license LICENSE
%doc README.md
%{_bindir}/cz-contacts
%{_datadir}/applications/org.cuarzo.Contacts.desktop
%{_libdir}/cz-taskd/tasks/cz-contacts-sync.so

%changelog
* @DATE@ Eduardo Hopperdietzel <ehopperdietzel@gmail.com> - @VERSION@-1
- Built from commit @COMMIT@.
