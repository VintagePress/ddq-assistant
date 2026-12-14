---
name: data-freshness
description: Checks that matched answers with numbers or dates were updated recently, and marks old ones as "Needs Update".
---

For each matched answer:
1. Check when it was last updated, from the database's "Last updated" column, the Google Sheet change date, or the date of the past DDQ.
2. If the answer has numbers or dates and was last updated more than a quarter ago, mark it "Needs Update".
3. Answers with no numbers or dates keep their status.

Never change a number yourself. A number that needs an update goes to its owner.
