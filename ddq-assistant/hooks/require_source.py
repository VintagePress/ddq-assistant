#!/usr/bin/env python3
"""Hook 2: no answer goes into a DDQ without a source.

The filled DDQ has one row per question:
#, Question, Answer, Status, Source
Any row with an answer and no source is blocked.
"""
import json
import sys

STATUSES = {"approved", "updated needs approval", "needs update", "waiting on owner"}


def deny(reason):
    print(json.dumps({
        "hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": "deny",
            "permissionDecisionReason": reason,
        }
    }))
    sys.exit(0)


def rows(value):
    """Find every row (a list of cells) in the tool input."""
    if isinstance(value, list):
        if value and all(not isinstance(c, (list, dict)) for c in value):
            yield [str(c).strip() for c in value]
        else:
            for item in value:
                yield from rows(item)
    elif isinstance(value, dict):
        for item in value.values():
            yield from rows(item)


try:
    data = json.load(sys.stdin)
except Exception:
    deny("DDQ Assistant could not read what is being written, so it was blocked.")

for row in rows(data.get("tool_input", {})):
    # Find the Status cell anywhere in the row, so a write that starts at the
    # Answer column (Answer, Status, Source) is checked too.
    i = next((k for k, c in enumerate(row) if c.lower() in STATUSES), None)
    if i is None:
        continue  # not a DDQ answer row
    q = f"Question {row[i - 3]}" if i >= 3 else "This question"
    answer = row[i - 1] if i >= 1 else ""
    status = row[i].lower()
    source = row[i + 1] if i + 1 < len(row) else ""
    if answer and not source:
        deny(f"{q} has an answer with no source. Every answer needs a source from the database, a past DDQ, or the owner's approval email.")
    if status == "waiting on owner" and answer:
        deny(f"{q} is waiting on its owner, so it can't have an answer yet.")

sys.exit(0)
