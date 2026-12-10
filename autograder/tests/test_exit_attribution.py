# Copyright © 2026 Rutgers, the State University of New Jersey. All rights reserved except as defined by the Rutgers Non-Commercial License, included with this software.
"""
Stats events must say whether a non-zero exit came from student code
(sys.exit / argparse) or from outside it, and keep the stderr tail.

The real Python template runs in a subprocess; its stderr and exit code are
then replayed through a mocked container into PythonExecutor.
"""
import subprocess
import sys
from unittest import mock

from django.test import SimpleTestCase

from autograder.services.error_classifier import classify_error
from autograder.services.executors.base import ExecutionResult, Executor
from autograder.services.executors.mock_file import MockFile
from autograder.services.executors.python import PythonExecutor
from autograder.tests.test_templates import _fill_python_template

ARGPARSE_SCRIPT = (
    "import argparse\n"
    "p = argparse.ArgumentParser()\n"
    "p.add_argument('--train-features', required=True)\n"
    "p.parse_args()\n"
)


def _run_template(student_code: str):
    """Run the filled template as the container would; return (exit code, stdout, stderr)."""
    proc = subprocess.run([sys.executable, "-c", _fill_python_template(student_code, "")],
                          capture_output=True, text=True, timeout=60)
    return proc.returncode, proc.stdout, proc.stderr


def _execute_with(exit_code: int, out: str, err: str) -> ExecutionResult:
    container = mock.Mock()
    container.wait.return_value = {"StatusCode": exit_code}
    container.logs.side_effect = lambda stdout=False, stderr=False: (out if stdout else err).encode()
    container.status = "exited"
    container.attrs = {"State": {"OOMKilled": False, "ExitCode": exit_code}}
    client = mock.Mock()
    client.containers.create.return_value = container
    mf = MockFile(data="x = 1\n", name="run_submission.py", extension=".py")
    mf.get_course = lambda: None  # type: ignore[attr-defined]
    with mock.patch.object(Executor, "_get_docker_client", return_value=client), \
            mock.patch.object(Executor, "_ensure_image", return_value=True):
        return PythonExecutor(mf).execute()


class ExitAttributionTests(SimpleTestCase):

    def test_argparse_exit_is_attributed_to_student_code(self):
        code, out, err = _run_template(ARGPARSE_SCRIPT)
        self.assertEqual(code, 2)
        self.assertIn("[CODEPOST_TEMPLATE][EXIT]", err)

        result = _execute_with(code, out, err)
        self.assertFalse(result.success)
        self.assertEqual(result.err, "Non-zero exit code: 2")  # student-facing text unchanged
        self.assertEqual(result.stats_error_text, "Student code exited with code 2")
        self.assertNotIn("[CODEPOST_TEMPLATE]", result.stderr)
        detail = result.stats_error_detail or ""
        self.assertIn("the following arguments are required: --train-features", detail)
        self.assertEqual(classify_error(result.stats_error_text),
                         ("runtime_error", "Student code exited with code 2"))

    def test_exit_outside_student_code_is_labelled(self):
        # Student code finished; the process still exited 2 (e.g. runner/pre-script).
        code, out, err = _run_template("x = 1\n")
        self.assertEqual(code, 0)
        self.assertNotIn("[CODEPOST_TEMPLATE][EXIT]", err)

        result = _execute_with(2, out, err + "sh: 1: cannot open /tmp/stdin.txt\n")
        self.assertEqual(result.stats_error_text, "Non-zero exit code: 2 (not from student code)")
        self.assertIn("cannot open /tmp/stdin.txt", result.stats_error_detail or "")

    def test_clean_sys_exit_is_still_success(self):
        code, out, err = _run_template("import sys\nsys.exit(0)\n")
        self.assertEqual(code, 0)
        result = _execute_with(code, out, err)
        self.assertTrue(result.success)
        self.assertIsNone(result.raw_error)


class StatsErrorDetailTests(SimpleTestCase):

    def test_appends_stderr_tail_to_error(self):
        r = ExecutionResult(success=False, err="Non-zero exit code: 2", stderr="usage: x\nerror: boom")
        self.assertEqual(r.stats_error_detail,
                         "Non-zero exit code: 2\n--- stderr (tail) ---\nusage: x\nerror: boom")

    def test_keeps_only_the_tail_of_long_stderr(self):
        r = ExecutionResult(success=False, err="e", stderr="HEAD" + "x" * 10000 + "END")
        detail = r.stats_error_detail or ""
        self.assertTrue(detail.endswith("END"))
        self.assertNotIn("HEAD", detail)

    def test_no_duplicate_when_text_is_stderr(self):
        self.assertEqual(ExecutionResult(success=False, stderr="s").stats_error_detail, "s")
        self.assertEqual(ExecutionResult(success=False, err="e").stats_error_detail, "e")
