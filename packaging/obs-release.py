#!/usr/bin/env python3
"""
Sends the Cuarzo projects that changed to the Open Build Service (OBS), which builds them for
every distro of the OBS project (Fedora, Debian, Ubuntu, Arch...).

A project changed if the commit this repo pins (its submodule) isn't the one its OBS package was
last sent from (the cz-revision.txt file of the OBS package). For each one:

  - The version is VERSION (or meson.build's) + the commit count + the short hash + the number of
    this send (the OBS package's source revision it makes), e.g. 0.1.0+git29.44894ef.3: nothing has
    to be bumped by hand, and a project sent again from the same commit (--force) is newer, so
    package managers update it (e.g. to get a build against a dependency's new soname).
  - The source tarball is made from that commit (git archive). If packaging/<project>/source.sh exists, it's run
    in the sources first (e.g. to add dependencies: OBS builds have no network).
  - The packaging files in packaging/<project>/ are filled in: <project>.spec (Fedora,
    openSUSE), debian/ (Debian, Ubuntu: OBS's debtransform, see make_debian()) and PKGBUILD (Arch).
    Other files there are sent as they are (e.g. an Arch hook the PKGBUILD names).
  - Everything is committed to the OBS package (created if needed). OBS builds it, and rebuilds
    what depends on it.

Projects are handled in the order of packaging/packages (dependencies first).

Meta packages (e.g. cuarzo-desktop) have no submodule: just their packaging/<name>/ folder, which is
their source too. They change when that folder does (its tree in this repo's HEAD), and their version
is this repo's (meson.build) + the number of commits that changed the folder (+ the send number).

Usage: obs-release.py [--project home:cuarzo:testing] [--force a,b] [--only-forced] [--dry-run] [--out DIR]

  --only-forced  Sends only the --force projects, not the others that changed (e.g. to rebuild a
                 single package).

  --dry-run  Only says what would be sent, and writes the files to --out (packaging/out). Without
             osc credentials, every project counts as changed.
"""

import argparse
import datetime
import email.utils
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PACKAGING = ROOT / 'packaging'
REVISION_FILE = 'cz-revision.txt'
MAINTAINER = 'Eduardo Hopperdietzel <ehopperdietzel@gmail.com>'


def run(*args, cwd=None, check=True, capture=True):
    result = subprocess.run(args, cwd=cwd, check=check, text=True,
                            stdout=subprocess.PIPE if capture else None,
                            stderr=subprocess.PIPE if capture else None)
    return result.stdout.strip() if capture else ''


def packages():
    """The projects to package, in order (dependencies first)."""
    names = []
    for line in (PACKAGING / 'packages').read_text().splitlines():
        line = line.split('#', 1)[0].strip()
        if line:
            names.append(line)
    return names


def pinned_commit(name):
    """The commit this repo pins for subprojects/<name> (None: not a committed submodule)."""
    out = run('git', 'ls-tree', 'HEAD', f'subprojects/{name}', cwd=ROOT)
    return out.split()[2] if out else None


def is_meta(name):
    """A meta package: no submodule, only its packaging folder."""
    return not (ROOT / '.gitmodules').read_text().count(f'subprojects/{name}\n') and not (ROOT / 'subprojects' / name).exists()


def meta_tree(name):
    """The tree of packaging/<name> in HEAD (None: not committed)."""
    return run('git', 'rev-parse', '--verify', '--quiet', f'HEAD:packaging/{name}', cwd=ROOT, check=False) or None


def packaging_commits(name):
    """The commits of this repo that changed packaging/<name>."""
    return run('git', 'rev-list', '--count', 'HEAD', '--', f'packaging/{name}', cwd=ROOT)


def meta_version(name, tree):
    return f'{base_version(ROOT, "HEAD")}+git{packaging_commits(name)}.{tree[:7]}'


def checkout(name, commit):
    """The submodule at @commit, with its whole history (for the commit count)."""
    path = ROOT / 'subprojects' / name
    if not (path / '.git').exists():
        run('git', 'submodule', 'update', '--init', f'subprojects/{name}', cwd=ROOT, capture=False)
    if run('git', 'rev-parse', '--is-shallow-repository', cwd=path) == 'true':
        run('git', 'fetch', '--unshallow', cwd=path, capture=False)
    if run('git', 'cat-file', '-t', commit, cwd=path, check=False) != 'commit':
        run('git', 'fetch', 'origin', commit, cwd=path, capture=False)
    return path


def base_version(path, commit):
    """VERSION, else the version of meson.build's project(), at @commit."""
    version = run('git', 'show', f'{commit}:VERSION', cwd=path, check=False)
    if not version:
        meson = run('git', 'show', f'{commit}:meson.build', cwd=path, check=False)
        match = re.search(r"version\s*:\s*'([0-9][^']*)'", meson)
        version = match.group(1) if match else '0.0.0'
    return version.strip()


def version_of(path, commit):
    count = run('git', 'rev-list', '--count', commit, cwd=path)
    return f'{base_version(path, commit)}+git{count}.{commit[:7]}'


