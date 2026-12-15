# @VERSION@, @COMMIT@ and @DATE@ are filled in by packaging/obs-release.py
%global somajor 0

Name:           cz-taskd
Version:        @VERSION@
Release:        1%{?dist}
Summary:        Cuarzo background tasks of apps: the library tasks use
License:        LGPL-2.1-only
URL:            https://github.com/CuarzoSoftware/Taskd
Source0:        %{name}-%{version}.tar.xz

BuildRequires:  meson
BuildRequires:  gcc-c++
BuildRequires:  systemd-rpm-macros
BuildRequires:  pkgconfig(cz-core)

%description
The library background tasks of Cuarzo apps use (TDTask, TDAlarm,
TDFileMonitor): tasks are shared libraries the cz-taskd daemon loads
(commit @COMMIT@).

%package        devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    devel
Headers and pkg-config file (with the tasks directory, tasksdir) for developing
tasks for cz-taskd.

%package        daemon
Summary:        The cz-taskd daemon
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    daemon
A user daemon, started with the Cuarzo session, that runs the background tasks
of apps (e.g. a calendar's alerts) even while the apps aren't running: shared
libraries it loads from its tasks directory, and unloads when they're removed.

%prep
%autosetup -p1

%build
# The example task isn't for users
%meson --wrap-mode=nofallback -Dbuild_examples=false -Dsystemd_user_unit_dir=%{_userunitdir}
%meson_build

%install
%meson_install

# Nothing to enable: the unit starts with the session (cuarzo-session.target.wants, from meson)

%files
%license LICENSE
%{_libdir}/libcz-taskd.so.%{somajor}*

%files devel
%doc README.md
%{_includedir}/CZ/Taskd
%{_libdir}/libcz-taskd.so
%{_libdir}/pkgconfig/cz-taskd.pc

%files daemon
%{_bindir}/cz-taskd
%dir %{_libdir}/cz-taskd
%dir %{_libdir}/cz-taskd/tasks
%{_userunitdir}/cz-taskd.service
%dir %{_userunitdir}/cuarzo-session.target.wants
%{_userunitdir}/cuarzo-session.target.wants/cz-taskd.service

%changelog
* @DATE@ Eduardo Hopperdietzel <ehopperdietzel@gmail.com> - @VERSION@-1
- Built from commit @COMMIT@.
