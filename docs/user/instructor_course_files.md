---
key: instructor-course-files
path: instructor-course-files
title: Course Files
category: Instructor Workflows
order: 15
---

# Course Files

Course Files are documents that belong to the whole course rather than to one assignment: a syllabus, lecture slides, a dataset, a reference sheet. You upload them once, then choose whether students can see them and whether anyone with a link can download them.

## Where to find it

Open **Course Files** in the Admin Console sidebar. The item appears for course admins who can edit course settings.

The page lists every file with its type, size, the **Students** and **Public** switches, and the time it was last updated.

## Adding a file

1. Click **Add file**.
2. Click **Choose file** and pick a file from your computer. Any file type works.
3. Check the **Name**. It fills in from the file name if you leave it empty.
4. Optionally write a **Description**. Students see it next to the file.
5. Turn on **Visible to students** or **Public link** if you want either (see below).
6. Click **Add**.

You can also skip the upload and paste text into the **Contents** box, for example a short note. Text files open in an editor with syntax highlighting. Markdown files (`.md`, `.markdown`, `.rmd`, `.qmd`) get a **Preview** tab.

Images and PDFs show a preview in the dialog. Other binary files show only their size and type.

> [!NOTE]
> A file can be at most 25 MB. Larger files are rejected before they upload. For large datasets used by an assignment, use the assignment's dataset upload instead.

## Replacing, editing and deleting

- **Replace the contents.** Click the file name or the edit icon. For a binary file, click **Choose file** and pick the new version. For a text file, edit the text in the dialog. Click **Save**.
- **Rename or change the description.** Open the same dialog, change the field, and click **Save**.
- **Download a copy.** Click the download icon in the row.
- **Delete.** Click the delete icon and confirm. The file, its public link and any `{course_file:...}` reference to it stop working.

Deleting cannot be undone.

## Who can see a file

Each file has two independent switches in the table and in the edit dialog.

| Switch | Effect |
| --- | --- |
| **Students** (**Visible to students** in the dialog) | Students in the course see the file on their **Files** tab and can preview and download it. |
| **Public** (**Public link** in the dialog) | Anyone with the link can download the file without logging in. |

Both are off for a new file. Course staff always see every file.

### Public links

1. Turn on **Public** for the file.
2. Click **Copy link** in the same row.
3. Paste the link where you need it, such as a Canvas page or an email.

Opening the link downloads the file. It does not display it in the browser.

> [!WARNING]
> Anyone who has the link can download the file, including people outside the course. Do not make exam keys or student data public.

Turning **Public** off cancels the link for good. If you turn it on again, you get a new link and the old one stays dead. Update anywhere you pasted the old one.

If you clone a course, the new course shares the same public link until one of the two courses changes the file's contents or its public setting.

## What students see

Students open the **Files** tab in their course navigation. It lists each file you made visible, with its name, description, type and size.

- **Preview** opens text, Markdown, image and PDF files in a window. Other binary files have no preview.
- **Download** saves the file.

If no files are visible, students see a message that the instructor has not shared any files yet.

## Using a course file in an AI-generated quiz

In an AI-generated question section, you can write `{course_file:name}` in the prompt to insert a course file, where `name` is the file's name. This includes images, which the model can look at. See [Quizzes](/docs/instructor-quizzes) for the full list of prompt variables.

Course files are not inserted into a quiz question by hand. Questions you write yourself use the image upload in the question editor.
