# focus

Keep one ticket in focus across Claude Code sessions. A tiny marker file plus a hook that
warns (once) when you start talking about a different ticket.

## How it works
- `~/.claude/focus/current.json` holds the current ticket id and a one-line goal.
- A hook runs at session start and on each prompt. It prints the focus at start. On each
  prompt it does one regex match and, if you mention another ticket id, adds a one-line
  nudge: switch or park?
- It warns **once per other ticket per session**, exits immediately when no marker exists,
  and never blocks.
- The `/focus` skill sets, shows and parks the marker.

## Install
```bash
git clone <this repo> && cd focus-skill && ./install.sh
```
This copies the skill and hook into `~/.claude/`, backs up `settings.json` to
`settings.json.bak-focus`, and adds the hooks (`UserPromptSubmit`, `SessionStart`).
Restart Claude Code, then:

```
/focus PROJ-123 fix the login redirect
/focus            # show current
/focus park       # clear
```

## Configure (env vars, optional)
| Var | Default | Meaning |
|---|---|---|
| `FOCUS_PREFIXES` | `[A-Z][A-Z0-9]+` | regex for the ticket prefix, e.g. `ABC\|XYZ` |
| `FOCUS_DIR` | `~/.claude/focus` | where the marker and per-session state live |

Ids look like `PROJ-123`. Bare numbers are ignored on purpose.

## Limits
- It only warns; a hook cannot know your intent.
- Other sessions see a focus change at their next start or when they next mention another
  ticket, not live.
- One marker for all sessions: two sessions deliberately on different tickets overwrite
  each other.

## Manual install
Copy `skills/focus/SKILL.md` to `~/.claude/skills/focus/`, `hooks/check.py` to
`~/.claude/hooks/focus/check.py`, and add to `settings.json`:
```json
{"hooks": {
  "UserPromptSubmit": [{"hooks": [{"type": "command", "command": "python3 ~/.claude/hooks/focus/check.py", "timeout": 5}]}],
  "SessionStart": [{"matcher": "startup|resume|clear|compact", "hooks": [{"type": "command", "command": "python3 ~/.claude/hooks/focus/check.py", "timeout": 5}]}]
}}
```

## Licence
MIT.
