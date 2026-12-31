# @VERSION@, @COMMIT@ and @DATE@ are filled in by packaging/obs-release.py
Name:           cz-text-input
Version:        @VERSION@
Release:        1%{?dist}
Summary:        The Cuarzo desktop's emoji picker and input methods
License:        LGPL-2.1-only
URL:            https://github.com/CuarzoSoftware/TextInput
Source0:        %{name}-%{version}.tar.xz

BuildRequires:  meson
BuildRequires:  gcc-c++
BuildRequires:  systemd-rpm-macros
BuildRequires:  pkgconfig(cz-core)
BuildRequires:  pkgconfig(cz-skia)
BuildRequires:  pkgconfig(cz-ream)
BuildRequires:  pkgconfig(cz-kay)
BuildRequires:  pkgconfig(cz-marco)
BuildRequires:  pkgconfig(cz-settings)
BuildRequires:  pkgconfig(libsystemd)

# Writing in Chinese, Japanese, Korean...
Suggests:       ibus

%description
cz-text-input shows the emoji picker of the Cuarzo desktop next to the text
cursor of any app, and runs the input method chosen in System Settings (IBus,
Fcitx 5...). Started by the compositor (commit @COMMIT@).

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
%{_bindir}/cz-text-input
%{_userunitdir}/cz-text-input.service

%changelog
* @DATE@ Eduardo Hopperdietzel <ehopperdietzel@gmail.com> - @VERSION@-1
- Built from commit @COMMIT@.
