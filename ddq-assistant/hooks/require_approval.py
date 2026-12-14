#!/usr/bin/env python3
"""Hook 3: the database is only updated with answers the owner approved.

Database columns:
ID, Question, Answer, Section, Owner, Last updated, Approved by
Any write to the database with no "Approved by" or "Last updated" is blocked.
"""
import json
import os
import sys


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

tool_input = data.get("tool_input", {})
database_id = os.environ.get("CLAUDE_PLUGIN_OPTION_DATABASE_SHEET_ID", "")

if not database_id:
    deny("The DDQ database isn't set in the plugin settings, so database writes are blocked.")
if database_id not in json.dumps(tool_input):
    sys.exit(0)  # not the database

if data.get("tool_name", "").endswith("batch_clear_values"):
    deny("Answers can't be cleared from the database. Ask the owner to approve a change instead.")
if data.get("tool_name", "").endswith("update_spreadsheet"):
    deny("The database can't be edited this way. Write the whole row, with who approved it and the date.")

# Every write to the database must be a whole row, so the approver and date
# are always written with the answer (a single cell can't slip through).
for row in rows(tool_input):
    if row and row[0].lower() == "id":
        continue  # header row
    if len(row) < 7 or not row[5] or not row[6]:
        deny("Update the whole database row, with who approved it and the date. The database can only be updated with an answer the owner approved.")

sys.exit(0)
