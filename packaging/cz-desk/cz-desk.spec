# @VERSION@, @COMMIT@ and @DATE@ are filled in by packaging/obs-release.py
Name:           cz-desk
Version:        @VERSION@
Release:        1%{?dist}
Summary:        The Cuarzo desktop's desktop and file manager
License:        LGPL-2.1-only
URL:            https://github.com/CuarzoSoftware/Desk
Source0:        %{name}-%{version}.tar.xz

BuildRequires:  meson
BuildRequires:  gcc-c++
BuildRequires:  systemd-rpm-macros
BuildRequires:  pkgconfig(cz-core)
BuildRequires:  pkgconfig(cz-skia)
BuildRequires:  pkgconfig(cz-ream)
BuildRequires:  pkgconfig(cz-kay)
BuildRequires:  pkgconfig(cz-marco)
BuildRequires:  pkgconfig(cz-xdgkit)
BuildRequires:  pkgconfig(cz-asset-broker)
BuildRequires:  pkgconfig(cz-heaven-client)
BuildRequires:  pkgconfig(libarchive)

# Opening files with other apps; files of other disks to their trash
Recommends:     xdg-utils
Recommends:     /usr/bin/gio
# Mounting the disks that are connected, and ejecting them
Recommends:     udisks2
# Its file chooser is the apps' Open/Save dialogs through the portal
Recommends:     xdg-desktop-portal
# Videos' first frames as their icons (any thumbnailer will do)
Recommends:     ffmpegthumbnailer
# The logos of AppImages (unsquashfs)
Recommends:     squashfs-tools

%description
Desk is the desktop of the Cuarzo desktop (its picture and icons) and its file
manager: folder windows, the trash, Get Info, and the apps' Open and Save
dialogs (the file chooser portal) (commit @COMMIT@).

%prep
%autosetup -p1

%build
%meson --wrap-mode=nofallback -Dportal_data_dir=%{_datadir}/xdg-desktop-portal
%meson_build

%install
%meson_install

%files
%license LICENSE
%doc README.md
%{_bindir}/cz-desk
%{_userunitdir}/cz-desk.service
%{_datadir}/cz-desk
%{_datadir}/xdg-desktop-portal/portals/cz-desk.portal
%{_datadir}/applications/org.cuarzo.Desk.desktop
%{_datadir}/applications/org.cuarzo.ArchiveUtility.desktop

%changelog
* @DATE@ Eduardo Hopperdietzel <ehopperdietzel@gmail.com> - @VERSION@-1
- Built from commit @COMMIT@.
