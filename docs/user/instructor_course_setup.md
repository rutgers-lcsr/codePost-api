---
key: instructor-course-setup
path: instructor-course-setup
title: Course Setup & Roster
category: Instructor Workflows
order: 7
---

# Course Setup & Roster

This page takes you from an empty account to a course with students and graders in it. Do the steps in order the first time. Come back to the later sections when you need a specific setting.

## Create a course

1. Sign in and open the admin console.
2. Click **Create a course**. It sits in the header of a course page, next to the course menu. If you are on the all-courses dashboard, open any course first.
3. Fill in the dialog:
   - **Course name**: 4 to 36 characters. It cannot contain `/`, `?` or `\`.
   - **Course period**: up to 32 characters, for example `Fall 2026`.
4. Click **Create**.

codePost opens the new course on its **All assignments** page. You are its first admin and also a grader, so you can grade your own course right away.

A course name and period must be unique in your organization. If the pair is taken, you get "A course with this name and period already exists in your organization."

> [!NOTE]
> If you do not see **Create a course**, your account is not allowed to create courses. Ask your organization admin.

### If you have no courses yet

A welcome window opens when you sign in with no courses. It offers two buttons:

- **Explore a demo course** creates a sample course (its period is `demo`) and starts a guided tour. Use it to look around before you build anything.
- **Read the Getting Started guide** opens the guide in a new tab.

Close the window to work without it. The page behind it says "Get started by creating a course!" and has the same **Create a course** button.

### Clone an existing course

The cloning choice appears in the dialog only when you already have at least one course.

1. Click **Create a course** and fill in **Course name** and **Course period**.
2. Choose **Clone existing course** instead of **Start from scratch**.
3. Pick the source from **Course to clone**. Each option reads `name | period`.
4. Click **Create**.

You must be an admin or grader of the course you clone from. If you are not, codePost creates the new course empty and does not tell you why.

| Copied | Not copied |
| ------ | ---------- |
| Every assignment, as a **draft** with student uploads turned off and the upload and release dates cleared | Students, graders and other admins (you are added as admin and grader) |
| Each assignment's files, rubric, and autograder setup | Sections |
| Quizzes and question banks, as unpublished drafts | Submissions and grades |
| Course files | Quiz attempts |
| Course settings: the Behavior toggles, **Course Timezone**, **Late Day Credits**, and the AI settings | The invite code settings and the email-domain restriction. The new course gets its own invite code, switched off |

Review each cloned assignment before you publish it. Nothing is visible to students until you change its stage.

## Add students

Open **Roster > Students** in the left sidebar. The sidebar's **Roster** group also holds **Graders**, **Admins** and **Sections**.

You can add students two ways. You can use both.

### Option 1: add students by email

1. On **Roster > Students**, click **Add students by email**. Once the course has students, the same button is labeled **Add students**.
2. In the **Upload roster: Students** window, enter one email address per line in the box. You can also click **Upload a .txt file** to load a file with the same format.
3. Click **Review Roster Changes**.
4. Read the review step. It lists who will be added, who will be removed, and whose section will change. Fix any errors it reports, then click **Back** if you need to edit.
5. Click **Confirm**, then **Close**.

The box starts out filled with your current roster. Any email you delete from it is **unenrolled** when you confirm. Add new lines below the existing ones if you only want to add people.

> [!WARNING]
> The review step is where you catch a deleted line. Check the "Removed from roster and will be unenrolled" list before you click **Confirm**.

An empty box is rejected with "Uploaded roster is empty." A line that is not a valid email address is reported with its row number.

#### Put students in sections while you add them

The window has two tabs, **Without Sections** and **With Sections**.

On **With Sections**, write the section after a comma:

```
student1@myschool.edu,P01
student2@myschool.edu,null
student3@myschool.edu,P02
student4@myschool.edu
```

- A section name that does not exist yet is created when you confirm. The review step marks it with an asterisk.
- `null` (or nothing after the comma) removes the student from their section.
- A line with only an email leaves that student's section unchanged.

Graders and admins use one email per line with no section.

#### Email notifications

The window states whether new users will be emailed. That follows the **Email Users on Roster Add** switch in Course Settings, which is off for a new course.

If students were added without an email, or have not signed up yet, click **Send invites** on the **Students** page. It sends an activation email to every student who has not joined. It does not appear when everyone has joined. In the table, a student who has not signed up is greyed out with a broken-link icon. The envelope icon in that row emails just that student.

### Option 2: share an invite code

1. On **Roster > Students**, click **Share invite code**.
2. Tick **Enable**. The link is greyed out until you do.
3. Click **Copy** and send the link to your students. It looks like `https://<your codePost address>/signup/join?code=...`.
4. Click **Save**.

