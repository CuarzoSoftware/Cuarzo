# @VERSION@, @COMMIT@ and @DATE@ are filled in by packaging/obs-release.py
Name:           cz-crystals
Version:        @VERSION@
Release:        1%{?dist}
Summary:        The Cuarzo desktop's Wayland compositor
License:        LGPL-2.1-only
URL:            https://github.com/CuarzoSoftware/Crystals
Source0:        %{name}-%{version}.tar.xz

BuildRequires:  meson
BuildRequires:  gcc-c++
BuildRequires:  pkgconfig(wayland-server)
BuildRequires:  pkgconfig(libinput)
BuildRequires:  pkgconfig(cz-louvre)
BuildRequires:  pkgconfig(cz-core)
BuildRequires:  pkgconfig(cz-protocols)
BuildRequires:  pkgconfig(cz-skia)
BuildRequires:  pkgconfig(cz-ream)
BuildRequires:  pkgconfig(cz-kay)
BuildRequires:  pkgconfig(cz-xdgkit)
BuildRequires:  pkgconfig(cz-settings)
BuildRequires:  pkgconfig(cz-heaven-compositor)
# cz-screenrecord (screen recordings)
BuildRequires:  pkgconfig(wayland-client)
BuildRequires:  pkgconfig(gbm)
BuildRequires:  pkgconfig(egl)
BuildRequires:  pkgconfig(glesv2)
BuildRequires:  pkgconfig(libdrm)
BuildRequires:  pkgconfig(libavcodec)
BuildRequires:  pkgconfig(libavformat)
BuildRequires:  pkgconfig(libavfilter)
BuildRequires:  pkgconfig(libavdevice)
BuildRequires:  pkgconfig(libavutil)
BuildRequires:  pkgconfig(libswscale)
BuildRequires:  pkgconfig(libswresample)
# NVENC's headers: named, OBS won't pick between nv-codec-headers and a versioned one
BuildRequires:  nv-codec-headers
# Choices OBS won't make for FFmpeg's dependencies: JACK (libavdevice), tmpfiles (samba-common)
# and OpenCL (libavutil, libavfilter: Fedora's loader, not ocl-icd)
BuildRequires:  pipewire-jack-audio-connection-kit-libs
BuildRequires:  systemd
BuildRequires:  OpenCL-ICD-Loader

# The shell it starts (the cuarzo-desktop package requires them all)
Recommends:     cz-firmament
Recommends:     cz-shelf
Recommends:     cz-desk
Recommends:     cz-gazette
Recommends:     cz-text-input
Recommends:     cz-launchpad
# Its sounds (e.g. changing the volume) and what plays them
Recommends:     sound-theme-freedesktop
Recommends:     pipewire-utils
# The volume keys (wpctl)
Recommends:     wireplumber
# A high CPU priority when the user may not renice
Recommends:     rtkit

%description
Crystals is the Wayland compositor of the Cuarzo desktop: windows, workspaces,
Exposé, the global menu and the desktop shell (top bar, dock, desktop and
notifications, which it starts) (commit @COMMIT@).

%prep
%autosetup -p1

%build
%meson --wrap-mode=nofallback
%meson_build

%install
%meson_install

%files
%license LICENSE
%doc README.md
%{_bindir}/cz-crystals
%{_bindir}/cz-screencapture
%{_bindir}/cz-screenrecord
%{_datadir}/applications/org.cuarzo.Screenshot.desktop
%{_datadir}/sounds/cuarzo/

%changelog
* @DATE@ Eduardo Hopperdietzel <ehopperdietzel@gmail.com> - @VERSION@-1
- Built from commit @COMMIT@.
