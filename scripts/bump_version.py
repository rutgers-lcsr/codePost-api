#!/usr/bin/env python3
# Copyright © 2026 Rutgers, the State University of New Jersey. All rights reserved except as defined by the Rutgers Non-Commercial License, included with this software.
"""Set the API version everywhere it is recorded and cut the changelog's Unreleased section.

Usage: scripts/bump_version.py VERSION [TITLE]

Edits pyproject.toml, SPECTACULAR_SETTINGS['VERSION'] in codepost/settings.py, info.version in
schema.yaml, and moves everything under "## [Unreleased]" in CHANGELOG.md into a new
"## [VERSION] — TITLE" section. Needs only the standard library, so it runs without Django.
Run by .github/workflows/release-branch.yml; core/tests/test_version.py checks the files agree.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SEMVER = re.compile(r'^\d+\.\d+\.\d+$')
UNRELEASED = '## [Unreleased]\n'

# file -> pattern whose 2nd group is the version
VERSION_FILES = {
    'pyproject.toml': re.compile(r'^(version = ")([^"]+)(")', re.M),
    'codepost/settings.py': re.compile(r"^(\s+'VERSION': ')([^']+)(')", re.M),
    'schema.yaml': re.compile(r'^(  version: )(\S+)()', re.M),
}


def read_versions(root: Path = ROOT) -> dict[str, str]:
    versions = {}
    for name, pattern in VERSION_FILES.items():
        matches = pattern.findall((root / name).read_text())
        if len(matches) != 1:
            raise ValueError(f'{name}: expected exactly one version line, found {len(matches)}')
        versions[name] = matches[0][1]
    return versions


def bump(version: str, title: str = '', root: Path = ROOT) -> None:
    if not SEMVER.match(version):
        raise ValueError(f'version must look like 1.2.3, got {version!r}')
    read_versions(root)  # every file must have exactly one version line before anything is written

    changelog_path = root / 'CHANGELOG.md'
    changelog = changelog_path.read_text()
    if changelog.count(UNRELEASED) != 1:
        raise ValueError('CHANGELOG.md: expected exactly one "## [Unreleased]" heading')
    if f'## [{version}]' in changelog:
        raise ValueError(f'CHANGELOG.md already has a [{version}] section')
    unreleased_body = changelog.split(UNRELEASED, 1)[1].split('\n## [', 1)[0]
    if not unreleased_body.strip():
        print(f'warning: CHANGELOG.md has nothing under [Unreleased]; [{version}] will be empty', file=sys.stderr)

    for name, pattern in VERSION_FILES.items():
        path = root / name
        path.write_text(pattern.sub(lambda m: f'{m.group(1)}{version}{m.group(3)}', path.read_text(), count=1))

    heading = f'## [{version}]' + (f' — {title}' if title else '')
    changelog_path.write_text(changelog.replace(UNRELEASED, f'{UNRELEASED}\n{heading}\n', 1))


if __name__ == '__main__':
    if len(sys.argv) not in (2, 3):
        sys.exit(__doc__)
    try:
        bump(sys.argv[1], sys.argv[2] if len(sys.argv) == 3 else '')
    except ValueError as e:
        sys.exit(f'error: {e}')
    print(f'Bumped to {sys.argv[1]}')