Anyone with the link can join the course as a student, so enable it only while you want people to join. Clear **Enable** and click **Save** to stop new sign-ups.

- **Reset** makes a new code. The old link stops working and you cannot undo it. Only course admins can use it.
- To limit who can join, tick **Restrict the emails students can use to sign up** and list the allowed domains in the box, one per line, for example `myschool.edu`. Only addresses at exactly those domains can join with the code. This check applies to the invite link. It does not stop you from adding an address by hand.

### Other roster tools

- **Download roster** saves the roster as a `.txt` file. For students, the **Include sections** checkbox adds each student's section. A preview shows what you will get.
- In the **Section** column, click the pencil icon to change one student's section. Pick **No section** to clear it. Click the pencil again to finish.
- The **Quiz accommodations** column sets extra time on timed quizzes (**None**, 1.25×, 1.5×, 2× or 3×) and the **SEB exempt** checkbox for students who cannot run Safe Exam Browser. See [Quizzes](/docs/instructor-quizzes).
- The profile icon (**Open profile**) opens that student's page under **Submissions > By Student**.
- The person-with-a-cross icon (**Unenroll**) removes a student after you confirm. Their work is kept, and you can add them back later.

For sections as a grading tool, see [Managing Sections](/docs/instructor-sections).

## Add graders

1. Open **Roster > Graders**.
2. Click **Add graders**.
3. Enter one email per line, click **Review Roster Changes**, check the list, then click **Confirm**.
4. If a grader has not signed up, click **Send invites** to email everyone who has not joined, or use the envelope icon on one row.

The box is pre-filled with your current graders. A grader you delete from it is unenrolled, the same as with students.

A grader claims submissions from the grading queue. Three grants add more:

| Column | Button | What it allows |
| ------ | ------ | -------------- |
| **Supergrader Status** | **Promote** / **Demote** | Opens any submission in the course, including anonymized ones, not only ones they claimed. Supergraders can also see student identities when grading is anonymous. |
| **Rubric Editor** | **Grant** / **Remove** | Edits the course rubric. |
| **Quiz Grader** | **Grant** / **Remove** | Grades quiz responses (essay and code answers). This column appears only when **Graders Can Grade Quizzes** is off. |

Each button asks you to confirm.

By default every grader can grade quizzes, so the **Quiz Grader** column is hidden and a note above the table links to Course Settings. Turn **Graders Can Grade Quizzes** off if you want to choose quiz graders one by one.

Course admins can do all of the above and also change course settings, manage the roster, and create assignments. To add an admin, open **Roster > Admins** and click **Add admins**. You cannot remove yourself from that list.

> [!TIP]
> Graders do not edit the rubric unless you grant it per grader (**Rubric Editor**) or turn on **Allow Graders to Edit Rubric** for the whole course.

For what graders see and do, send them the [Grader Guide](/docs/grader).

## Course Settings

Open **Course Settings** at the bottom of the left sidebar. A list of sections runs down the left of the page. Click one to jump to it.

Every control saves the moment you change it. There is no Save button. After each save a message appears with an **Undo** link.

