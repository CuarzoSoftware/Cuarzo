# @VERSION@, @COMMIT@ and @DATE@ are filled in by packaging/obs-release.py
Name:           cuarzo-desktop
Version:        @VERSION@
Release:        1%{?dist}
Summary:        The Cuarzo desktop
License:        LGPL-2.1-only
URL:            https://github.com/CuarzoSoftware/Cuarzo
BuildArch:      noarch

# The session (the "Cuarzo" entry of the display manager) and the compositor
Requires:       cuarzo-session
Requires:       cz-crystals
# The shell
Requires:       cz-firmament
Requires:       cz-shelf
Requires:       cz-desk
Requires:       cz-gazette
Requires:       cz-text-input
Requires:       cz-launchpad
Requires:       cz-doorman
Requires:       cz-settings
# Background tasks of apps (e.g. Calendar's alerts), started with the session
Requires:       cz-taskd-daemon
# Shared icons, the icon theme cache
Requires:       cz-asset-broker-service
Requires:       cz-xdgkit-tools
# Apps: pictures and PDFs, the calendar, the contacts, the reminders, the mail (their tasks run in cz-taskd) and the web browser
Requires:       cz-retina
Requires:       cz-calendar
Requires:       cz-contacts
Requires:       cz-reminders
Requires:       cz-mail
Requires:       cz-voyager
# Portals: screen casting, the file chooser (Desk), GTK's for the rest
Requires:       xdg-desktop-portal
Requires:       xdg-desktop-portal-cz
Requires:       xdg-desktop-portal-gtk
# Qt apps (QT_QPA_PLATFORMTHEME=cuarzo, set by the session)
Requires:       cz-qtcuarzo
# GTK, Electron and Firefox apps' menus in the bar
Requires:       cz-appmenu
# The look: the icon theme (WhiteSur) and emojis (Inter, the text font, comes with cz-kay)
Requires:       cz-icon-theme
Requires:       google-noto-color-emoji-fonts
# Night Shift (Firmament runs gammastep) and videos' first frames as their icons in Desk
Requires:       gammastep
Requires:       ffmpegthumbnailer
# USB sticks and other disks: Desk mounts and ejects them with it
Requires:       udisks2

%description
Installs the whole Cuarzo desktop: the session, the Crystals compositor, the
shell (Firmament, Shelf, Desk, Gazette, Launchpad, Doorman), System Settings, the portals,
the Qt platform theme, the icon theme (WhiteSur), an emoji font, Night Shift
(gammastep), video thumbnails (ffmpegthumbnailer) and mounting disks (udisks2)
(packaging @COMMIT@).

%prep

%build

%install

%files

%changelog
* @DATE@ Eduardo Hopperdietzel <ehopperdietzel@gmail.com> - @VERSION@-1
- Packaging tree @COMMIT@.
