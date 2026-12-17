# Copyright © 2026 Rutgers, the State University of New Jersey. All rights reserved except as defined by the Rutgers Non-Commercial License, included with this software.
"""
The API version lives in pyproject.toml, SPECTACULAR_SETTINGS and schema.yaml. They must agree,
and scripts/bump_version.py (run by the release workflow) must update all of them together.
"""
import importlib.util
import shutil
import tempfile
from pathlib import Path

from django.conf import settings
from django.test import SimpleTestCase

ROOT = Path(__file__).resolve().parents[2]
_spec = importlib.util.spec_from_file_location('bump_version', ROOT / 'scripts' / 'bump_version.py')
assert _spec and _spec.loader
bump_version = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(bump_version)


class VersionConsistencyTests(SimpleTestCase):
    def test_version_files_agree(self):
        versions = bump_version.read_versions()
        self.assertEqual(len(set(versions.values())), 1, f"version files disagree: {versions}")
        self.assertEqual(settings.SPECTACULAR_SETTINGS['VERSION'], versions['pyproject.toml'])


class BumpVersionScriptTests(SimpleTestCase):
    def setUp(self):
        self.root = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.root)
        for name in (*bump_version.VERSION_FILES, 'CHANGELOG.md'):
            (self.root / name).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy(ROOT / name, self.root / name)
        changelog = (self.root / 'CHANGELOG.md').read_text().replace(
            '## [Unreleased]\n', '## [Unreleased]\n\n### Fixed\n\n- A pending fix.\n', 1)
        (self.root / 'CHANGELOG.md').write_text(changelog)

    def test_bump_sets_every_version_and_cuts_unreleased(self):
        bump_version.bump('99.1.2', 'Title', root=self.root)

        self.assertEqual(set(bump_version.read_versions(self.root).values()), {'99.1.2'})
        changelog = (self.root / 'CHANGELOG.md').read_text()
        self.assertIn('## [Unreleased]\n\n## [99.1.2] — Title\n\n### Fixed\n\n- A pending fix.\n', changelog)

    def test_bump_without_title(self):
        bump_version.bump('99.1.2', root=self.root)
        self.assertIn('## [Unreleased]\n\n## [99.1.2]\n\n### Fixed', (self.root / 'CHANGELOG.md').read_text())

    def test_bump_rejects_bad_or_repeated_versions(self):
        with self.assertRaises(ValueError):
            bump_version.bump('v1.2', root=self.root)
        bump_version.bump('99.1.2', root=self.root)
        with self.assertRaises(ValueError):
            bump_version.bump('99.1.2', root=self.root)
