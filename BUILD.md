# Building from source

This repository builds every Cuarzo project together, at versions that work with each other (each
project is a git submodule in `subprojects/`). To install Cuarzo without building it, see
[Prebuilt packages](PACKAGES.md).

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
    poppler-glib-devel cairo-devel libcurl-devel openssl-devel libxml2-devel libarchive-devel \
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
    libpoppler-glib-dev libcairo2-dev libcurl4-openssl-dev libssl-dev libxml2-dev libarchive-dev \
    libavcodec-dev libavformat-dev libavfilter-dev libavdevice-dev libavutil-dev \
    libswscale-dev libswresample-dev libffmpeg-nvenc-dev
```

On Ubuntu 26.04 and newer Debian releases, install `spirv-tools-dev` instead of `spirv-tools`. On
arm64 (e.g. a Raspberry Pi), leave out `libffmpeg-nvenc-dev` (NVIDIA encoding is x86_64 only).

Screen casting in xdg-desktop-portal-cz (PipeWire), cz-doorman-lock (PAM), PDF documents in Retina
(poppler-glib, cairo), cz-appmenu (GTK apps' menus in the bar: GTK 3, GTK 4) and screen recordings (cz-screenrecord: FFmpeg's libraries, NVIDIA encoding with
nv-codec-headers) are only built if their dependencies are found. Subprojects can be disabled
with their `with_*` options (see `meson_options.txt`), e.g. `-Dwith_qtcuarzo=false` to build without Qt.

## WebKit (for Mail and Voyager)

[Voyager](https://github.com/CuarzoSoftware/Voyager), the web browser, and [Mail](https://github.com/CuarzoSoftware/Mail),
which shows the messages with Kay's web view (`AKWebView`, in its own library: `cz-kay-webview`), need a [WPE WebKit with some changes](https://github.com/CuarzoSoftware/WebKit). Build it before the rest,
only once. It's done in a container (install `podman`), and takes about an hour, 20 GB of disk and 2 GB of memory for each job:

```bash
$ git submodule update --init subprojects/cz-webkit subprojects/cz-voyager   # Only if you cloned Cuarzo before it had them
$ subprojects/cz-webkit/cuarzo/build.sh   # JOBS=8 for fewer jobs
```

The container is Fedora 42's: on other distributions, see [WebKit's README](https://github.com/CuarzoSoftware/WebKit#without-the-container).
WebKit is used from `subprojects/cz-webkit/install`: keep it there, and run the script again if you move the repository.

**If you don't want them**, skip this and add `-Dwith_mail=false -Dwith_voyager=false -Dwith_webkit=false` to `meson setup`.
WebKit is needed if any of the three is enabled.

## Build and install

```bash
$ git clone --recurse-submodules https://github.com/CuarzoSoftware/Cuarzo.git
$ cd Cuarzo
# Build WebKit now (see above), or add -Dwith_mail=false -Dwith_voyager=false -Dwith_webkit=false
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

This also installs the [icon theme](ICONS.md) and indexes it (`-Dwith_icon_theme=false` to skip it).
Then log out and choose the **Cuarzo** session on the login screen.

Cuarzo's apps use the Inter font, and an emoji font for emojis in text:

```bash
$ sudo dnf install rsms-inter-fonts google-noto-color-emoji-fonts   # Fedora
$ sudo apt install fonts-inter fonts-noto-color-emoji                # Debian
```

## Update

```bash
$ git pull --recurse-submodules
$ cd builddir
$ meson compile -j $(nproc)
$ sudo meson install
$ sudo ldconfig
```

## Documentation

To generate the [C++ API Documentation](https://cuarzosoftware.github.io/Cuarzo/) locally (it
requires [Doxygen](https://www.doxygen.nl) and Graphviz):

```bash
$ meson compile -C builddir docs   # Output in builddir/docs/html
```

Or without a build directory: `doxygen/gen-docs.sh` (output in `docs/html`).

## Uninstall

```bash
$ cd builddir
$ sudo ninja uninstall
$ sudo rm -rf /usr/local/share/icons/WhiteSur /usr/local/share/icons/WhiteSur-light   # The icon theme
```