| Section | What is in it |
| ------- | ------------- |
| **Identity** | **Course Name** and **Course Period**. A text field saves when you click out of it. |
| **Behavior** | The switches below, including **Archive Course**. |
| **Scheduling** | **Late Day Credits** and **Course Timezone**. |
| **AI Features**, **AI Usage** | The AI provider and usage. Shown to course admins. |
| **API Keys** | Keys for scripts and AI assistants. See [Course API keys](#course-api-keys). |
| **Webhooks** | Send course events to your own services. |
| **Pending Agent Actions**, **Student Aliases** | Used with AI assistants. See [AI Agents (MCP)](/docs/instructor-mcp-agent). |
| **Info** | Course ID and the course's expiration date, read only. |

### Behavior switches

| Switch | What it does |
| ------ | ------------ |
| **Show Statistics to Students** | Students see the assignment mean and median once their feedback is released. Off by default. |
| **Send Released to Back of Queue** | When a grader gives a claimed submission back to the queue, it goes to the end of the queue instead of the front. This stops the grader from claiming the same work again straight away. "Released" here means given back by the grader, not grades released to students. |
| **Email Users on Roster Add** | Sends an email to people when you add them to the course. New users are asked to create an account. Off by default. |
| **Default to Anonymous Grading** | New assignments start with anonymous grading on. You can change it for each assignment. Assignments that already exist are not changed. |
| **Graders Can Grade Quizzes** | On by default: every grader can grade quiz responses. Off: only graders you grant **Quiz Grader** can. Admins can always grade quizzes. |
| **Allow Graders to Edit Rubric** | Graders can add rubric comments and edit comments that no grading comment uses yet. They cannot delete comments or change categories. |
| **Archive Course** | Makes the course read-only. See [Archiving a course](#archiving-a-course). |

### Scheduling

- **Course Timezone** is the timezone used to show dates and times for the course. Pick it from the list, which you can search. A new course starts on `US/Eastern`.
- **Late Day Credits** is the late-day allowance for students. See [Late Policy](/docs/instructor-late-policy) for how late days work.

## Course API keys

A **course API key** lets an external tool, such as a script, a Jupyter integration or an AI assistant, work with this course's data without anyone sharing a personal password. Each key is scoped to the one course that issued it and cannot reach any other course.

Find them under **Course Settings > API Keys**. Only course admins can create, change or revoke keys.

### Creating a key

1. Click **Create Key**.
2. In **Create Course API Key**, give it a name that says where it will be used (for example `gradebook-sync` or `Jupyter notebook`).
3. Choose an access level. See [Scopes](#scopes).
4. Click **Create**.
5. Copy the key from the **API Key Created** window. **It is shown once and never again.** If you lose it, revoke the key and create another. **Copy Full Token** copies the whole `CourseKey …` header value. **Copy Key Only** copies just the key.

Use it as an `Authorization` header:

```
Authorization: CourseKey cpk_<course_id>_<secret>
```

### Scopes

| Scope | What an assistant connected with this key may do |
| ----- | ------------------------------------------------ |
| **Read only** | Answer questions about the course. The recommended default. |
| **Read & write** | Also manage assignments and settings. No deletes and no emailing students. |
| **Full admin** | Also deletes, quiz attempt resets, and emailing students. |

> [!NOTE]
> The scope governs what an **AI assistant connected with the key** is allowed to do. A read-only key never even sees the tools that would change anything. It is not a second permission system for ordinary API and SDK requests, which remain limited to this one course. Pick the narrowest scope that does the job, and use a separate key per integration so you can revoke one without breaking the others.

> [!TIP]
> To connect Claude Code, Claude Desktop, or another MCP client to your course with one of these keys, see [AI Agents (MCP)](/docs/instructor-mcp-agent).

### Managing existing keys

The table lists each key with its **Name**, **Status** (Active or Inactive), **Scope**, **Prefix**, **Last Used** and **Created** date.

- The **Scope** dropdown changes a key's scope in place. The key itself stays the same, so nothing using it needs reconfiguring. Choosing `admin` asks you to confirm, because a full-admin key can delete course content, reset quiz attempts, email students, and sign in to codePost as any member of the course, instructors included.
- **Disable** switches a key off without deleting it, which helps while you track down what is using it. **Enable** turns it back on.
- The trash icon (**Revoke key**) permanently revokes a key after you confirm. Anything using it stops working immediately, and the key cannot be restored.

## Archiving a course

At the end of a term, archive the course rather than deleting it. An archived course is kept read-only. Students and graders can still read it, but nothing in it can be edited.

### To archive

1. Open **Course Settings > Behavior**.
2. Turn **Archive Course** on.
3. In the **Archive this course?** window, click **Archive**. Click **Keep editing** to cancel.

### What archiving does

- Locks the course and everything attached to it, including assignments, rubrics, submissions and comments.
- Moves the course to the **Archived** group on your dashboard, and to the **Archived** group in the course menu.
- Hides **Course Settings** and the roster controls, because they are part of what is locked.

An archived course still counts toward the name and period limit. You cannot reuse its name and period for a new course. Give the new course a different period.

> [!WARNING]
> Once a course is archived, the **Course Settings** page in the sidebar is hidden and its switches are locked, so you cannot turn **Archive Course** off from the page. Finish all roster and settings changes before you archive. If you must reopen a course, ask your codePost administrator.

## Related docs

- [Managing Sections](/docs/instructor-sections)
- [Assignment Workflow](/docs/instructor-assignment-workflow)
- [Late Policy](/docs/instructor-late-policy)
- [Grader Guide](/docs/grader)
- [Organization Admin Guide](/docs/organization)
