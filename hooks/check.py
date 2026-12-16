#!/usr/bin/env python3
"""focus hook: keep one ticket in focus across Claude Code sessions.

Cheap by design: exits at once when no marker exists, does one regex match,
and warns only once per other ticket per session.

Env (optional):
  FOCUS_DIR       state folder            (default ~/.claude/focus)
  FOCUS_PREFIXES  regex for ticket prefix (default [A-Z][A-Z0-9]+, so PROJ-123)
"""
import json, os, re, sys

D = os.path.expanduser(os.environ.get('FOCUS_DIR', '~/.claude/focus'))
M = os.path.join(D, 'current.json')
PREFIX = os.environ.get('FOCUS_PREFIXES', r'[A-Z][A-Z0-9]+')

try:
    if not os.path.exists(M):
        sys.exit(0)
    ev = json.load(sys.stdin)
    cur = json.load(open(M))
    tid = cur.get('ticket', '')
    sid = ev.get('session_id', 'x')

    if ev.get('hook_event_name') == 'SessionStart':
        print(f"[focus] Current ticket: {tid} - {cur.get('goal', '')} (set {cur.get('set', '?')}). "
              f"Is this session about it? /focus <ticket> to switch, /focus park to park.")
        sys.exit(0)

    found = set(re.findall(rf'\b(?:{PREFIX})-\d+\b', ev.get('prompt', '')))
    other = {t for t in found if t != tid}
    if not other:
        sys.exit(0)

    S = os.path.join(D, f'warned-{sid}.json')
    seen = set(json.load(open(S))) if os.path.exists(S) else set()
    new = other - seen
    if not new:
        sys.exit(0)
    json.dump(sorted(seen | new), open(S, 'w'))
    print(f"[focus] Focus is {tid} but this message mentions {', '.join(sorted(new))}. "
          f"Tell the user in one line and ask: switch (/focus <ticket>) or park? "
          f"Do not mix the tickets. Say this only once.")
except Exception:
    sys.exit(0)