def fill(text, values):
    for key, value in values.items():
        text = text.replace(f'@{key}@', value)
    return text


def make_debian(src, out, name, version, commit):
    """
    Debian/Ubuntu through OBS's debtransform: a .dsc naming the tarball (DEBTRANSFORM-TAR) and the
    debian/ files as debian.<file> (debian/foo.install → debian.foo.install), put together into a
    source package by OBS.
    """
    control = (src / 'control').read_text()

    for file in src.iterdir():
        if file.is_file():
            target = out / f'debian.{file.name}'
            shutil.copy(file, target)
            if file.name == 'rules':
                target.chmod(0o755)

    # The binary packages, their architectures and the build dependencies, for the .dsc
    binaries = re.findall(r'^Package:\s*(\S+)', control, re.M)
    archs = set(re.findall(r'^Architecture:\s*(\S+)', control, re.M))
    architecture = 'all' if archs == {'all'} else 'any all' if 'all' in archs else 'any'
    build_depends = re.search(r'^Build-Depends:(.*(?:\n[ \t].*)*)', control, re.M)
    build_depends = ' '.join(build_depends.group(1).split()) if build_depends else ''

    date = email.utils.format_datetime(datetime.datetime.now(datetime.timezone.utc))
    (out / 'debian.changelog').write_text(
        f'{name} ({version}-1) unstable; urgency=medium\n\n'
        f'  * Built from commit {commit}.\n\n'
        f' -- {MAINTAINER}  {date}\n')

    (out / f'{name}.dsc').write_text(
        'Format: 1.0\n'
        f'Source: {name}\n'
        f'Binary: {", ".join(binaries)}\n'
        f'Architecture: {architecture}\n'
        f'Version: {version}-1\n'
        f'Maintainer: {MAINTAINER}\n'
        f'Build-Depends: {build_depends}\n'
        f'DEBTRANSFORM-TAR: {name}-{version}.tar.xz\n'
        # OBS appends its build counter to the version (like the RPM Release): packages rebuilt for
        # a changed dependency get a new version, otherwise apt sees different files under the same
        # name ("Hash Sum mismatch", "Unexpected size")
        'DEBTRANSFORM-RELEASE: 1\n')


def make_files(name, path, commit, version, out):
    """The files of the OBS package of @name, in @out."""
    src = PACKAGING / name
    values = {'VERSION': version, 'COMMIT': commit,
              'DATE': datetime.datetime.now(datetime.timezone.utc).strftime('%a %b %d %Y')}
    out.mkdir(parents=True, exist_ok=True)

    # The source, as of @commit, in <name>-<version>/
    tarball = out / f'{name}-{version}.tar.xz'
    with tempfile.TemporaryDirectory(dir=out.parent) as tmp:
        command, cwd = ['git', 'archive', f'--prefix={name}-{version}/', commit], path

        if (src / 'source.sh').exists():
            archive = subprocess.Popen(command, cwd=path, stdout=subprocess.PIPE)
            subprocess.run(['tar', '-x', '-C', tmp], stdin=archive.stdout, check=True)
            if archive.wait() != 0:
                sys.exit(f'git archive failed for {name}')
            subprocess.run(['bash', str(src / 'source.sh')], cwd=f'{tmp}/{name}-{version}', check=True)
            command, cwd = ['tar', '-c', '--owner=0', '--group=0', f'{name}-{version}'], tmp

        archive = subprocess.Popen(command, cwd=cwd, stdout=subprocess.PIPE)
        with open(tarball, 'wb') as f:
            subprocess.run(['xz', '-T0', '-6'], stdin=archive.stdout, stdout=f, check=True)
        if archive.wait() != 0:
            sys.exit(f'Packing the sources of {name} failed')

    if (src / f'{name}.spec').exists():
        (out / f'{name}.spec').write_text(fill((src / f'{name}.spec').read_text(), values))

    if (src / 'PKGBUILD').exists():
        (out / 'PKGBUILD').write_text(fill((src / 'PKGBUILD').read_text(), values))

    if (src / 'debian').is_dir():
        make_debian(src / 'debian', out, name, version, commit)

    # Other files, as they are (e.g. an Arch hook or install script the PKGBUILD names)
    for extra in src.iterdir():
        if extra.is_file() and extra.name not in (f'{name}.spec', 'PKGBUILD', 'source.sh'):
            shutil.copy2(extra, out / extra.name)

    (out / REVISION_FILE).write_text(commit + '\n')


