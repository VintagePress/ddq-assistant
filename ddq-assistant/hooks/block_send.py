#!/usr/bin/env python3
"""Hook 1: the agent never sends email. It can only create drafts."""
import json

print(json.dumps({
    "hookSpecificOutput": {
        "hookEventName": "PreToolUse",
        "permissionDecision": "deny",
        "permissionDecisionReason": "DDQ Assistant never sends email. Create a draft instead, and the employee sends it.",
    }
}))
