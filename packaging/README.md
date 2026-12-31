# Packages

Distro packages of the Cuarzo projects, built by the [Open Build Service](https://build.opensuse.org)
(OBS): it builds them for every distro of the OBS project, in dependency order, and publishes a
signed repository for each one.

There are two OBS projects, owned by the `cuarzo` account:

| Project               | What it is                                                     | Builds |
| --------------------- | -------------------------------------------------------------- | ------ |
| `home:cuarzo:testing` | Where the sources are sent and built, to be tested             | Yes    |
| `home:cuarzo`         | What people install ([PACKAGES.md](../PACKAGES.md)): the tested builds, copied | No     |

Packages are never rebuilt for `home:cuarzo`: the binaries tested are the ones released.

## Releasing

1. Run the **Packages** workflow (Actions tab). It sends to `home:cuarzo:testing` the projects whose
   commit pinned here (their submodule, e.g. after a "Bump ..." commit) isn't the one their OBS
   package was last sent from. OBS builds them, and rebuilds what depends on them.

   - **force**: projects to send even if unchanged (`cz-kay,cz-desk`, or `all`).
   - **changed**: also send every other project with new commits (on by default). Off, only the
     **force** projects are sent, e.g. to rebuild a single package.
   - **dry_run**: only lists what would be sent, and attaches the generated files to the run.

2. Wait until every build succeeded and the repositories are published:

   ```
   osc results home:cuarzo:testing
   ```

3. Test the packages from the testing repository, e.g. on Fedora:

   ```
   sudo dnf config-manager addrepo --from-repofile=https://download.opensuse.org/repositories/home:/cuarzo:/testing/Fedora_45/home:cuarzo:testing.repo
   sudo dnf upgrade --refresh
   ```

4. Release them: their binaries (and sources) are copied to `home:cuarzo`, which publishes them.
   Run the **Release** workflow (Actions tab), or locally:

   ```
   packaging/obs-ready.py --project home:cuarzo:testing && osc release home:cuarzo:testing
   ```

   `obs-ready.py` makes sure every build succeeded and every repository is published: otherwise an
   incomplete set would be copied. The workflow runs it first (unless **skip_checks**).

   - **packages**: only these (comma separated). Better left empty: they depend on each other's
     exact versions.

Versions are never bumped by hand: each package is `VERSION` + commit count + short hash + send
number, e.g. `0.1.0+git29.44894ef.3`.

The number of the send comes last (the OBS package's source revision it makes), e.g.
`0.1.0+git29.44894ef.3`: a package sent again from the same commit is newer, so package managers
update it. OBS adds its build counter to the RPM Release and the Debian version, but not to Arch's
`pkgrel`: there a package OBS rebuilt by itself (e.g. for a library's new soname) keeps its version,
and pacman doesn't update it. Send it again with **force**.

Locally: `packaging/obs-release.py --dry-run` writes the files to `packaging/out/`.

## Layout

- `packages`: the projects sent, dependencies first, then the meta packages.
- Meta packages (`cuarzo-desktop`: installs the whole desktop) have no submodule: their
  `packaging/<name>/` folder is all there is. They're sent when that folder changes, versioned
  with this repo's version + the number of commits that changed it.
- `obs-release.py`: finds what changed, makes the source tarball and fills in the files below.
- `obs-ready.py`: whether the testing project's builds can be released (see Releasing).
- `<project>/`, per project (`@VERSION@`, `@COMMIT@` and `@DATE@` are filled in):
  - `<project>.spec`: Fedora and openSUSE.
  - `debian/`: Debian and Ubuntu (`control`, `rules`, `*.install`...; the changelog is generated).
    Sent as `debian.*` files with a `.dsc`, put together by OBS (debtransform).
  - `PKGBUILD`: Arch.
  - `source.sh` (only if needed): run in the sources before packing them, to add what a build without network
    can't download (cz-webkit: librice and its Rust crates).
  - `_constraints` (only if needed): the machines OBS may build it on (cz-webkit: enough memory and disk).

The tests of the projects aren't run while building the packages, in any distro: Debian's tools would do
it by themselves, so each `debian/rules` turns it off (`override_dh_auto_test:`).

Libraries are split the way each distro expects: `cz-foo` + `cz-foo-devel` (Fedora),
`libcz-foo<soname>` + `libcz-foo-dev` (Debian), a single `cz-foo` (Arch). The builds use
`--wrap-mode=nofallback`: dependencies come from the distro (or earlier Cuarzo packages), never
from meson subprojects.

## One-time setup

Done once, with [osc](https://github.com/openSUSE/osc) (`sudo dnf install osc`) logged in as
`cuarzo` (`osc ls home:cuarzo` asks for the password the first time). Each XML below is saved to a
file and sent with `osc meta prj <project> -F <file>`; it can also be edited in place with
`osc meta prj -e <project>`, or in the project's **Repositories** tab.

1. Create the account on [build.opensuse.org](https://build.opensuse.org): its home project is
   `home:cuarzo`.

2. `home:cuarzo`, the public project: the distros, with building disabled (it only publishes what
   is released into it):

   ```xml
   <project name="home:cuarzo">
     <title>Cuarzo</title>
     <description>Cuarzo desktop packages</description>
     <person userid="cuarzo" role="maintainer"/>
     <build><disable/></build>
     <repository name="Fedora_45">
       <path project="Fedora:45" repository="update"/>
       <arch>x86_64</arch>
       <arch>aarch64</arch>
     </repository>
     <repository name="Debian_13">
       <path project="Debian:13" repository="security"/>
       <path project="Debian:13" repository="update"/>
       <arch>x86_64</arch>
       <arch>aarch64</arch>
     </repository>
     <repository name="xUbuntu_26.04">
       <path project="Ubuntu:26.04" repository="universe-update"/>
       <path project="Ubuntu:26.04" repository="update"/>
       <path project="Ubuntu:26.04" repository="universe"/>
       <arch>x86_64</arch>
       <arch>aarch64</arch>
     </repository>
     <repository name="Arch">
       <path project="Arch:Extra" repository="standard"/>
       <arch>x86_64</arch>
     </repository>
   </project>
   ```

3. `home:cuarzo:testing`, where everything is built (sending its meta creates it): the same
   repositories, each released by hand to the public project's of the same name:

   ```xml
   <project name="home:cuarzo:testing">
     <title>Cuarzo (testing)</title>
     <description>Cuarzo packages being tested before they are released to home:cuarzo</description>
     <person userid="cuarzo" role="maintainer"/>
     <repository name="Fedora_45">
       <releasetarget project="home:cuarzo" repository="Fedora_45" trigger="manual"/>
       <path project="Fedora:45" repository="update"/>
       <arch>x86_64</arch>
       <arch>aarch64</arch>
     </repository>
     <repository name="Debian_13">
       <releasetarget project="home:cuarzo" repository="Debian_13" trigger="manual"/>
       <path project="Debian:13" repository="security"/>
       <path project="Debian:13" repository="update"/>
       <arch>x86_64</arch>
       <arch>aarch64</arch>
     </repository>
     <repository name="xUbuntu_26.04">
       <releasetarget project="home:cuarzo" repository="xUbuntu_26.04" trigger="manual"/>
       <path project="Ubuntu:26.04" repository="universe-update"/>
       <path project="Ubuntu:26.04" repository="update"/>
       <path project="Ubuntu:26.04" repository="universe"/>
       <arch>x86_64</arch>
       <arch>aarch64</arch>
     </repository>
     <repository name="Arch">
       <releasetarget project="home:cuarzo" repository="Arch" trigger="manual"/>
       <path project="Arch:Extra" repository="standard"/>
       <arch>x86_64</arch>
     </repository>
   </project>
   ```

   The packages are built against each distro's updates (`update`, plus `security` on Debian and
   `universe-update` on Ubuntu, which also needs `universe` listed: OBS doesn't find it through
   `universe-update`), the libraries users have: cz-qtcuarzo uses Qt's private API, so it only
   installs with the Qt minor version it was built against. Built against the release alone, it
   required Fedora 45's Qt 6.11 while its updates had Qt 6.12, and wasn't rebuilt when they changed.
   Now OBS rebuilds it when an update changes Qt, but `home:cuarzo` only gets it when it's released:
   release after a Qt update.

   Debian 12 is too old: cz-ream needs gbm >= 23.2.1 (Mesa 23.2), Debian 12 has Mesa 22.3.

   `aarch64` is also for the Raspberry Pi 5: Raspberry Pi OS (Trixie, 64-bit) is Debian 13 plus
   Raspberry Pi's own repo, so it installs the `Debian_13` packages. `Arch:Extra` is x86_64 only.

   Ubuntu 24.04 is too old: its PipeWire (1.0) headers don't compile as C++ (cz-portal), and its
   Qt 6.4 lacks what cz-qtcuarzo uses.

   A distro is added to both projects, with the same repository name.

4. The testing project's **Project Config** (`osc meta prjconf home:cuarzo:testing -e`): which
   package OBS picks where several provide the same dependency ("have choice for ..."). Only there:
   the public project builds nothing.

   ```
   Prefer: libjpeg-dev libunwind-dev libavcodec62 libavformat62 libavfilter11 libavcodec61 libavformat61 libavfilter10 libsdl2-2.0-0 openssl-devel
   ```

   (Debian and Ubuntu: `libjpeg-dev` is a real package and is also provided by
   `libjpeg62-turbo-dev`/`libjpeg-turbo8-dev`. FFmpeg's libraries come plain and as `-extra`, with
   more codecs: the plain ones, Ubuntu 26.04's (62, 11) and Debian 13's (61, 10). Debian 13's
   libavdevice needs SDL2, also provided by `libsdl2-compat-shim` (SDL2 on SDL3): the real one. Names
   a distro doesn't have are ignored.) Add other names to the same line if OBS reports more choices. Fedora's
   choices are settled in the specs themselves (e.g. `openssl-devel` in cz-retina's).

5. Both projects must sign with the same key, or the released packages would be signed with a key
   users' repositories don't trust. The testing project has none of its own, so it uses its parent's:

   ```
   osc signkey home:cuarzo
   osc signkey home:cuarzo:testing   # The same key
   ```

   If `home:cuarzo` has none yet: `osc signkey --create home:cuarzo`.

6. In this GitHub repo (Settings > Secrets and variables > Actions): the `OBS_PROJECT` variable
   (`home:cuarzo:testing`) and the `OBS_USER` (`cuarzo`) and `OBS_PASSWORD` secrets.

7. The first **Packages** run sends every project (none is in the new project yet; otherwise
   **force** `all`).

Users then add the repository of their distro ([PACKAGES.md](../PACKAGES.md)), e.g.
`https://download.opensuse.org/repositories/home:/cuarzo/Fedora_45/`. Testers add the testing
project's, e.g. `https://download.opensuse.org/repositories/home:/cuarzo:/testing/Fedora_45/`.
