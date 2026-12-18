#!/usr/bin/env python3
"""
Tells whether the builds of an OBS project can be released (see packaging/README.md): every build
finished and succeeded (or is disabled or excluded for that distro), and every repository is
published, so the packages released are those that were tested, all of them.

Prints each build that isn't, and exits with 1 if there's any.

Usage: obs-ready.py [--project home:cuarzo:testing] [--packages a,b] [--xml FILE]
  --project   The OBS project (default: $OBS_PROJECT).
  --packages  Only these packages (default: all of them).
  --xml       Read the build results from FILE instead of asking OBS (osc api /build/<project>/_result).
"""

import argparse
import os
import subprocess
import sys
import xml.etree.ElementTree as ET

# Build results that are final and fine to release
OK = { 'succeeded', 'disabled', 'excluded' }


def results(project: str, xml_file: str | None) -> ET.Element:
    if xml_file:
        return ET.parse(xml_file).getroot()

    out = subprocess.run(['osc', 'api', f'/build/{project}/_result'], check=True, capture_output=True, text=True).stdout
    return ET.fromstring(out)


def main() -> int:
    parser = argparse.ArgumentParser(description='Whether the builds of an OBS project can be released')
    parser.add_argument('--project', default=os.environ.get('OBS_PROJECT', ''))
    parser.add_argument('--packages', default='')
    parser.add_argument('--xml')
    args = parser.parse_args()

    if not args.project and not args.xml:
        sys.exit('No OBS project (--project or OBS_PROJECT)')

    wanted = { p.strip() for p in args.packages.split(',') if p.strip() }
    problems = []
    seen = set()

    for result in results(args.project, args.xml).iter('result'):
        where = f"{result.get('repository')}/{result.get('arch')}"

        # Still building or publishing, or about to (dirty: OBS has yet to check it again)
        if result.get('state') != 'published' or result.get('dirty') == 'true':
            problems.append(f'{where}: not published yet ({result.get("state")})')

        for status in result.iter('status'):
            package = status.get('package')
            seen.add(package)

            if wanted and package not in wanted:
                continue

            if status.get('code') not in OK:
                problems.append(f'{where}: {package} {status.get("code")}')

    for package in sorted(wanted - seen):
        problems.append(f'{package}: not in {args.project or args.xml}')

    if not seen:
        problems.append('No builds found')

    for p in problems:
        print(p)

    if problems:
        print(f"\nNot ready to release ({len(problems)} problem{'s' if len(problems) > 1 else ''})")
        return 1

    print('Ready to release: every build succeeded and every repository is published')
    return 0


if __name__ == '__main__':
    sys.exit(main())
