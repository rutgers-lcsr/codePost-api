---
key: instructor-gradebook
path: instructor-gradebook
title: Gradebook & Grade Export
category: Instructor Workflows
order: 12
---

# Gradebook & Grade Export

The Gradebook shows every active student against every assignment and quiz in one table. You can export it as a CSV file for your LMS or your own spreadsheet. A second, simpler export, **Download grades**, lives on the Assignments page.

## Where to find it

Click **Gradebook** in the course sidebar. It sits below **Course Files** and above **Submissions**.

Only course admins can open the Gradebook. Graders do not see the sidebar link. If a grader reaches the page another way, it shows "Only course admins can view the gradebook."

## What the table shows

The table has one row per active student. Inactive students are left out. Students with no graded work still get a row.

| Column group | What it contains |
|---|---|
| **Student** | The student's email address. |
| **Section** | The student's section. A student in more than one section shows all of them, separated by commas. |
| **Assignments** | One column per assignment, headed with the assignment name and its point total (for example `Lab 3 /50`). Hover over a header to see the full name. |
| **Quizzes** | One column per quiz. Unpublished quizzes with no submitted attempts are left out. |
| **Overall** | **Total** (points earned out of points possible) and **Percent**. |

A line above the table counts the students, assignments and quizzes. The last row, **Average**, shows the class average for each column. It follows your filters, so it reads **Average (Section A)** when you filter to a section.

### What each cell means

| Cell | Meaning |
|---|---|
| A number | The submission is finalized and this is its grade. |
| **Pending** | The student submitted, but the submission is not finalized yet. For a quiz, an attempt is waiting for manual grading. |
| A dash (—) | The student has not submitted. |
| A quiz score such as `8 / 10` | The official score for the quiz, following the quiz's scoring policy. The maximum is the student's own, because random or generated questions can differ per student. |

The note under the table repeats this: "Pending: submitted, not graded yet · —: no submission."

### How totals work

**Total** and **Percent** count graded work only. A **Pending** cell or a dash adds nothing to the points earned and nothing to the points possible. A student is not penalized for work that is not graded yet.

> [!NOTE]
> Percent is blank until a student has at least one graded item. A student who has submitted nothing shows a dash, not 0%.

If a student has more than one submission for an assignment, the Gradebook uses the finalized one. If several are finalized, it uses the newest.

Late deductions are already part of an assignment grade. See [Late Work & Due Dates](/docs/instructor-late-policy). Quiz scores are never reduced for lateness.

### Search, filter and sort

- Type in **Search students** to filter by email. The table updates a moment after you stop typing.
- Choose a section in **All sections** to show only that section. This filter appears only if the course has sections.
- Click a column header to sort. Ungraded rows always sort below graded ones.
- Use the page-size control under the table to change how many rows you see.

### Reload

Click the reload button (tooltip: "Reload the latest grades") to fetch current grades. The table does not refresh itself while you grade.

## Exporting the gradebook as CSV

1. Open **Gradebook**.
2. Click **Export CSV**.
3. In the **Export gradebook CSV** dialog, choose the columns. **Assignments** and **Quizzes** both start with everything selected. Use **All** and **None** beside each list, or pick items one at a time.
4. If the course has sections, choose one under **Students** to export only that section. Leave it on **All sections** to export everyone.
5. Click **Export**.

The **Export** button is disabled when no assignment or quiz is selected.

The file downloads to your browser. Its name is `gradebook_` followed by the course name, the term, and the section if you chose one.

> [!NOTE]
> **Total** and **Percent** in the file are recomputed over the columns you selected. If you export one assignment, Total is that assignment alone.

### What the CSV contains

| Column | Contents |
|---|---|
| **Student** | Email address. |
| **Section** | Section name, or blank. |
| One column per assignment | Headed `Assignment name (points)`. The finalized grade, or blank. |
| One column per quiz | Headed `Quiz: Quiz title`. The student's score, or blank. The quiz maximum is not included. |
| **Total Earned** | Points earned over the exported columns. |
| **Total Possible** | Points possible over the exported columns, counting graded work only. |
| **Percent** | Earned divided by possible, as a number with two decimals. Blank if nothing is graded. |

Blank cells cover both pending work and missing work. The CSV does not tell the two apart. Check the Gradebook table if you need to know which is which.

## Download grades on the Assignments page

The Assignments page has its own export. It is simpler and works from the assignments list, so it is the quick way to get grades for one assignment.

### All assignments

1. Click **All assignments** in the sidebar.
2. Click **Download grades** above the table. The button is disabled until the course has at least one submission.

You get one file named `course-term-grades.csv`. The first column is **Active Student**, followed by one column per assignment.

### One assignment

1. In the assignment's row, open the **Analyze grades & stats** menu (the bar chart icon).
2. Click **Download grades**.

You get a file named `course-term-assignment-grades.csv` with two columns: `Student` and `Assignment name Grade`.

### Missing and ungraded work

If any student has no submission or an unfinalized submission, a **Download grades** dialog opens first. It counts the problems and lets you choose what to write for each:

| Option | Result in the file |
|---|---|
| **Leave blank (no grade)** | An empty cell. |
| **Assign grade of 0** | A `0`. |

The dialog has one choice for missing submissions and one for unfinalized submissions. Click **Download** to save the file. If nothing is missing or unfinalized, the file downloads at once with no dialog.

## Which export to use

| | Gradebook **Export CSV** | **Download grades** |
|---|---|---|
| Where | Gradebook | Assignments page |
| Who can use it | Course admins | Course admins |
| Quizzes | Included | Not included |
| Totals and percent | Included | Not included |
| Choose columns | Yes | All assignments, or one |
| Filter by section | Yes | No |
| Missing and ungraded work | Always blank | You choose blank or 0 |

> [!WARNING]
> A zero from **Assign grade of 0** is written into the file only. It is not saved in codePost, and the Gradebook still shows a dash or **Pending** for that student.
