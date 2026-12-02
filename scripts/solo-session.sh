#!/bin/sh
# Kohn Ensemble in-session solo mode (PreToolUse hook on the Agent tool). The skill solo-mode writes
# <project>/.claude/solo-sessions/<CLAUDE_PID>; while that file exists for the running session, consultations of other
# agents are blocked (exit 2). Other sessions are not affected. Reads nothing else and writes nothing.
cat >/dev/null
[ -f "${CLAUDE_PROJECT_DIR:-.}/.claude/solo-sessions/${CLAUDE_PID:-none}" ] && {
  echo "Solo mode is on in this session (skill solo-mode): consultations are disabled. Answer yourself, or ask to return to the team (torna alla squadra)." >&2
  exit 2
}
exit 0
