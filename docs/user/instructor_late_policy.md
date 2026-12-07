---
key: instructor-late-policy
path: instructor-late-policy
title: Late Work & Due Dates
category: Instructor Workflows
order: 13
---

# Late Work & Due Dates

Late handling in codePost has three parts: the due date and how much lateness you accept, the point deductions for each late day, and Late Day Credits that students can spend to avoid deductions. This page covers all three and what students see.

## Due dates and assignment stages

A due date only matters while students can submit, so it works together with the assignment's stage. You change the stage from the **Stage** column on **All assignments**.

| Stage | Students | At the due date |
|---|---|---|
| **Draft** | Cannot see the assignment. | Nothing happens. |
| **Visible** | See the name, due date and description. | Nothing happens. Students cannot submit. |
| **Preview** | Can read and download the files. | Nothing happens. Students cannot submit. |
| **Published** | Can submit, if **Allow student upload** is on. | The late rules below apply. |
| **Closed** | Keep access to their work. Cannot submit. | Not applicable. |
| **Archived** | Cannot see the assignment. | Not applicable. |

A **Published** assignment becomes **Closed** on its own once the last moment for submissions has passed. That moment is the due date, or, if you allow late submissions, the due date plus **Max late days**. You can also set the stage to **Closed** yourself to close early.

> [!NOTE]
> To reopen a closed assignment, move the due date later. The assignment returns to **Published** on its own.

## Where the late settings are

Open the assignment's settings and go to the **Submission** tab. Everything below is on that tab.

| Setting | What it does |
|---|---|
| **Allow student upload** | Turns on student submissions. The late settings appear only when this is on. |
| **Due Date** | The deadline, in the course timezone. It is required when student upload is on. |
| **Allow late submissions** | Lets students submit after the due date. When off, any submission after the due date is refused with "Late submissions are not allowed for this assignment." |
| **Max late days** | How many days after the due date you keep accepting submissions. The default is 2. |
| **Late deductions** | The points taken off for each late day. See below. |

**Late deductions** and the other late fields are disabled until **Allow late submissions** is on. Turning **Allow late submissions** off clears the deductions list.

## How late days are counted

codePost counts late days in 24-hour blocks from the due date.

| Time after the due date | Days late |
|---|---|
| Less than 2 hours | 0 (on time) |
| 2 hours up to 24 hours | 1 |
| 24 hours up to 48 hours | 2 |
| Each further 24 hours | One more |

The first 2 hours are a grace period. A submission in that window is treated as on time and gets no deduction. The grace period is fixed at 2 hours and you cannot change it.

> [!NOTE]
> The grace period only helps on assignments that allow late submissions. If **Allow late submissions** is off, a submission one minute after the due date is refused.

A student who submits more than once is judged by their latest upload.

## Late deductions

**Late deductions** is a list of point amounts, one per late day. Add one entry for each day you want to price.

With the list `5, 10, 20`:

| Days late | Points taken off |
|---|---|
| 1 | 5 |
| 2 | 10 |
| 3 or more | 20 |

Deductions are not cumulative. Day 2 costs 10 points in total, not 5 plus 10. If a student is later than the list is long, the last entry applies.

Leave the list empty to accept late work with no penalty.

When a late submission arrives, codePost adds a comment tagged **late** to the student's first file. The comment records the days late, and the credits used when the course has Late Day Credits. The comment carries the point deduction like any other comment, so it is part of the grade shown in the Gradebook and in grade exports. See [Gradebook & Grade Export](/docs/instructor-gradebook).

## Late Day Credits

Late Day Credits let students avoid some or all of a late deduction. You set them once for the course.

1. Click **Course Settings** in the sidebar.
2. Go to the **Scheduling** section.
3. Next to **Late Day Credits**, change the first dropdown from **Off** to **On**.
4. Enter a number in the second box.

The change saves when you click away from the two controls. Choose **Off** to turn credits off for the course.

### What the number really means

> [!WARNING]
> The setting reads "Maximum late day credits a student can use per assignment." That is wrong. The number is each student's budget for the whole course, shared across every assignment. A student with 3 credits has 3 credits for the term, not 3 per assignment.

How credits work:

- Every student starts the term with the number you enter.
- When a student submits late, credits are spent automatically. The student is not asked.
- Each credit removes one late day from that submission.
- No single assignment can use more than 2 credits. This limit is fixed and does not show in the settings.
- A submission never uses more credits than it has late days.
- Credits are spent only on assignments that have late deductions. If the deductions list is empty, or every entry is 0, nothing is spent.
- Credits already spent on other assignments reduce what is left. The count of credits left appears to the student as **Late Day Credits** on their course page.
- For a partner submission, codePost uses the partner with the most credits left. The credits used are then counted against every partner.
- If a student resubmits, the credits for that assignment are worked out again from the new upload time.

The late days left after credits are what pick the entry in the deductions list.

## Worked examples

All examples use a due date of Friday 11:59 PM, with **Allow late submissions** on and **Max late days** set to 2.

**No credits, deductions `5, 10`.**

| Submitted | Time late | Days late | Points off |
|---|---|---|---|
| Saturday 1:30 AM | 1.5 hours | 0 (grace period) | 0 |
| Saturday 3:00 AM | 3 hours | 1 | 5 |
| Saturday 11:00 PM | 23 hours | 1 | 5 |
| Sunday 12:30 AM | 24.5 hours | 2 | 10 |
| Sunday 10:00 AM | 34 hours | 2 | 10 |
| Monday 12:30 AM | 48.5 hours | Refused | Not accepted |

**Credits on, 3 per student, deductions `5, 10, 20`, Max late days 4.**

1. A student submits 3 days late. The assignment can use at most 2 credits, so 2 are spent. They have 1 late day left, so they lose 5 points. They have 1 credit left.
2. On the next assignment they submit 2 days late. They have 1 credit, so 1 is spent. They have 1 late day left, so they lose 5 points. They have 0 credits left.
3. On a third assignment they submit 1 day late. No credits are left, so they lose 5 points.

**Credits on, deductions empty.** A late submission is accepted with no penalty and no credits are spent.

## What students see

A student who submits after the due date sees a **Confirm late submission** dialog. It shows:

- The due date and the current time.
- How many days late the submission will be.
- If the course uses Late Day Credits and the assignment has deductions: how many credits the student has, how many will be applied, and how many days late the submission is after credits.
- Either "A late penalty will be applied to this submission." or "No penalty will be applied to this submission."

The dialog does not show the number of points. Students click **Continue** to submit or cancel.

> [!NOTE]
> If you add a late policy to the course syllabus, tell students about the 2-hour grace period and the 24-hour day blocks. The dialog does not explain them.

## Extensions for individual students

codePost has no per-student due dates or extensions for assignments. The due date and **Max late days** apply to the whole class.

To give one student more time, you have to move the due date or raise **Max late days** for the whole class.

Quizzes are different. They have time accommodations and late-access codes. See [Quizzes](/docs/instructor-quizzes).
