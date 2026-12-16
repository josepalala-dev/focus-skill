#!/usr/bin/env bash
# Copies the skill and hook into ~/.claude and registers the hooks in settings.json (backup first).
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"; C="$HOME/.claude"
mkdir -p "$C/skills/focus" "$C/hooks/focus" "$C/focus"
cp "$here/skills/focus/SKILL.md" "$C/skills/focus/SKILL.md"
cp "$here/hooks/check.py" "$C/hooks/focus/check.py"
S="$C/settings.json"; [ -f "$S" ] || echo '{}' > "$S"
cp "$S" "$S.bak-focus"
python3 - "$S" <<'PY'
import json, sys
p = sys.argv[1]; s = json.load(open(p)); h = s.setdefault('hooks', {})
cmd = {"type": "command", "command": "python3 ~/.claude/hooks/focus/check.py", "timeout": 5}
def has(groups): return any(x.get('command') == cmd['command'] for g in groups for x in g.get('hooks', []))
ups = h.setdefault('UserPromptSubmit', [])
if not has(ups): ups.append({"hooks": [cmd]})
ss = h.setdefault('SessionStart', [])
if not has(ss): ss.append({"matcher": "startup|resume|clear|compact", "hooks": [cmd]})
json.dump(s, open(p, 'w'), indent=2)
PY
echo "Installed. Restart Claude Code (or open /hooks), then run: /focus PROJ-123 my goal"
