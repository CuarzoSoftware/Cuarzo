<img style="position:relative;margin:0px;padding:0;top:68px" src="https://avatars.githubusercontent.com/u/29326763?s=200&v=4" width="84"/>

<h1 style="margin-top:0px;padding-top:0px">The Cuarzo Framework</h1>

<p align="left">
  <a href="https://github.com/CuarzoSoftware/Cuarzo/blob/main/LICENSE">
    <img src="https://img.shields.io/badge/license-LGPLv2.1-blue.svg" alt="Cuarzo is released under the LGPLv2.1 license." />
  </a>
  <a href="https://github.com/CuarzoSoftware/Cuarzo">
    <img src="https://img.shields.io/badge/version-0.1.0-brightgreen" alt="Current Cuarzo version." />
  </a>
</p>

Cuarzo is a collection of C++ libraries and tools for building Linux desktops and applications on Wayland: GPU rendering and display output, Wayland compositors, a GUI toolkit for apps, global menus, icon themes and more.

It also includes its own desktop environment, built entirely with them: the Crystals compositor, a global menu bar, a dock, a desktop with file windows, notifications, a lock screen, System Settings and apps like a mail client and a web browser.

This repository brings every project together as submodules, pinned to versions that are known to work with each other, so they can be built, packaged and released as one.

### Links

- 🌐 [Website](https://cuarzosoftware.github.io/CuarzoSoftware/)
- 📦 [Prebuilt packages](PACKAGES.md) (Fedora, Debian, Ubuntu, Raspberry Pi OS, Arch Linux)
- 🛠️ [Building from source](BUILD.md)
- 🎨 [Icon theme](ICONS.md)
- 🩺 [Troubleshooting](https://cuarzosoftware.github.io/Cuarzo/troubleshooting_page.html)
- 📖 [C++ API Documentation](https://cuarzosoftware.github.io/Cuarzo/)
- 🧩 [Modules](https://cuarzosoftware.github.io/Cuarzo/topics.html)
- 🧭 [Guides](https://cuarzosoftware.github.io/Cuarzo/pages.html)
- ⚙️ [Environment variables](https://cuarzosoftware.github.io/Cuarzo/environment_page.html)

### Projects

- 📚 [Skia](https://github.com/CuarzoSoftware/Skia) (library): Skia, built with Meson
- 📚 [Core](https://github.com/CuarzoSoftware/Core) (library): event loop, objects, signals and utilities shared by every project
- 📚 [Ream](https://github.com/CuarzoSoftware/Ream) (library): GPU buffers and rendering
- 📚 [SRM](https://github.com/CuarzoSoftware/SRM) (library): DRM/KMS display output
- 📚 [Louvre](https://github.com/CuarzoSoftware/Louvre) (library): Wayland compositors
- 📚 [XDGKit](https://github.com/CuarzoSoftware/XDGKit) (library): XDG icon themes, desktop entries and MIME types
- 📚 [Services](https://github.com/CuarzoSoftware/Services) (library): clients of the system services a desktop needs (Wi-Fi, audio, battery, media players, notifications)
- 📚 [AssetBroker](https://github.com/CuarzoSoftware/AssetBroker) (library and service): icons and images shared between apps
- 📚 [Kay](https://github.com/CuarzoSoftware/Kay) (library): GUI toolkit
- 📚 [WebKit](https://github.com/CuarzoSoftware/WebKit) (library): the web engine of Kay's web view, used by Mail and Voyager: WPE WebKit with some changes
- 📚 [Marco](https://github.com/CuarzoSoftware/Marco) (library): Wayland applications
- 📚 [Heaven](https://github.com/CuarzoSoftware/Heaven) (library): global menus
- 📚 [Taskd](https://github.com/CuarzoSoftware/Taskd) (library and daemon): background tasks of apps, run even while they're closed (e.g. Calendar's alerts)
- 🚀 [Crystals](https://github.com/CuarzoSoftware/Crystals) (Wayland compositor)
- 🚀 [Desk](https://github.com/CuarzoSoftware/Desk) (desktop background and icons)
- 🚀 [Shelf](https://github.com/CuarzoSoftware/Shelf) (dock)
- 🚀 [Firmament](https://github.com/CuarzoSoftware/Firmament) (global menu bar)
- 🚀 [Doorman](https://github.com/CuarzoSoftware/Doorman) (lock screen)
- 🚀 [Settings](https://github.com/CuarzoSoftware/Settings) (System Settings app)
- 🚀 [Gazette](https://github.com/CuarzoSoftware/Gazette) (notifications: banners and notification center)
- 🚀 [Text Input](https://github.com/CuarzoSoftware/TextInput) (the emoji picker for every app, and input methods)
- 🚀 [Launchpad](https://github.com/CuarzoSoftware/Launchpad) (app launcher: every app in pages, search and groups)
- 🚀 [Levels Pro](https://github.com/CuarzoSoftware/Levels-Pro) (digital audio workstation: audio and software instrument tracks, a mixer, CLAP plug-ins)
- 🚀 [Retina](https://github.com/CuarzoSoftware/Retina) (image and PDF viewer and editor: markup, crop, color adjustments, export)
- 🚀 [Calendar](https://github.com/CuarzoSoftware/Calendar) (calendars and events in day, week, month and year views, with alerts even while it's closed)
- 🚀 [Contacts](https://github.com/CuarzoSoftware/Contacts) (contacts, lists and smart lists, in sync with the Internet accounts over CardDAV)
- 🚀 [Reminders](https://github.com/CuarzoSoftware/Reminders) (what you have to do, in lists, with alerts even while it's closed, in sync with the Internet accounts over CalDAV)
- 🚀 [Mail](https://github.com/CuarzoSoftware/Mail) (the mail of the Internet accounts, over IMAP or POP: conversations, drafts, attachments, and new messages told even while it's closed; needs [WebKit built first](BUILD.md#webkit-for-mail-and-voyager))
- 🚀 [Voyager](https://github.com/CuarzoSoftware/Voyager) (web browser: tabs, bookmarks, downloads, site notifications and video calls; needs [WebKit built first](BUILD.md#webkit-for-mail-and-voyager))
- 🔌 [AudioBox](https://github.com/CuarzoSoftware/AudioBox) (CLAP extension for plug-in user interfaces made with Kay, and its plug-ins: Gain)
- 🚀 [xdg-desktop-portal-cz](https://github.com/CuarzoSoftware/xdg-desktop-portal-cz) (xdg-desktop-portal backend)
- 🚀 [QtCuarzo](https://github.com/CuarzoSoftware/QtCuarzo) (Qt platform theme)
- 🚀 [cz-appmenu](https://github.com/CuarzoSoftware/vala-panel-appmenu) (GTK module for the global menu bar, a fork of [vala-panel-appmenu](https://gitlab.com/vala-panel-project/vala-panel-appmenu))
