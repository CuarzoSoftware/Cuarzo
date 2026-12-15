# @VERSION@, @COMMIT@ and @DATE@ are filled in by packaging/obs-release.py
Name:           cz-retina
Version:        @VERSION@
Release:        1%{?dist}
Summary:        An image and PDF viewer and editor for the Cuarzo desktop
License:        LGPL-2.1-only
URL:            https://github.com/CuarzoSoftware/Retina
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
BuildRequires:  pkgconfig(poppler-glib)
BuildRequires:  pkgconfig(cairo)
# Poppler's headers pull libcurl-devel, which needs pkgconfig(openssl): openssl-devel and
# openssl3-devel both provide it, OBS won't pick one
BuildRequires:  openssl-devel

%description
Retina shows and edits pictures (PNG, JPEG, WebP, BMP, ICO, SVG) and PDF
documents, like Preview: thumbnails and a table of contents, zoom, rotation,
search and text selection in PDFs, highlights, notes, shapes, text and sketches,
crop, color adjustments and resizing, saving and exporting (commit @COMMIT@).

%prep
%autosetup -p1

%build
%meson --wrap-mode=nofallback -Dpdf=enabled
%meson_build

%install
%meson_install

%check
desktop-file-validate %{buildroot}%{_datadir}/applications/org.cuarzo.Retina.desktop

%files
%license LICENSE
%doc README.md
%{_bindir}/cz-retina
%{_datadir}/applications/org.cuarzo.Retina.desktop

%changelog
* @DATE@ Eduardo Hopperdietzel <ehopperdietzel@gmail.com> - @VERSION@-1
- Built from commit @COMMIT@.
