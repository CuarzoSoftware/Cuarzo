# @VERSION@, @COMMIT@ and @DATE@ are filled in by packaging/obs-release.py
Name:           cz-icon-theme
Version:        @VERSION@
Release:        1%{?dist}
Summary:        The Cuarzo desktop's icon theme (WhiteSur)
License:        GPL-3.0-or-later
URL:            https://github.com/CuarzoSoftware/IconTheme
Source0:        %{name}-%{version}.tar.xz
BuildArch:      noarch

BuildRequires:  meson

%description
The icon theme of the Cuarzo desktop: the WhiteSur icon theme by Vince Liuice,
in the two variants Cuarzo uses, WhiteSur and WhiteSur-light (commit @COMMIT@).

%prep
%autosetup -p1

%build
%meson
%meson_build

%install
%meson_install

%files
%license COPYING
%doc README.md AUTHORS UPSTREAM
%{_datadir}/icons/WhiteSur
%{_datadir}/icons/WhiteSur-light

%changelog
* @DATE@ Eduardo Hopperdietzel <ehopperdietzel@gmail.com> - @VERSION@-1
- Built from commit @COMMIT@.
