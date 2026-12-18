# @VERSION@, @COMMIT@ and @DATE@ are filled in by packaging/obs-release.py
Name:           cz-audiobox
Version:        @VERSION@
Release:        1%{?dist}
Summary:        AudioBox CLAP plug-ins with user interfaces made with Kay
# AudioBox: LGPL 2.1. Bundled: CLAP's headers (MIT), PFFFT (BSD-like), HIIR (WTFPL), dr_flac (MIT-0)
License:        LGPL-2.1-only AND MIT AND BSD-3-Clause AND WTFPL AND MIT-0
URL:            https://github.com/CuarzoSoftware/AudioBox
Source0:        %{name}-%{version}.tar.xz

BuildRequires:  meson
BuildRequires:  gcc-c++
BuildRequires:  pkgconfig(cz-core)
BuildRequires:  pkgconfig(cz-skia)
BuildRequires:  pkgconfig(cz-ream)
BuildRequires:  pkgconfig(cz-kay)

# AudioBox Sampled Piano and Drums download their samples with libcurl, or the curl command
Recommends:     curl

%description
AudioBox is a CLAP extension (kay-ui) that lets plug-ins show user interfaces
made with Kay inside Cuarzo hosts such as Levels Pro, and its plug-ins: Gain,
EQ, Comp, Sat, Verb, Limit, Delay, Piano (modeled, no samples), Sampled Piano
(the Salamander Grand Piano V3, downloaded on first use), Drums and Synth
(commit @COMMIT@).

%package        devel
Summary:        AudioBox's kay-ui CLAP extension (development files)

%description    devel
The kay-ui CLAP extension's header and pkg-config file, for plug-ins and hosts
that show user interfaces made with Kay.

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
%dir %{_libdir}/clap
%{_libdir}/clap/audiobox-*.clap

%files devel
%license LICENSE
%{_includedir}/audiobox/
%{_libdir}/pkgconfig/cz-audiobox.pc

%changelog
* @DATE@ Eduardo Hopperdietzel <ehopperdietzel@gmail.com> - @VERSION@-1
- Built from commit @COMMIT@.
