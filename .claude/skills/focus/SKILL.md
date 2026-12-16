---
name: focus
description: Keep one ticket in focus across Claude sessions. Use on /focus <ticket> <goal>, /focus (show), /focus park, or when the [focus] hook says the user mentioned a different ticket.
---

# focus

State is one file: `~/.claude/focus/current.json` = `{"ticket":"PROJ-123","goal":"...","set":"YYYY-MM-DD HH:MM"}`.

## /focus <ticket> [goal]
1. If a different ticket is already set and real work was done on it, offer once to save a short summary of it. Save nothing without approval.
2. Write the marker (ticket id exactly as written):
   `python3 -c "import json,os,time;p=os.path.expanduser('~/.claude/focus/current.json');os.makedirs(os.path.dirname(p),exist_ok=True);json.dump({'ticket':'<ID>','goal':'<goal>','set':time.strftime('%Y-%m-%d %H:%M')},open(p,'w'))"`
3. Look for the ticket's own files and notes in the repo and read them. Give a 3-line recap.

## /focus (no args)
Show current.json.

## /focus park
Offer to save a summary, then delete current.json. Say what was saved.

## When the hook warns
One line to the user: "Focus is X, you mentioned Y. Switch or park?" Do not do Y's work until they choose. Warn once per ticket per session.
```

## Step 3: register the hooks in `~/.claude/settings.json`
Back the file up to `settings.json.bak-focus` first. Merge, don't overwrite. Add this command to a new `UserPromptSubmit` group and to the existing `SessionStart` group (create it with matcher `startup|resume|clear|compact` if missing). Skip it if already present:
```json
{"type": "command", "command": "python3 ~/.claude/hooks/focus/check.py", "timeout": 5}
```

## Step 4: verify, then report
- Create a marker for `PROJ-1`. Pipe a fake `SessionStart` event to the hook and check it prints the focus.
- Pipe a prompt mentioning `ABC-22`. It should warn once. Pipe it again: no output.
- Pipe a prompt containing `utf-8`: no output.
- Delete the test marker and the `warned-*.json` test file.
- Tell me to restart Claude Code (or open `/hooks`), then run `/focus PROJ-123 my goal`.
