# Icon theme

Cuarzo's apps are designed around the [WhiteSur](https://github.com/vinceliuice/WhiteSur-icon-theme)
icon theme by Vince Liuice, in two variants: `WhiteSur-light` (the menu bar, Desk, notifications) and
`WhiteSur` (the rest, and icons `WhiteSur-light` lacks).

It's installed with Cuarzo, by [cz-icon-theme](https://github.com/CuarzoSoftware/IconTheme), which
packages WhiteSur at a tested upstream version:

- **[Prebuilt packages](PACKAGES.md)**: the `cz-icon-theme` package, installed by `cuarzo-desktop`.
  It's indexed automatically.
- **[Building from source](BUILD.md)**: installed and indexed along with the rest
  (`-Dwith_icon_theme=false` to skip it).

XDGKit's indexer builds the cache Cuarzo's apps use to find icons quickly. Packages run it whenever a
package installs or updates an icon theme; run it yourself after installing a theme by hand, e.g. a
newer WhiteSur from its repository (`sudo ./install.sh`), which takes precedence if it's installed in
`/usr/local/share/icons` or `~/.local/share/icons`.
