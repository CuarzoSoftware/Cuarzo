# @VERSION@, @COMMIT@ and @DATE@ are filled in by packaging/obs-release.py
%global toolchain clang
# Without debug information nor LTO: they need more memory and disk than builders have
%global debug_package %{nil}
%global _lto_cflags %{nil}
# Memory for each job (MB)
%global _smp_tasksize_proc 2600

# In folders of its own, not to be mistaken for the distribution's WPE WebKit: this one has more API
%global webkitdir %{_libdir}/cz-webkit
%global __provides_exclude_from ^%{webkitdir}/.*$
%global __requires_exclude ^lib(WPE|rice).*$

Name:           cz-webkit
Version:        @VERSION@
Release:        1%{?dist}
Summary:        WPE WebKit with some changes, for the Cuarzo desktop
# WebKit, and librice with the Rust crates built into it
License:        LGPL-2.1-or-later AND BSD-2-Clause AND BSD-3-Clause AND MIT AND Apache-2.0 AND ISC
URL:            https://github.com/CuarzoSoftware/WebKit
Source0:        %{name}-%{version}.tar.xz

# 32-bit systems can't hold its build
ExclusiveArch:  x86_64 aarch64

Provides:       bundled(librice) = 0.4.3

BuildRequires:  clang
BuildRequires:  lld
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  python3
BuildRequires:  ruby
BuildRequires:  rubygem-json
BuildRequires:  perl-interpreter
BuildRequires:  perl(English)
BuildRequires:  perl(File::Copy)
BuildRequires:  perl(FindBin)
BuildRequires:  perl(JSON::PP)
BuildRequires:  perl(bigint)
BuildRequires:  perl(File::Compare)
BuildRequires:  perl(File::Find)
BuildRequires:  perl(lib)
BuildRequires:  gperf
BuildRequires:  unifdef
BuildRequires:  gettext
BuildRequires:  cargo
BuildRequires:  cargo-c
BuildRequires:  bubblewrap
BuildRequires:  xdg-dbus-proxy
BuildRequires:  enchant2-devel
BuildRequires:  hyphen-devel
BuildRequires:  libatomic
BuildRequires:  libjpeg-turbo-devel
BuildRequires:  libgcrypt-devel
BuildRequires:  libtasn1-tools
BuildRequires:  openssl-devel
BuildRequires:  pkgconfig(atk)
BuildRequires:  pkgconfig(atk-bridge-2.0)
BuildRequires:  pkgconfig(atspi-2)
BuildRequires:  pkgconfig(egl)
BuildRequires:  pkgconfig(epoxy)
BuildRequires:  pkgconfig(expat)
BuildRequires:  pkgconfig(fontconfig)
BuildRequires:  pkgconfig(freetype2)
BuildRequires:  pkgconfig(gbm)
BuildRequires:  pkgconfig(gio-unix-2.0)
BuildRequires:  pkgconfig(gstreamer-1.0)
BuildRequires:  pkgconfig(gstreamer-plugins-base-1.0)
BuildRequires:  pkgconfig(gstreamer-plugins-bad-1.0)
BuildRequires:  pkgconfig(harfbuzz)
BuildRequires:  pkgconfig(harfbuzz-icu)
BuildRequires:  pkgconfig(icu-uc)
BuildRequires:  pkgconfig(lcms2)
BuildRequires:  pkgconfig(libavif)
BuildRequires:  pkgconfig(libdrm)
BuildRequires:  pkgconfig(libinput)
BuildRequires:  pkgconfig(libjxl)
BuildRequires:  pkgconfig(libpng)
BuildRequires:  pkgconfig(libseccomp)
BuildRequires:  pkgconfig(libsoup-3.0)
BuildRequires:  pkgconfig(libsystemd)
BuildRequires:  pkgconfig(libtasn1)
BuildRequires:  pkgconfig(libwebp)
BuildRequires:  pkgconfig(libxml-2.0)
BuildRequires:  pkgconfig(libxslt)
BuildRequires:  pkgconfig(manette-0.2)
BuildRequires:  pkgconfig(sqlite3)
BuildRequires:  pkgconfig(wayland-client)
BuildRequires:  pkgconfig(xkbcommon)
BuildRequires:  pkgconfig(zlib)

