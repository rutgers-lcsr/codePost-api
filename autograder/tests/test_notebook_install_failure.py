# Copyright © 2026 Rutgers, the State University of New Jersey. All rights reserved except as defined by the Rutgers Non-Commercial License, included with this software.
"""
A notebook run whose package auto-install fails must say so in "error", so
the run and its stats event show the cause instead of the first log line.
"""
import json
import os
import re
import subprocess
import sys
import tempfile

from django.test import SimpleTestCase

from autograder.services.error_classifier import classify_error
from autograder.tests.test_templates import TEST_NONCE, _fill_notebook_python_template


def _run_notebook(packages):
    script = _fill_notebook_python_template([{"type": "code", "source": "x = 1", "idx": 0}], "")
    script = script.replace("packages_to_install = []", f"packages_to_install = {packages!r}", 1)
    with tempfile.TemporaryDirectory() as home:
        # No index: pip fails fast and offline instead of reaching PyPI.
        env = {**os.environ, "PIP_NO_INDEX": "1", "HOME": home, "PIP_CACHE_DIR": home}
        proc = subprocess.run([sys.executable, "-c", script], capture_output=True,
                              text=True, timeout=120, env=env)
    m = re.search(rf"<<<RESULTS_START_{TEST_NONCE}>>>\s*(.*?)\s*<<<RESULTS_END_{TEST_NONCE}>>>",
                  proc.stdout, re.DOTALL)
    assert m, proc.stdout + proc.stderr
    return json.loads(m.group(1))


class NotebookInstallFailureTests(SimpleTestCase):

    def test_failed_install_names_the_packages(self):
        result = _run_notebook(["codepost-no-such-pkg-a", "codepost-no-such-pkg-b"])
        self.assertFalse(result["success"])
        self.assertEqual(result["error"],
                         "Could not install package(s): codepost-no-such-pkg-a, codepost-no-such-pkg-b")
        self.assertEqual(classify_error(result["error"])[0], "missing_dependency")

    def test_no_install_needed_has_no_error(self):
        result = _run_notebook(["json"])  # importable, so nothing is installed
        self.assertTrue(result["success"])
        self.assertIsNone(result["error"])
