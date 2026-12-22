# Wi-Fi doesn't show up or doesn't work {#troubleshooting_wifi_page}

Cuarzo's Wi-Fi (the menu bar's Wi-Fi menu and the Wi-Fi page in System Settings) works through
[NetworkManager](https://networkmanager.dev), by way of @ref CZ::SVWiFi "SVWiFi". It's the
network service most desktop Linux installs already use, but some minimal installs use
something else to run Wi-Fi, such as iwd, systemd-networkd, wpa_supplicant or netctl. On those,
Cuarzo shows no Wi-Fi.

## 1. Check that NetworkManager is running and sees your Wi-Fi {#troubleshooting_wifi_check}

```bash
$ systemctl is-active NetworkManager
$ nmcli device status
```

The first command should print `active`, and `nmcli` should list a device of type `wifi`. If
both look right, skip to @ref troubleshooting_wifi_off "step 4".

## 2. Install NetworkManager {#troubleshooting_wifi_install}

The Wi-Fi support may be a separate package, so the commands below install it too.

Fedora:

```bash
$ sudo dnf install NetworkManager NetworkManager-wifi
```

Debian, Ubuntu and Raspberry Pi OS:

```bash
$ sudo apt install network-manager
```

Arch Linux:

```bash
$ sudo pacman -S networkmanager wpa_supplicant
```

## 3. Let NetworkManager run your Wi-Fi {#troubleshooting_wifi_enable}

Only one service should run your Wi-Fi. If something else runs it, stop that service and
enable NetworkManager:

```bash
# Only the ones you use. systemd-networkd may also run your wired network:
# NetworkManager takes that over too.
$ sudo systemctl disable --now iwd
$ sudo systemctl disable --now systemd-networkd
$ sudo systemctl disable --now wpa_supplicant@wlan0   # your Wi-Fi interface's name

$ sudo systemctl enable --now NetworkManager
```

Don't disable the plain `wpa_supplicant` service: NetworkManager uses it.

On **Arch Linux** this step is always needed: installing NetworkManager doesn't enable it.

On **Debian** and **Raspberry Pi OS**, NetworkManager leaves alone the interfaces listed in
`/etc/network/interfaces`. Remove or comment out your Wi-Fi interface's lines there (the
`wlan0` or `wlp…` ones), then restart NetworkManager:

```bash
$ sudo systemctl restart NetworkManager
```

On **Ubuntu Server**, netplan runs the network through systemd-networkd. Set
`renderer: NetworkManager` in your `/etc/netplan/*.yaml` file, then apply it:

```bash
$ sudo netplan apply
```

> [!NOTE]
> If you prefer iwd, keep it: NetworkManager can use it for Wi-Fi. Set `wifi.backend=iwd` in
> the `[device]` section of `/etc/NetworkManager/conf.d/wifi-backend.conf`, keep iwd's service
> enabled, and restart NetworkManager.

Then log out and back in to Cuarzo, or reboot.

## 4. Wi-Fi is turned off {#troubleshooting_wifi_off}

If NetworkManager sees the Wi-Fi device but no networks appear, Wi-Fi may be off in
NetworkManager or blocked by a switch or a key on the computer:

```bash
$ nmcli radio wifi on
$ rfkill list
$ rfkill unblock wifi
```

`rfkill list` shows `Hard blocked: yes` when a physical switch or key turned Wi-Fi off. Turn
that back on first.