# The sandbox the pages run in
Requires:       bubblewrap
Requires:       xdg-dbus-proxy
# Video, audio and calls
Requires:       gstreamer1-plugins-good
Requires:       gstreamer1-plugins-bad-free
Requires:       libnice-gstreamer1
Recommends:     gstreamer1-plugin-libav
# Sharing the screen
Recommends:     pipewire-gstreamer

%description
The web engine of Voyager and Mail, the web browser and the mail app of the
Cuarzo desktop: WPE WebKit, with drag and drop with other apps, pages under
translucent toolbars and other changes. It can be installed along with the
distribution's WPE WebKit (commit @COMMIT@).

%package        devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       pkgconfig(libsoup-3.0)
Requires:       pkgconfig(gio-unix-2.0)
Requires:       pkgconfig(xkbcommon)

%description    devel
Headers and pkg-config files for developing with %{name}. They're in
%{webkitdir}/pkgconfig: add it to PKG_CONFIG_PATH.

%prep
%autosetup -p1

%build
# librice, which makes the connections of video calls, first
RICE=$PWD/cuarzo/librice/out
pushd cuarzo/librice
for crate in rice-proto rice-io; do
    cargo cinstall --offline --locked --release --prefix=$RICE --libdir=$RICE/lib --library-type=cdylib -p $crate
done
popd

export PKG_CONFIG_PATH=$RICE/lib/pkgconfig
export CFLAGS="$(echo '%{build_cflags}' | sed 's/ -g / /')"
export CXXFLAGS="$(echo '%{build_cxxflags}' | sed 's/ -g / /')"
# The same as in cuarzo/build.sh
%ifarch x86_64
export CFLAGS="$CFLAGS -fcf-protection=none"
export CXXFLAGS="$CXXFLAGS -fcf-protection=none"
%endif
%cmake -G Ninja $(cat cuarzo/options) \
    -DCMAKE_INSTALL_LIBDIR=%{_lib}/cz-webkit \
    -DLIB_INSTALL_DIR=%{webkitdir} \
    -DCMAKE_INSTALL_LIBEXECDIR=libexec/cz-webkit \
    -DCMAKE_INSTALL_INCLUDEDIR=include/cz-webkit \
    -DCMAKE_INSTALL_DATADIR=share/cz-webkit \
    -DCMAKE_INSTALL_DATAROOTDIR=share/cz-webkit \
    -DCMAKE_INSTALL_RPATH=%{webkitdir} \
    -DCMAKE_SHARED_LINKER_FLAGS="%{build_ldflags} -fuse-ld=lld" \
    -DCMAKE_EXE_LINKER_FLAGS="%{build_ldflags} -fuse-ld=lld"
%cmake_build

%install
%cmake_install
cp -a cuarzo/librice/out/lib/librice-*.so.* %{buildroot}%{webkitdir}/
cp -p cuarzo/librice/LICENSE-MIT LICENSE.librice

%files
%license Source/WebCore/LICENSE-APPLE Source/WebCore/LICENSE-LGPL-2 Source/WebCore/LICENSE-LGPL-2.1 LICENSE.librice
%dir %{webkitdir}
%{webkitdir}/libWPE*.so.*
%{webkitdir}/librice-*.so.*
%{webkitdir}/wpe-webkit-2.0
%{_libexecdir}/cz-webkit
%{_datadir}/cz-webkit

%files devel
%doc README.md
%{_includedir}/cz-webkit
%{webkitdir}/libWPE*.so
%{webkitdir}/pkgconfig

%changelog
* @DATE@ Eduardo Hopperdietzel <ehopperdietzel@gmail.com> - @VERSION@-1
- Built from commit @COMMIT@.
