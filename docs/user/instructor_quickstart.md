---
key: instructor-quickstart
path: instructor-quickstart
title: Instructor Quickstart
category: Getting Started
order: 2
---

# Instructor Quickstart

This walkthrough takes a new course from nothing to released feedback: create the course, add people, build one assignment with a test and a rubric, collect submissions, grade, release, and export. Plan on about 30 minutes. Each step links to the page with the full detail.

You need an approved instructor account. If you do not have one yet, see [Accounts & Signing In](/docs/getting-started).

> [!TIP]
> If you have no courses, codePost offers **Explore a demo course** when you first sign in. It creates a filled-in course you can click around in before you build your own.

## 1. Create the course

1. In the Admin Console header, click **Create a course**.
2. Enter a **Course name** (for example `CS 111`) and a **Course period** (for example `Spring 2027`).
3. Click **Create**.

You land on the course's assignments page, and you are both an admin and a grader of the course.

Teaching a course you have run before? Choose **Clone existing course** in the same dialog to copy its assignments, rubrics, tests, quizzes, and settings. The roster is not copied. See [Course Setup & Roster](/docs/instructor-course-setup#clone-an-existing-course).

## 2. Add students and graders

1. Open **Roster > Students** and click **Add students by email**.
2. Enter one email address per line, then click **Review Roster Changes**.
3. Check the list of who will be added, then click **Confirm**.
4. Open **Roster > Graders**, click **Add graders**, and do the same for your TAs.

People who have not signed in yet get an invitation; use **Send invites** to send it again.

> [!WARNING]
> The roster box starts out filled with the current roster. Deleting a line unenrolls that person when you confirm. To add people, add lines and leave the existing ones alone.

If you would rather have students enroll themselves, use **Share invite code** on the Students page. For sections, staff roles, and course settings, see [Course Setup & Roster](/docs/instructor-course-setup).

## 3. Create the assignment

1. Open **Assignments > All assignments** and click **Add assignment**.
2. Enter a **Name** and the **Points** available.
3. Answer **Yes** to "Do you want students to be able to submit directly to codePost?" and set a due date.
4. Answer **No** to "Do you want students to be able to submit right away?" The assignment is created as a **Draft**, which students cannot see.
5. Click **Create**.

![The assignments page, with each assignment's Stage and progress](/assets/docs/instructor_dashboard.png)

## 4. Add the starter files

1. On the assignment's row, open the **Configure** menu (the gear icon) and choose **Settings**.
2. Go to **Resources > Files**.
3. Drag your starter files onto the panel. A `.zip` is unpacked into its folders.
4. Tick **Required** on any file every student must hand in.

Uploading files also creates the assignment's execution environment, which the next step needs. For Python and R, codePost works out the packages from your files.

## 5. Write a test

1. Open **Assignments > Environment & Tests** and select the assignment.
2. On the **Environment** tab, check that the language is right and wait for the status to say the image is ready.
3. Go to the **Tests** tab and add a **Test Category**.
4. Give it a **Category Name** and choose the **Target File**, the student file the tests run against.
5. Write the tests in the **Test Script** editor. Each test needs a name and a points value:

   ```python
   @test(name="Adds two positive numbers", points=5)
   def test_add_positive():
       assert add(2, 3) == 5

   @test(name="Handles negative numbers", points=5)
   def test_add_negative():
       assert add(-2, -3) == -5
   ```

6. Check the **Split Preview** to confirm codePost read both tests, then click **Save Changes**.

![The test editor, with the script on the left and the parsed tests on the right](/assets/docs/instructor_tests.png)

To have tests run as soon as a student submits, turn on **Run tests on submit** under **Settings > Grading**. To have them count toward the grade, turn on **Tests affect grade** on the same tab. The [Testing Guide](/docs/testing-guide) has the syntax for every language.

> [!TIP]
> Upload your own solution as a submission before you publish (step 7 shows how) and check that it passes. It is the fastest way to find a broken test.

## 6. Build the rubric

1. On the assignment's row, click the **Edit rubric** icon.
2. Click **Add Category** and give it a name, such as `Correctness`.
3. Inside the category, click **Add Comment** for each thing graders will mark, with its point value.

A rubric keeps your graders consistent, and each rubric comment carries its points into the grade. See [Rubric setup](/docs/instructor-assignment-workflow#rubric-setup).

## 7. Publish and collect submissions

1. On the assignment's row, click the **Stage** badge and choose **Published**. Students can now submit.
2. To tell the class, click **Notify students** in the same picker.

![The Stage picker](/assets/docs/instructor_status_picker.png)

Students submit from their own console; the [Student Guide](/docs/student) shows what they see. When the due date passes, plus any late days you allow, the assignment moves to **Closed** by itself.

To upload work yourself, for a test run or for submissions collected elsewhere, open **Manage submissions** on the assignment's row and choose **Single submission** or **Multiple submissions**. See [Uploading Submissions](/docs/submission-upload).

Decide your late rules before the due date: [Late Work & Due Dates](/docs/instructor-late-policy).

## 8. Grade

Nobody assigns submissions to graders. Each grader opens the Grader Console and clicks **Grade next**, which claims one submission from the queue and opens it. You are a grader of your own course, so you can do the same.

In a submission:

1. Click a line of code to start a comment.
2. Pick a rubric comment or write your own, then press `Shift + Enter` to save.
3. Check the test results on the Tests tab.
4. Turn on **Finalized** when the submission is done.

![The review screen](/assets/docs/instructor_grading_interface.png)

Follow progress from the **Progress** column on the assignments page, or under **Submissions > By Grader**. The [Grader Guide](/docs/grader) is the page to send your TAs.

## 9. Release feedback

Students see no grades or comments until you release them.

1. Click the assignment's **Stage** badge.
2. In the **Feedback** column, choose **Released** to send everything out at once, or **Per student** to release each submission as it is finalized.

Tick **Hide grades** if students should see comments without a number. See [Grading, Release & Exports](/docs/instructor-grading-publishing#releasing-feedback).

## 10. Export grades

- For one assignment or all of them as a CSV, click **Download grades** above the assignments table.
- For every student across every assignment and quiz, open **Gradebook** in the sidebar and click **Export CSV**.

See [Gradebook & Grade Export](/docs/instructor-gradebook).

## Where to go next

- [Managing Sections](/docs/instructor-sections): split a large course among section leaders.
- [Quizzes](/docs/instructor-quizzes): understanding checks, including questions written from each student's own submission.
- [AI Settings & Usage](/docs/ai-guide): comment suggestions, submission summaries, and test generation.
- [AI Agents (MCP)](/docs/instructor-mcp-agent): run your course from an AI assistant.
- [Course Files](/docs/instructor-course-files): share a syllabus or reference material with the class.
