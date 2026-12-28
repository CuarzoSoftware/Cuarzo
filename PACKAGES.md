# Prebuilt packages

Cuarzo is packaged for Fedora, Debian, Ubuntu and Arch Linux, built by the
[Open Build Service](https://build.opensuse.org/project/show/home:cuarzo). Add the
repository of your distribution, then install `cuarzo-desktop`, which installs the whole desktop:
the compositor, the menu bar, the dock, the desktop, the app launcher, notifications, the lock
screen, Settings, Retina (pictures and PDFs), Calendar, Contacts, Reminders, Mail, Voyager (web browser), the portals, the [icon theme](ICONS.md) and
the fonts (Inter, Noto Color Emoji).

| Distribution                                   | Repository      | Architectures   |
| ---------------------------------------------- | --------------- | --------------- |
| Fedora 45                                       | `Fedora_45`     | x86_64, aarch64 |
| Debian 13 (trixie)                              | `Debian_13`     | x86_64, aarch64 |
| Raspberry Pi OS 64-bit (trixie), Raspberry Pi 5 | `Debian_13`     | aarch64         |
| Ubuntu 26.04                                    | `xUbuntu_26.04` | x86_64, aarch64 |
| Arch Linux                                      | `Arch`          | x86_64          |

Then log out and choose the **Cuarzo** session on the login screen.

The packages are updated with every Cuarzo release, and your package manager updates them like any
other package. Each release is first built and tested in a separate testing repository
([home:cuarzo:testing](https://build.opensuse.org/project/show/home:cuarzo:testing)): the packages
you install are those exact builds, copied once they've been tested.

## Fedora

```bash
$ sudo dnf config-manager addrepo --from-repofile=https://download.opensuse.org/repositories/home:/cuarzo/Fedora_45/home:cuarzo.repo
$ sudo dnf install cuarzo-desktop
```

## Debian, Raspberry Pi OS

```bash
$ curl -fsSL https://download.opensuse.org/repositories/home:/cuarzo/Debian_13/Release.key | sudo gpg --dearmor -o /etc/apt/keyrings/cuarzo.gpg
$ echo 'deb [signed-by=/etc/apt/keyrings/cuarzo.gpg] https://download.opensuse.org/repositories/home:/cuarzo/Debian_13/ /' | sudo tee /etc/apt/sources.list.d/cuarzo.list
$ sudo apt update
$ sudo apt install cuarzo-desktop
```

## Ubuntu

```bash
$ curl -fsSL https://download.opensuse.org/repositories/home:/cuarzo/xUbuntu_26.04/Release.key | sudo gpg --dearmor -o /etc/apt/keyrings/cuarzo.gpg
$ echo 'deb [signed-by=/etc/apt/keyrings/cuarzo.gpg] https://download.opensuse.org/repositories/home:/cuarzo/xUbuntu_26.04/ /' | sudo tee /etc/apt/sources.list.d/cuarzo.list
$ sudo apt update
$ sudo apt install cuarzo-desktop
```

## Arch Linux

Import the repository's signing key, add the repository to `/etc/pacman.conf`, then install:

```bash
$ key=$(curl -fsSL https://download.opensuse.org/repositories/home:/cuarzo/Arch/x86_64/home_cuarzo_Arch.key)
$ fingerprint=$(gpg --quiet --with-colons --import-options show-only --import --fingerprint <<< "$key" | awk -F: '$1 == "fpr" { print $10 }')
$ sudo pacman-key --init
$ sudo pacman-key --add - <<< "$key"
$ sudo pacman-key --lsign-key "$fingerprint"
$ printf '\n[home_cuarzo_Arch]\nServer = https://download.opensuse.org/repositories/home:/cuarzo/Arch/$arch\n' | sudo tee -a /etc/pacman.conf
$ sudo pacman -Sy cuarzo-desktop
```

## Apps

Not part of `cuarzo-desktop`, installed on their own (same repository):

| Package         | What it is                                                                     |
| --------------- | ------------------------------------------------------------------------------ |
| `cz-levels-pro` | Levels Pro, a digital audio workstation (recommends `cz-audiobox`)             |
| `cz-audiobox`   | The AudioBox CLAP plug-ins (ABGain, ABEQ, ABComp, ABSat, ABVerb, ABLimit, ABDelay, ABPiano, ABSampledPiano, ABDrums, ABSynth) |

```bash
$ sudo dnf install cz-levels-pro   # Fedora (apt on Debian and Ubuntu, pacman -S on Arch)
```

On Debian and Ubuntu the AudioBox kay-ui extension's header is `libcz-audiobox-dev`, on Fedora
`cz-audiobox-devel`.

## For developers

Each library also has a development package with its headers and pkg-config file:
`cz-<name>-devel` on Fedora (e.g. `cz-kay-devel`), `libcz-<name>-dev` on Debian and Ubuntu (e.g.
`libcz-kay-dev`). On Arch they're part of the library's package.

Kay's web view (`AKWebView`) has its own: `cz-kay-webview-devel`, or `libcz-kay-webview-dev`. It uses the WebKit of `cz-webkit`, which is in a folder of
its own to not clash with the distribution's: add the `cz-webkit/pkgconfig` folder of the system's libraries to `PKG_CONFIG_PATH`,
e.g. `/usr/lib64/cz-webkit/pkgconfig` on Fedora.

## Uninstall

```bash
$ sudo dnf remove cuarzo-desktop && sudo dnf autoremove   # Fedora
$ sudo apt purge cuarzo-desktop && sudo apt autoremove    # Debian, Ubuntu
$ sudo pacman -Rns cuarzo-desktop                         # Arch
```

To build Cuarzo yourself instead, see [Building from source](BUILD.md).
