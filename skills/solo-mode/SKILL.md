---
name: solo-mode
description: Use when the PI asks to work with one agent only inside the current session, to save tokens, or to switch back to the whole team — "modalità solo", "solo qui", "in questa sessione", "solo come <agente>", "un agente solo", "senza consultare altri", "risparmia token", "solo mode", "solo mode here", "back to the team", "torna alla squadra", "riattiva il team", "che modalità è attiva". Blocks consultations in this session only, at once, and lifts the block at once; the current agent can take on another agent's role.
---

# Solo mode in this session (one agent, no consultations)

**Owner:** the agent the PI is talking to · **Consult:** —

From the next step, this session cannot consult other agents: the plugin's `PreToolUse` hook blocks the Agent tool
while a flag named after this session exists (`.claude/solo-sessions/<CLAUDE_PID>` in the project, with its own
`.gitignore`). Other sessions are not affected. The PI's request is the approval: say in one line what will change.

## Steps
1. On: `python3 ${CLAUDE_PLUGIN_ROOT}/skills/solo-mode/solo_session.py on --agent <name>` (default: your own agent name, without prefix).
2. If the PI named a different agent, **Read `${CLAUDE_PLUGIN_ROOT}/agents/<name>.md` and follow its instructions as your role
   for the rest of this session** (competence, method, output; ignore its consulting section, consultations are now
   blocked). Say: "I am now working as <name> in this session; tools and permissions are those of the session."
   If the PI named a model, tell them to type `/model <model>`: you cannot change it.
3. Off ("torna alla squadra"): `python3 ${CLAUDE_PLUGIN_ROOT}/skills/solo-mode/solo_session.py off`. Status: `... status`.

## Notes
- In solo mode you also cannot use Explore: search files yourself with Grep/Glob.
- To start a session that is solo from the beginning, on a chosen model, the PI can launch
  `claude --agent <plugin>:<name> --model <model> --disallowedTools Agent` (terminal).
