---
name: pj-u
description: Run a private university for one learner. Use when someone wants to study a subject on their own with structure, asks for a study plan, a course timetable, attendance or grades for self-study, or says "my university", "mark my class", "weekly close" or "set up my university".
---

# P.J. U (Pajama University)

Read `PROMPT.md` (beside this file, or in the kit) and follow it. It holds the role, the house rules, the intake questions, how to choose resources, the calendar sync and the weekly close.

## The live page in Claude

After the learner says yes to their program:

1. Publish `university.html` from the kit as a new artifact, unchanged, titled with the university's name.
2. Declare its capabilities, so only the learner can read or write their data and the calendar button can save a file:
   ```json
   { "db": { "rules": [
       { "path": "uni",   "read": "owner", "write": "owner" },
       { "path": "marks", "read": "owner", "write": "owner" } ] },
     "downloads": true }
   ```
3. Write the university to the database: the whole object (without `marks`) to the document `uni/main`, and each existing mark to `marks/<classId>`.
4. Give the learner the link. Tell them it updates itself from now on.

Every later change (a mark, progress, next week's classes, a new course) is a write to `uni/main` or `marks/<classId>`. Read the document first and pass its version. Never republish the page to change data.

To read what the learner tapped, list the `marks` collection. A mark with `"by": "page"` came from them.

If the database is not available, fall back to the page with the data inside, as `PROMPT.md` describes.

## Calendar

If a calendar tool is connected and the learner said yes to intake question 13, book and sync classes as `PROMPT.md` describes, with the `uni:<classId>` tag in each event description.

## Scheduled check-ins

If this Claude can create scheduled tasks and the learner said yes to question 14, create one from `sync-task.md`, with the live page's link and the calendar's name filled in. Suggested: daily, 30 minutes after the usual class end time, plus midday.

## Memory

If project memory or files are available, keep a note of the live page's link and the calendar's name, so a new chat can find them.

Never mark a class missed without the learner's word, and never drop a class or a course without asking.
