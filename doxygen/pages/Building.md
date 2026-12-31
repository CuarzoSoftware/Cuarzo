# Building Cuarzo {#building_page}

The [Cuarzo repository](https://github.com/CuarzoSoftware/Cuarzo) builds every library and
application of the framework together, with versions known to work with each other. The
libraries are Meson subprojects in `subprojects/`.

## Dependencies

### Fedora

```bash
$ sudo dnf install git meson ninja-build gcc gcc-c++ pkgconf-pkg-config cmake glslc \
    boost-devel libglvnd-devel mesa-libgbm-devel libdrm-devel vulkan-loader-devel \
    wayland-devel wayland-protocols-devel libinput-devel libseat-devel systemd-devel \
    libxkbcommon-devel libXcursor-devel libdisplay-info-devel \
    harfbuzz-devel libicu-devel fontconfig-devel freetype-devel zlib-ng-compat-devel \
    libpng-devel libwebp-devel libjpeg-turbo-devel libepoxy-devel spirv-tools-devel expat-devel \
    pipewire-devel qt6-qtbase-devel qt6-qtbase-private-devel pam-devel \
    gtk3-devel gtk4-devel \
    poppler-glib-devel cairo-devel libcurl-devel libxml2-devel libarchive-devel \
    libavcodec-free-devel libavformat-free-devel libavfilter-free-devel libavdevice-free-devel \
    libavutil-free-devel libswscale-free-devel libswresample-free-devel nv-codec-headers
```

With RPM Fusion's FFmpeg, install `ffmpeg-devel` instead of the `-free-devel` libraries.

### Debian (trixie)

```bash
$ sudo apt install git meson ninja-build build-essential pkgconf cmake glslc \
    libboost-dev libboost-container-dev libegl-dev libgl-dev libgles-dev libgbm-dev libdrm-dev libvulkan-dev \
    libwayland-dev wayland-protocols libinput-dev libseat-dev libudev-dev libsystemd-dev \
    libxkbcommon-dev libxcursor-dev libdisplay-info-dev \
    libharfbuzz-dev libicu-dev libfontconfig-dev libfreetype-dev zlib1g-dev \
    libpng-dev libwebp-dev libjpeg-dev libepoxy-dev spirv-tools libexpat1-dev \
    libpipewire-0.3-dev qt6-base-dev qt6-base-private-dev qmake6 libpam0g-dev \
    libgtk-3-dev libgtk-4-dev \
    libpoppler-glib-dev libcairo2-dev libcurl4-openssl-dev libxml2-dev libarchive-dev \
    libavcodec-dev libavformat-dev libavfilter-dev libavdevice-dev libavutil-dev \
    libswscale-dev libswresample-dev libffmpeg-nvenc-dev
```

On Ubuntu 26.04 and newer Debian releases, install `spirv-tools-dev` instead of `spirv-tools`. On
arm64 (e.g. a Raspberry Pi), leave out `libffmpeg-nvenc-dev` (NVIDIA encoding is x86_64 only).

Screen casting in xdg-desktop-portal-cz (PipeWire), cz-doorman-lock (PAM), PDF documents in Retina
(poppler-glib, cairo), cz-appmenu (GTK apps' menus in the bar: GTK 3, GTK 4) and screen recordings (cz-screenrecord: FFmpeg's libraries, NVIDIA encoding with
nv-codec-headers) are only built if their dependencies are found. Subprojects can be disabled
with their `with_*` options (see `meson_options.txt`), e.g. `-Dwith_qtcuarzo=false` to build without Qt.

## Build and install

```bash
$ git clone --recurse-submodules https://github.com/CuarzoSoftware/Cuarzo.git
$ cd Cuarzo
$ meson setup builddir -Dbuildtype=release --wrap-mode=forcefallback
$ cd builddir
$ meson compile -j $(nproc)
$ sudo meson install
$ sudo ldconfig
```

`ldconfig` lets programs find the libraries just installed in `/usr/local` (Meson doesn't run it),
also those started without your shell's environment, like the cz-taskd service. Fedora doesn't
look in `/usr/local/lib64` by default: add it once, before `ldconfig`:

```bash
$ echo /usr/local/lib64 | sudo tee /etc/ld.so.conf.d/usr-local.conf
```

Subprojects can be left out with their `with_*` options (see `meson_options.txt`), e.g.
`-Dwith_qtcuarzo=false`. Enabling a library also enables the libraries it depends on.

## This documentation

The documentation is generated with [Doxygen](https://www.doxygen.nl) (and Graphviz for the
diagrams) from the headers of every library:

```bash
$ meson compile -C builddir docs   # Output in builddir/docs/html
```

or, without a build directory:

```bash
$ doxygen/gen-docs.sh              # Output in docs/html
```
