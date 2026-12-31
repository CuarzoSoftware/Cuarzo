# The Cuarzo Framework {#mainpage}

<div class="cz-hero">
<img class="cz-hero-logo" src="CuarzoLogo.png" alt=""/>
<div class="cz-hero-title">The Cuarzo Framework</div>
<div class="cz-hero-lead">C++ libraries for building Linux desktops: Wayland compositors, Wayland applications and the components of a desktop session (panels, docks, menus, lock screens). They share one core and one graphics stack, so they can be used together or on their own.</div>
<div class="cz-buttons">
<a class="cz-primary" href="building_page.html">Get started</a>
<a href="marco_tutorial_page.html">App tutorial</a>
<a href="tutorial_page.html">Compositor tutorial</a>
<a href="topics.html">Browse modules</a>
<a href="annotated.html">All classes</a>
</div>
</div>

## Modules

<div class="cz-module-grid">
<div class="cz-card cz-green"><div class="cz-card-title">@ref module_core</div><div class="cz-card-text">Event loop, objects and signals, input events, timers, animations and logging shared by every library.</div><span class="cz-pkg">cz-core</span></div>
<div class="cz-card cz-blue"><div class="cz-card-title">@ref module_ream</div><div class="cz-card-text">GPU buffer allocation, DMA-buf sharing between devices and a portable painter over OpenGL ES, Vulkan and raster.</div><span class="cz-pkg">cz-ream</span></div>
<div class="cz-card cz-purple"><div class="cz-card-title">@ref module_srm</div><div class="cz-card-text">DRM/KMS display output with multi-GPU support.</div><span class="cz-pkg">cz-srm</span></div>
<div class="cz-card cz-red"><div class="cz-card-title">@ref module_louvre</div><div class="cz-card-text">Library for building Wayland compositors.</div><span class="cz-pkg">cz-louvre</span></div>
<div class="cz-card cz-orange"><div class="cz-card-title">@ref module_kay</div><div class="cz-card-text">GPU-accelerated GUI toolkit: a scene of nodes laid out with Yoga and drawn with Skia or Ream.</div><span class="cz-pkg">cz-kay</span></div>
<div class="cz-card cz-pink"><div class="cz-card-title">@ref module_marco</div><div class="cz-card-text">Library for building Wayland applications with Kay.</div><span class="cz-pkg">cz-marco</span></div>
<div class="cz-card cz-teal"><div class="cz-card-title">@ref module_xdgkit</div><div class="cz-card-text">XDG specifications: icon themes, desktop entries, MIME types and the trash.</div><span class="cz-pkg">cz-xdgkit</span></div>
<div class="cz-card cz-brown"><div class="cz-card-title">@ref module_services</div><div class="cz-card-text">Clients of the system services a desktop needs: Wi-Fi, audio, battery, media players and notifications.</div><span class="cz-pkg">cz-services</span></div>
<div class="cz-card cz-gray"><div class="cz-card-title">@ref module_settings</div><div class="cz-card-text">The settings files of the desktop, written by System Settings and read by the compositor.</div><span class="cz-pkg">cz-settings</span></div>
<div class="cz-card cz-indigo"><div class="cz-card-title">@ref module_heaven</div><div class="cz-card-text">Global menus for Wayland sessions over D-Bus.</div><span class="cz-pkg">cz-heaven-*</span></div>
<div class="cz-card cz-lime"><div class="cz-card-title">@ref module_asset_broker</div><div class="cz-card-text">Icon and image loading shared between apps as DMA-bufs.</div><span class="cz-pkg">cz-asset-broker</span></div>
<div class="cz-card cz-slate"><div class="cz-card-title">@ref module_taskd</div><div class="cz-card-text">Background tasks of apps, run by the cz-taskd daemon even while the apps are closed.</div><span class="cz-pkg">cz-taskd</span></div>
</div>

## Using the libraries

Each library installs a pkg-config file and its headers under `<prefix>/include/CZ`. Headers
are included by their path, e.g. `#include <CZ/Louvre/LCompositor.h>`, and every class lives
in the `CZ` namespace.

With Meson:

```meson
cz_louvre_dep = dependency('cz-louvre')
executable('my-compositor', 'main.cpp', dependencies: cz_louvre_dep)
```

Or with pkg-config directly:

```bash
$ g++ -std=c++20 main.cpp $(pkg-config --cflags --libs cz-marco) -o my-app
```

See @ref building_page to build and install the framework, @ref marco_tutorial_page to learn
Marco and Kay by making an app, @ref tutorial_page to learn Louvre by making a desktop, and @ref environment_page for the
environment variables the libraries read. The shortcuts of the desktop are in @ref shortcuts_page. If something doesn't work, see @ref troubleshooting_page.
