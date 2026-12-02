#!/bin/sh
# Kohn Ensemble safety guard (PreToolUse hook). Blocks what the repository install denies in
# .claude/settings.json: HPC job submission/cancellation, git push, recursive forced deletion, and reading
# secret files. Exit code 2 blocks the call and shows the reason to Claude. Switch off with the plugin
# option `safety_guard` (exported as CLAUDE_PLUGIN_OPTION_SAFETY_GUARD).
[ "${CLAUDE_PLUGIN_OPTION_SAFETY_GUARD:-true}" = "false" ] && exit 0
input=$(cat)
block() { echo "Kohn Ensemble safety guard: $1 The user must do this themselves." >&2; exit 2; }
cmd=$(printf '%s' "$input" | tr '\n' ' ')
case "$cmd" in
  *'"tool_name":"Bash"'*|*'"tool_name": "Bash"'*)
    printf '%s' "$cmd" | grep -Eq '(^|[^[:alnum:]_-])(qsub|qdel|qalter|sbatch|scancel)([^[:alnum:]_-]|$)' \
      && block "submitting, changing or cancelling HPC jobs is not allowed for agents."
    printf '%s' "$cmd" | grep -Eq 'git[[:space:]]+(subtree[[:space:]]+)?push' \
      && block "git push is not allowed for agents."
    printf '%s' "$cmd" | grep -Eq 'rm[[:space:]]+(-[[:alpha:]]*r[[:alpha:]]*f|-[[:alpha:]]*f[[:alpha:]]*r|-r[[:space:]]+-f|-f[[:space:]]+-r)' \
      && block "recursive forced deletion (rm -rf) is not allowed for agents." ;;
  *'"tool_name":"Read"'*|*'"tool_name": "Read"'*)
    printf '%s' "$cmd" | grep -Eq '"file_path"[[:space:]]*:[[:space:]]*"[^"]*(/\.env(\.[^"/]*)?|/secrets/[^"]*|\.pem|\.key|/id_rsa[^"/]*|/id_ed25519[^"/]*)"' \
      && block "reading secret files (keys, .env, secrets/) is not allowed." ;;
esac
exit 0
