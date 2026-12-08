# Copyright © 2026 Rutgers, the State University of New Jersey. All rights reserved except as defined by the Rutgers Non-Commercial License, included with this software.
"""
Every executor has to pull its base image when the host does not have it. The C++, R,
Node, PHP and Ruby file executors used to go straight to containers.create, so a fresh
worker (or CI runner) failed each run with "No such image".
"""
from unittest import mock

import docker
from django.test import SimpleTestCase

from autograder.services.executors.base import Executor
from autograder.services.executors.cpp import CPPExecutor
from autograder.services.executors.java import JavaExecutor
from autograder.services.executors.node import NodeExecutor
from autograder.services.executors.php import PHPExecutor
from autograder.services.executors.python import PythonExecutor
from autograder.services.executors.r import RExecutor
from autograder.services.executors.ruby import RubyExecutor
from autograder.tests.test_executor_runner_staging import _mock_file

FILE_CASES = [
    (PythonExecutor, "student.py", ".py"),
    (RExecutor, "student.R", ".R"),
    (NodeExecutor, "student.js", ".js"),
    (PHPExecutor, "student.php", ".php"),
    (RubyExecutor, "student.rb", ".rb"),
    (JavaExecutor, "Main.java", ".java"),
    (CPPExecutor, "main.cpp", ".cpp"),
]


def _client_without_images():
    client = mock.Mock()
    client.images.get.side_effect = docker.errors.ImageNotFound("No such image")
    container = client.containers.create.return_value
    container.wait.return_value = {"StatusCode": 0}
    container.logs.return_value = b""
    container.status = "exited"
    return client


class MissingImageTests(SimpleTestCase):
    def _execute(self, cls, name, ext, client):
        with mock.patch.object(Executor, "_get_docker_client", return_value=client):
            return cls(_mock_file("x = 1\n", name, ext), test_code="pass").execute()

    def test_file_executors_pull_a_missing_base_image(self):
        for cls, name, ext in FILE_CASES:
            with self.subTest(executor=cls.__name__):
                client = _client_without_images()
                self._execute(cls, name, ext, client)
                client.images.pull.assert_called_with(cls.DOCKER_IMAGE)
                client.containers.create.assert_called()

    def test_no_container_is_created_when_the_pull_fails(self):
        for cls, name, ext in FILE_CASES:
            with self.subTest(executor=cls.__name__):
                client = _client_without_images()
                client.images.pull.side_effect = docker.errors.APIError("pull access denied")
                result = self._execute(cls, name, ext, client)
                self.assertFalse(result.success)
                client.containers.create.assert_not_called()