def obs_send(project, name):
    """
    The number of this send of @name: the OBS package's source revision it makes (1 for a package not
    there yet, 0 without OBS, e.g. a dry run without credentials).
    """
    if not project or shutil.which('osc') is None:
        return 0
    result = subprocess.run(['osc', 'api', f'/source/{project}/{name}'],
                            text=True, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    if result.returncode != 0:
        return 1
    match = re.search(r'<directory[^>]*\brev="(\d+)"', result.stdout)
    return int(match.group(1)) + 1 if match else 1


def obs_revision(project, name):
    """The commit the OBS package was last sent from (None: not there yet, or osc can't tell)."""
    result = subprocess.run(['osc', 'cat', project, name, REVISION_FILE],
                            text=True, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    return result.stdout.strip() if result.returncode == 0 else None


def obs_commit(project, name, files, message):
    """Replaces the files of the OBS package (creating it if needed) and commits them."""
    if subprocess.run(['osc', 'meta', 'pkg', project, name], stdout=subprocess.DEVNULL,
                      stderr=subprocess.DEVNULL).returncode != 0:
        meta = (f'<package name="{name}" project="{project}">'
                f'<title>{name}</title><description>Cuarzo: {name}</description></package>')
        with tempfile.NamedTemporaryFile('w', suffix='.xml', delete=False) as f:
            f.write(meta)
        run('osc', 'meta', 'pkg', project, name, '-F', f.name, capture=False)
        os.unlink(f.name)

    with tempfile.TemporaryDirectory() as tmp:
        run('osc', 'checkout', '--output-dir', f'{tmp}/{name}', project, name, cwd=tmp, capture=False)
        wc = Path(tmp) / name

        for old in wc.iterdir():
            if old.is_file() and not old.name.startswith('.'):
                old.unlink()

        for new in files.iterdir():
            shutil.copy2(new, wc / new.name)

        run('osc', 'addremove', cwd=wc, capture=False)
        run('osc', 'commit', '-m', message, cwd=wc, capture=False)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--project', default=os.environ.get('OBS_PROJECT', ''))
    parser.add_argument('--force', default=os.environ.get('FORCE', ''),
                        help='projects sent even if unchanged (comma separated, or "all")')
    parser.add_argument('--only-forced', action='store_true', default=os.environ.get('SEND_CHANGED') == 'false',
                        help='send only the --force projects, not the others that changed')
    parser.add_argument('--dry-run', action='store_true', default=os.environ.get('DRY_RUN') == 'true')
    parser.add_argument('--out', default=str(PACKAGING / 'out'))
    args = parser.parse_args()

    if not args.project and not args.dry_run:
        sys.exit('No OBS project (--project or OBS_PROJECT)')

    forced = {p.strip() for p in args.force.split(',') if p.strip()}

    # A misspelled name would otherwise send nothing, silently
    if unknown := forced - set(packages()) - {'all'}:
        sys.exit('Unknown projects in --force: ' + ', '.join(sorted(unknown)))

    if args.only_forced and not forced:
        sys.exit('--only-forced without --force: nothing to send')
    have_osc = bool(args.project) and shutil.which('osc') is not None
    out_root = Path(args.out)

    if args.dry_run and out_root.exists():
        shutil.rmtree(out_root)

    sent, unchanged = [], []

    for name in packages():
        if args.only_forced and name not in forced and 'all' not in forced:
            continue

        meta = is_meta(name)
        commit = meta_tree(name) if meta else pinned_commit(name)

        # E.g. a submodule just added, or a meta package's folder, not committed yet
        if not commit:
            what = f'packaging/{name}' if meta else f'subprojects/{name}'
            if not args.dry_run:
                sys.exit(f'{what} is not committed')
            print(f'{name}: skipped ({what} is not committed yet)')
            continue

        released = obs_revision(args.project, name) if have_osc else None

        if released == commit and name not in forced and 'all' not in forced:
            print(f'{name}: unchanged ({commit[:7]})')
            unchanged.append(name)
            continue

        path = ROOT if meta else checkout(name, commit)
        # The number of this send last: a package sent again from the same commit (e.g. forced, to be
        # built against a dependency's new version) is newer, so package managers update it. OBS adds its
        # build counter to the RPM Release and the Debian version, but leaves Arch's pkgrel as is
        version = f'{meta_version(name, commit) if meta else version_of(path, commit)}.{obs_send(args.project, name)}'
        print(f'{name}: {released[:7] if released else "never sent"} → {commit[:7]} ({version})')

        with tempfile.TemporaryDirectory() as tmp:
            files = Path(tmp) / name
            make_files(name, path, commit, version, files)

            if args.dry_run:
                shutil.copytree(files, out_root / name)
            else:
                obs_commit(args.project, name, files, f'{name} {version} (commit {commit})')

        sent.append(f'{name} {version}')

    print()
    print(('Would send' if args.dry_run else 'Sent') + f' {len(sent)}: ' + (', '.join(sent) or 'nothing'))
    print(f'Unchanged {len(unchanged)}: ' + (', '.join(unchanged) or 'none'))

    if args.dry_run:
        print(f'Files written to {out_root}')

    # The workflow's summary
    if summary := os.environ.get('GITHUB_STEP_SUMMARY'):
        with open(summary, 'a') as f:
            f.write(('### Would send\n' if args.dry_run else '### Sent to OBS\n'))
            f.write(''.join(f'- {s}\n' for s in sent) or '- nothing\n')
            f.write('### Unchanged\n' + (''.join(f'- {u}\n' for u in unchanged) or '- none\n'))


if __name__ == '__main__':
    main()
