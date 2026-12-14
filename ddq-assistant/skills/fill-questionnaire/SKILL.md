---
name: fill-questionnaire
description: Fills a review sheet with the matched answers and color codes each one by status. Once the employee approves, creates the clean Google Doc for the LP.
---

Fill a review Google Sheet with one row per question:
#, Question, Answer, Status, Source

Status is one of:
- **Approved** (green): the answer is from the database or a past DDQ and is up to date.
- **Updated needs approval** (yellow): the answer was updated and the owner needs to approve it.
- **Waiting on Owner** (red): no answer yet. Leave the Answer empty.

An answer marked "Needs Update" goes in as **Waiting on Owner**. Its current answer is already in the owner's email.

Rules:
- Every answer must have a source: the database row ID, or the past DDQ and question number.
- Keep the LP's own numbering and wording.

At the top, write a short summary, for example: 112 approved, 9 need approval, 6 waiting on owners.

## The clean Google Doc
Only once the employee approves the review sheet, create a Google Doc in Google Drive with:
- The LP's questions, in the same order, with the LP's own numbering and sections.
- The approved answer under each question.

No statuses, colors or sources in this doc. It's what the employee sends to the LP.
