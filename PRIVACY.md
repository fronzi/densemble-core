# Privacy policy — Kohn Ensemble Core

Effective 2026-12-02.

- **What the plugin's author receives:** nothing. The plugin has no server, account, telemetry or analytics.
- **What it stores:** on your computer only. Agents may write notes to `.claude/agent-memory/<agent>/` in your project;
  the solo-mode skill writes a small flag file in `.claude/solo-sessions/`. Delete them whenever you like. Nothing
  is kept elsewhere by the plugin, so there is no retention period.
- **What leaves your computer:** your conversation is processed by Claude under your agreement with Anthropic. When
  you ask for a literature or documentation check, the agents use Claude Code's web tools or shell commands to query
  public services (for example doi.org, Crossref, arXiv); those services see the query.
- **Hooks:** `scripts/guard.sh` and `scripts/solo-session.sh` read the pending tool call on your computer, and neither store
  nor send it.
- **Questions:** open an issue at https://github.com/fronzi/kohn-ensemble-core/issues (do not include private data).
