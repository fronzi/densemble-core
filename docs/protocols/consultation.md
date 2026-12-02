# Inter-agent consultation protocol (resource-aware)

Goal: the quality of a full panel at close to the cost of a single agent.
A consultation costs one fresh context: the subagent's system prompt, the team rules,
your brief, and the subagent's own tool calls. Consult only when the expected gain is
larger than that cost.

## 1. When to work alone (default)
- The question is inside your own domain.
- The cross-domain part is minor and you can state it with an explicit caveat.
- The PI asked for a quick answer.

## 2. When to consult
- A correctness risk in a domain that is not yours (e.g. a writing claim about GW
  convergence → `kohn`).
- A source is needed: delegate to `garfield` instead of searching yourself (cheaper model,
  and a single verification point).
- The PI explicitly asks for another agent's view.

## 3. Budget (hard limits unless the PI overrides)
| Parameter | Limit |
|---|---|
| Consultations per PI request (whole tree) | 3 |
| Parallel consultations launched at once | 3 |
| Nesting depth | main → specialist → peer (enforced: `CLAUDE_CODE_MAX_SUBAGENT_SPAWN_DEPTH=2`) |
| Brief length | ≤ 250 words |
| Reply length | ≤ 600 words, plus code/inputs/tables |
| Same question to two agents | only for high-stakes decisions, with the reason stated |

Never consult the agent that consulted you (no ping-pong). Follow-ups to an agent
already consulted go through `SendMessage` to its id. This reuses its context and is
much cheaper than spawning it again.

## 4. Brief format (what the caller sends)
```
TO: <agent>        FROM: <agent>        TASK: <one line>
QUESTION: <one precise, answerable question>
CONTEXT: <only the facts needed; file paths instead of pasted content>
CONSTRAINTS: <method/system/deadline/length>
RETURN: <exact deliverable, e.g. "verified DOIs + values with conditions, table">
```

## 5. Reply format (what the consultant returns)
```
ANSWER: <direct answer first>
CLAIMS: <each labelled evidence|calculation|hypothesis|conjecture|proof, with source>
LIMITATIONS: <what was not checked>
CONSULT: <optional: agent + question, if more input is needed but you could not spawn>
```

## 6. When a subagent cannot spawn
At the depth limit, or for `garfield`, which has no `Agent` tool by design, return a
`CONSULT:` block. The caller (usually `kohn`) decides whether to route it.

## 8. Cost hygiene
- Pass file paths, not file contents. Let the consultant read only what it needs.
- Use `Explore` to sweep the repository instead of reading many files in the main context.
- Fetch the specific manual page (WebFetch) instead of downloading whole manuals into context.
- Per-agent models are set in each agent's frontmatter. The PI can force all subagents to
  one model with `CLAUDE_CODE_SUBAGENT_MODEL`.

Round tables are not part of this edition.
