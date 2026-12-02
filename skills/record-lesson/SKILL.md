---
name: record-lesson
description: Use when the PI says "ricorda", "salva in memoria", "salva le lezioni" or "remember", or at the end of a calculation, analysis, literature search or writing task that produced a durable, reusable lesson (a converged parameter set, a code/version quirk, a failure mode and its fix, a PI preference). Writes it to the acting agent's persistent memory with provenance.
---

# Record a lesson in agent memory

**Owner:** every agent, writing to its own memory · **Consult:** —

Agent memory is how the team learns across sessions: it is reloaded at every invocation
(first 200 lines / 25 KB of `MEMORY.md`). It is *not* model training, and nothing in it is
automatically verified. Write carefully.

## What qualifies
- **Calculation recipe**: system class + code/version + parameters that converged + the test
  that showed convergence (e.g. "ENCUT 520 eV, Γ-centred 8×8×1, ΔE < 1 meV/atom vs 600 eV").
- **Failure mode → fix**: an error message, its real cause, the fix that worked.
- **Code/version quirk**: behaviour that contradicts the manual or changed between versions.
- **PI preference or decision**: how they want a thing done, and why.
- **Source reliability note** (garfield): which database or API is trustworthy for what.

## What does not qualify
Numbers without provenance, one-off results, anything already in `${CLAUDE_PLUGIN_ROOT}/knowledge/<agent>.md` or in
the repository, secrets or confidential data, speculation.

## Procedure
1. Write one file per lesson in `.claude/agent-memory/<agent>/<kebab-slug>.md`:
   ```markdown
   ---
   topic: <short title>
   date: <YYYY-MM-DD>
   status: verified | tentative
   provenance: <paths to inputs/outputs, job id, DOI, or "PI statement">
   ---
   <the lesson in 2–6 lines>
   **Why it matters:** <one line>
   **How to apply:** <one line; include limits of validity>
   ```
2. Add one line to `.claude/agent-memory/<agent>/MEMORY.md`: `- [topic](slug.md) — hook`.
3. Before writing, check for an existing entry on the same topic. Update it instead of
   duplicating. If new evidence contradicts an entry, correct it and note the date.
4. A lesson useful to another agent goes into *that* agent's memory as well, written by the
   acting agent and labelled `source: <agent>`.
5. Memory belongs to the current project. If the lesson is general and useful to every project,
   offer the PI to promote it: rewrite it generically (no data, numbers or details of the research)
   as a skill, knowledge entry or agent rule in `kohn-ensemble/` and follow
   `${CLAUDE_PLUGIN_ROOT}/docs/implementation/PROJECTS.md` §3. Never copy project memory into the master.
6. If `MEMORY.md` approaches 150 lines, propose consolidation to the PI. Never delete entries
   silently.
7. Tell the PI, in one line, what was saved and where.
