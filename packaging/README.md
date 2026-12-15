# Packages

Distro packages of the Cuarzo projects, built by the [Open Build Service](https://build.opensuse.org)
(OBS): it builds them for every distro of the OBS project, in dependency order, and publishes a
signed repository for each one.

## Releasing

Run the **Packages** workflow (Actions tab). It sends to OBS the projects whose commit pinned here
(their submodule, e.g. after a "Bump ..." commit) isn't the one their OBS package was last sent
from. OBS builds them, and rebuilds what depends on them.

- **force**: projects to send even if unchanged (`cz-kay,cz-desk`, or `all`).
- **dry_run**: only lists what would be sent, and attaches the generated files to the run.

Versions are never bumped by hand: each package is `VERSION` + commit count + short hash, e.g.
`0.1.0+git29.44894ef`.

Locally: `packaging/obs-release.py --dry-run` writes the files to `packaging/out/`.

## Layout

- `packages`: the projects sent, dependencies first, then the meta packages.
- Meta packages (`cuarzo-desktop`: installs the whole desktop) have no submodule: their
  `packaging/<name>/` folder is all there is. They're sent when that folder changes, versioned
  with this repo's version + the number of commits that changed it.
- `obs-release.py`: finds what changed, makes the source tarball and fills in the files below.
- `<project>/`, per project (`@VERSION@`, `@COMMIT@` and `@DATE@` are filled in):
  - `<project>.spec`: Fedora and openSUSE.
  - `debian/`: Debian and Ubuntu (`control`, `rules`, `*.install`...; the changelog is generated).
    Sent as `debian.*` files with a `.dsc`, put together by OBS (debtransform).
  - `PKGBUILD`: Arch.

Libraries are split the way each distro expects: `cz-foo` + `cz-foo-devel` (Fedora),
`libcz-foo<soname>` + `libcz-foo-dev` (Debian), a single `cz-foo` (Arch). The builds use
`--wrap-mode=nofallback`: dependencies come from the distro (or earlier Cuarzo packages), never
from meson subprojects.

## One-time setup

1. Create an account on [build.opensuse.org](https://build.opensuse.org). Its home project
   (`home:<user>`) can hold a subproject for Cuarzo, e.g. `home:<user>:cuarzo`.
2. Add the distros to build for (the project's **Repositories** tab, or `osc meta prj -e`), e.g.:

   ```xml
   <repository name="Fedora_42">
     <path project="Fedora:42" repository="standard"/>
     <arch>x86_64</arch>
     <arch>aarch64</arch>
   </repository>
   <repository name="Fedora_43">
     <path project="Fedora:43" repository="standard"/>
     <arch>x86_64</arch>
     <arch>aarch64</arch>
   </repository>
   <repository name="Fedora_44">
     <path project="Fedora:44" repository="standard"/>
     <arch>x86_64</arch>
     <arch>aarch64</arch>
   </repository>
   <repository name="Fedora_45">
     <path project="Fedora:45" repository="standard"/>
     <arch>x86_64</arch>
     <arch>aarch64</arch>
   </repository>
   <repository name="Debian_13">
     <path project="Debian:13" repository="standard"/>
     <arch>x86_64</arch>
     <arch>aarch64</arch>
   </repository>
   <repository name="xUbuntu_26.04">
     <path project="Ubuntu:26.04" repository="universe"/>
     <arch>x86_64</arch>
     <arch>aarch64</arch>
   </repository>
   <repository name="Arch">
     <path project="Arch:Extra" repository="standard"/>
     <arch>x86_64</arch>
   </repository>
   ```

   Debian 12 is too old: cz-ream needs gbm >= 23.2.1 (Mesa 23.2), Debian 12 has Mesa 22.3.

   `aarch64` is also for the Raspberry Pi 5: Raspberry Pi OS (Trixie, 64-bit) is Debian 13 plus
   Raspberry Pi's own repo, so it installs the `Debian_13` packages. `Arch:Extra` is x86_64 only.

   Ubuntu 24.04 is too old: its PipeWire (1.0) headers don't compile as C++ (cz-portal), and its
   Qt 6.4 lacks what cz-qtcuarzo uses.

   In the project's **Project Config** tab (`osc meta prjconf -e`), tell OBS which package to pick
   where several provide the same dependency ("have choice for ..."):

   ```
   Prefer: libjpeg-dev libavcodec62 libavformat62 libavfilter11 libavcodec61 libavformat61 libavfilter10 libsdl2-2.0-0
   ```

   (Debian and Ubuntu: `libjpeg-dev` is a real package and is also provided by
   `libjpeg62-turbo-dev`/`libjpeg-turbo8-dev`. FFmpeg's libraries come plain and as `-extra`, with
   more codecs: the plain ones, Ubuntu 26.04's (62, 11) and Debian 13's (61, 10). Debian 13's
   libavdevice needs SDL2, also provided by `libsdl2-compat-shim` (SDL2 on SDL3): the real one. Names
   a distro doesn't have are ignored.) Add other names to the same line if OBS reports more choices. Fedora's
   choices are settled in the specs themselves (e.g. `openssl-devel` in cz-retina's).

3. In this GitHub repo (Settings > Secrets and variables > Actions): the `OBS_PROJECT` variable
   (e.g. `home:<user>:cuarzo`) and the `OBS_USER` and `OBS_PASSWORD` secrets.

Users then add the repository of their distro, shown on each package's OBS page (**Download
package**), e.g. `https://download.opensuse.org/repositories/home:/<user>:/cuarzo/Fedora_42/`.
