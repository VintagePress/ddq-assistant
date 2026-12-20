---
name: match-answers
description: Matches each DDQ question to an answer from the database or past DDQs, even if the wording is different.
---

For each question:
1. Look for the same question in the database first, then in past DDQs. If more than one past DDQ answers it, use the most recent one.
2. Match by meaning, not by exact words. "Who are the key people?" and "List the investment team's senior members" can be the same question.
3. If a question asks for two things, check that the answer covers both.
4. Write down where the answer came from: the database row ID, or the name of the past DDQ and the question number in it.

If an answer comes from a past DDQ that is more than a year old, mark it "Needs Update", even if it has no numbers or dates.

If there's no good match, don't guess. Mark the question as having no answer.
