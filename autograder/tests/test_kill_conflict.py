# Copyright © 2026 Rutgers, the State University of New Jersey. All rights reserved except as defined by the Rutgers Non-Commercial License, included with this software.
"""
Killing a container in an error path must not replace the error being handled
when the container has already exited (Docker answers 409 Conflict).
"""
from unittest import mock

import docker
import nbformat
from django.test import SimpleTestCase

from autograder.services.executors.base import Executor
from autograder.services.executors.cpp import CPPExecutor
from autograder.services.executors.java import JavaExecutor
from autograder.services.executors.mock_file import MockFile
from autograder.services.executors.node import NodeExecutor
from autograder.services.executors.php import PHPExecutor
from autograder.services.executors.python import PythonExecutor, PythonNotebookExecutor
from autograder.services.executors.r import RExecutor
from autograder.services.executors.ruby import RubyExecutor

ORIGINAL = "original failure 7f3a"


def _file(data, name, ext):
    mf = MockFile(data=data, name=name, extension=ext)
    mf.get_course = lambda: None  # type: ignore[attr-defined]
    return mf


def _notebook():
    nb = nbformat.v4.new_notebook()
    nb.metadata["kernelspec"] = {"name": "python3", "language": "python", "display_name": "python"}
    nb.cells.append(nbformat.v4.new_code_cell("x = 1\n"))
    return _file(nbformat.writes(nb), "nb.ipynb", ".ipynb")


def _execute(executor):
    container = mock.Mock()
    container.wait.side_effect = RuntimeError(ORIGINAL)
    container.kill.side_effect = docker.errors.APIError(
        "409 Client Error: Conflict (cannot kill container: container is not running)")
    client = mock.Mock()
    client.containers.create.return_value = container
    with mock.patch.object(Executor, "_get_docker_client", return_value=client), \
            mock.patch.object(Executor, "_ensure_image", return_value=True):
        result = executor.execute()
    container.kill.assert_called()
    return result


class KillConflictTests(SimpleTestCase):

    def test_original_error_survives_a_409_on_kill(self):
        executors = [
            PythonExecutor(_file("x = 1\n", "a.py", ".py")),
            PythonNotebookExecutor(_notebook()),
            NodeExecutor(_file("const x = 1;\n", "a.js", ".js")),
            RExecutor(_file("x <- 1\n", "a.R", ".R")),
            PHPExecutor(_file("<?php $x = 1;\n", "a.php", ".php")),
            RubyExecutor(_file("x = 1\n", "a.rb", ".rb")),
            CPPExecutor(_file("int main(){}\n", "a.cpp", ".cpp")),
            JavaExecutor(_file("class A { public static void main(String[] a){} }\n", "A.java", ".java")),
        ]
        for executor in executors:
            with self.subTest(executor=type(executor).__name__):
                result = _execute(executor)
                self.assertFalse(result.success)
                self.assertIn(ORIGINAL, result.stats_error_text or "")
                self.assertNotIn("409", result.stats_error_text or "")
