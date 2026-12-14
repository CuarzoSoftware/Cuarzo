# @VERSION@, @COMMIT@ and @DATE@ are filled in by packaging/obs-release.py
Name:           cz-levels-pro
Version:        @VERSION@
Release:        1%{?dist}
Summary:        A digital audio workstation for the Cuarzo desktop
# Levels Pro: LGPL 2.1. Bundled headers: CLAP's (MIT), AudioBox's kay-ui extension (LGPL 2.1)
License:        LGPL-2.1-only AND MIT
URL:            https://github.com/CuarzoSoftware/Levels-Pro
Source0:        %{name}-%{version}.tar.xz

BuildRequires:  meson
BuildRequires:  gcc-c++
BuildRequires:  desktop-file-utils
BuildRequires:  wayland-devel
BuildRequires:  pkgconfig(cz-core)
BuildRequires:  pkgconfig(cz-skia)
BuildRequires:  pkgconfig(cz-ream)
BuildRequires:  pkgconfig(cz-kay)
BuildRequires:  pkgconfig(cz-marco)
BuildRequires:  pkgconfig(cz-heaven-client)
BuildRequires:  pkgconfig(libpipewire-0.3)
BuildRequires:  pkgconfig(libsystemd)
BuildRequires:  pkgconfig(wayland-client)
BuildRequires:  pkgconfig(wayland-protocols)

Requires:       pipewire
# The AudioBox plug-ins, with their own interfaces in Levels Pro
Recommends:     cz-audiobox

%description
Levels Pro is a digital audio workstation for the Cuarzo desktop: audio and
MIDI tracks, the Piano Roll, the Mixer, automation, Flex Time, built-in
instruments and CLAP plug-ins, recording through PipeWire (commit @COMMIT@).

%prep
%autosetup -p1

%build
%meson --wrap-mode=nofallback
%meson_build

%install
%meson_install

%check
desktop-file-validate %{buildroot}%{_datadir}/applications/org.cuarzo.LevelsPro.desktop

%files
%license LICENSE
%doc README.md
%{_bindir}/cz-levels-pro
%{_datadir}/applications/org.cuarzo.LevelsPro.desktop
%{_datadir}/mime/packages/org.cuarzo.LevelsPro.xml
%{_datadir}/icons/hicolor/scalable/apps/org.cuarzo.LevelsPro.svg

%changelog
* @DATE@ Eduardo Hopperdietzel <ehopperdietzel@gmail.com> - @VERSION@-1
- Built from commit @COMMIT@.
