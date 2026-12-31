# @VERSION@, @COMMIT@ and @DATE@ are filled in by packaging/obs-release.py
%global somajor 0

Name:           cz-settings
Version:        @VERSION@
Release:        1%{?dist}
Summary:        The Cuarzo desktop's System Settings
License:        LGPL-2.1-only
URL:            https://github.com/CuarzoSoftware/Settings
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
BuildRequires:  pkgconfig(cz-xdgkit)
BuildRequires:  pkgconfig(cz-asset-broker)
BuildRequires:  pkgconfig(cz-taskd)
BuildRequires:  pkgconfig(libsystemd)
Requires:       %{name}-libs%{?_isa} = %{version}-%{release}

# The keyboard layouts (evdev.xml), the alert sounds
Recommends:     xkeyboard-config
Recommends:     sound-theme-freedesktop
# The double click speed for GTK apps (gsettings, org.gnome.desktop.peripherals.mouse)
Recommends:     gsettings-desktop-schemas
Recommends:     /usr/bin/gsettings
# The schedule task (dark mode, Night Shift and the wallpaper at their times)
Requires:       cz-taskd-daemon%{?_isa}
Recommends:     tzdata

%description
System Settings of the Cuarzo desktop: Wi-Fi, displays, sound, keyboard, mouse
and trackpad, appearance and wallpaper (commit @COMMIT@). Its schedule task, run
by cz-taskd, switches dark mode, Night Shift and the wallpaper at their times.

%package        libs
Summary:        The settings files of the Cuarzo desktop

%description    libs
The library that reads and writes the settings files of the Cuarzo desktop:
System Settings writes them, and the compositor and others read them.

%package        devel
Summary:        Development files for %{name}-libs
Requires:       %{name}-libs%{?_isa} = %{version}-%{release}

%description    devel
Headers and pkg-config file for programs that read the settings of the Cuarzo
desktop.

%prep
%autosetup -p1

%build
%meson --wrap-mode=nofallback
%meson_build

%install
%meson_install

%check
desktop-file-validate %{buildroot}%{_datadir}/applications/org.cuarzo.Settings.desktop

%files
%license LICENSE
%doc README.md
%{_bindir}/cz-settings
%{_datadir}/applications/org.cuarzo.Settings.desktop
%{_libdir}/cz-taskd/tasks/cz-settings-schedule.so

%files libs
%license LICENSE
%{_libdir}/libcz-settings.so.%{somajor}*

%files devel
%{_includedir}/CZ/Settings
%{_libdir}/libcz-settings.so
%{_libdir}/pkgconfig/cz-settings.pc

%changelog
* @DATE@ Eduardo Hopperdietzel <ehopperdietzel@gmail.com> - @VERSION@-1
- Built from commit @COMMIT@.
