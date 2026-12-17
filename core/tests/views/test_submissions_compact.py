# Copyright © 2026 Rutgers, the State University of New Jersey. All rights reserved except as defined by the Rutgers Non-Commercial License, included with this software.
"""
?compact=1 must leave file contents out of every bulk submissions response.

File data is stored inline (binaries as base64), so serializing a whole assignment's files
in one request can cost several GB of worker memory. compact is the escape hatch, and it
has to hold on every branch: the section endpoint, the anonymous-grading branch and the
student-only branch of the assignment endpoint used to ignore it.
"""
from django.contrib.auth.models import User
from rest_framework.test import APITestCase

from core.models import Assignment, Course, Organization, Section, Submission, SubmissionFile


class SubmissionsCompactTests(APITestCase):
    def setUp(self):
        org = Organization.objects.create(name="Org", shortname="org")
        mk = lambda e: User.objects.create_user(e, e, "pw")
        self.admin, self.grader, self.student = mk("admin@org.edu"), mk("grader@org.edu"), mk("s1@org.edu")
        self.course = Course.objects.create(name="cs101", period="s2026", organization=org)
        self.course.courseAdmins.add(self.admin)
        self.course.graders.add(self.grader)
        self.course.students.add(self.student)
        self.section = Section.objects.create(course=self.course, name="S1")
        self.section.students.add(self.student)
        self.assignment = Assignment.objects.create(course=self.course, name="A1", points=10, state='published')
        self.sub = Submission.objects.create(assignment=self.assignment, grader=self.grader)
        self.sub.students.add(self.student)
        SubmissionFile.objects.create(submission=self.sub, name="a.py", extension="py", data="print(1)", hash="h")

    def _get(self, user, url):
        self.client.force_authenticate(user=user)
        resp = self.client.get(url)
        self.assertEqual(resp.status_code, 200, resp.content)
        body = resp.json()
        rows = body["results"] if isinstance(body, dict) else body
        self.assertEqual([r["id"] for r in rows], [self.sub.id])
        return rows[0]

    def _anonymous(self):
        Assignment.objects.filter(id=self.assignment.id).update(anonymousGrading=True)

    def _section_url(self, compact):
        return f"/sections/{self.section.id}/submissions/?assignment={self.assignment.id}" + ("&compact=1" if compact else "")

    def _grader_url(self, compact):
        return f"/assignments/{self.assignment.id}/submissions/?grader=grader@org.edu" + ("&compact=1" if compact else "")

    def test_section_compact_omits_files(self):
        self.assertNotIn("files", self._get(self.admin, self._section_url(compact=True)))

    def test_section_default_still_includes_files(self):
        row = self._get(self.admin, self._section_url(compact=False))
        self.assertEqual([f["data"] for f in row["files"]], ["print(1)"])

    def test_section_compact_omits_files_when_anonymous(self):
        self._anonymous()
        row = self._get(self.grader, self._section_url(compact=True))
        self.assertNotIn("files", row)
        self.assertNotIn("students", row)

    def test_section_default_still_includes_files_when_anonymous(self):
        self._anonymous()
        row = self._get(self.grader, self._section_url(compact=False))
        self.assertEqual([f["data"] for f in row["files"]], ["print(1)"])
        self.assertNotIn("students", row)

    def test_assignment_compact_omits_files_when_anonymous(self):
        self._anonymous()
        row = self._get(self.grader, self._grader_url(compact=True))
        self.assertNotIn("files", row)
        self.assertNotIn("students", row)

    def test_assignment_compact_paginates_when_anonymous(self):
        self._anonymous()
        row = self._get(self.grader, self._grader_url(compact=True) + "&page=1")
        self.assertNotIn("files", row)
        self.assertNotIn("students", row)

    def test_assignment_default_still_includes_files_when_anonymous(self):
        self._anonymous()
        row = self._get(self.grader, self._grader_url(compact=False))
        self.assertEqual([f["data"] for f in row["files"]], ["print(1)"])
        self.assertNotIn("students", row)

    def _student_url(self, compact):
        return f"/assignments/{self.assignment.id}/submissions/?student=s1@org.edu" + ("&compact=1" if compact else "")

    def _grade(self, grade, feedbackStatus):
        Submission.objects.filter(id=self.sub.id).update(grade=grade, gradeFrozen=True, isFinalized=True)
        Assignment.objects.filter(id=self.assignment.id).update(feedbackStatus=feedbackStatus)

    def test_student_compact_omits_files(self):
        row = self._get(self.student, self._student_url(compact=True))
        self.assertNotIn("files", row)
        self.assertEqual(row["students"], ["s1@org.edu"])

    def test_student_default_still_includes_files(self):
        row = self._get(self.student, self._student_url(compact=False))
        self.assertEqual([f["data"] for f in row["files"]], ["print(1)"])

    def test_student_compact_still_masks_grade_while_feedback_hidden(self):
        self._grade(7, 'hidden')
        self.assertIsNone(self._get(self.student, self._student_url(compact=True))["grade"])

    def test_student_compact_shows_grade_once_feedback_open(self):
        self._grade(7, 'live')
        self.assertEqual(float(self._get(self.student, self._student_url(compact=True))["grade"]), 7.0)
