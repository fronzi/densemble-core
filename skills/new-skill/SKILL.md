---
name: new-skill
description: Use when the PI asks to teach the team a new procedure or workflow ("crea una skill", "insegna agli agenti come…", "make this repeatable"), or when the same multi-step procedure has been explained more than once. Creates or revises a Claude Code skill in .claude/skills/.
---

# Create or revise a skill

**Owner:** kohn (or the agent whose domain it is) · **Consult:** the domain agent for content

A skill is a reusable procedure. Only its `description` sits in context permanently. The body
is loaded only when the skill is used, so skills are the cheapest way to add capability.
Use memory (`record-lesson`) for facts, and a skill for *how to do* something.

## Procedure
1. **Scope it.** One procedure per skill. Name: lowercase, digits and hyphens
   (e.g. `gw-convergence`, `xps-fitting`, `arc-initiate-proposal`).
2. **Check for overlap** with existing skills in `.claude/skills/`. Prefer extending one.
3. **Choose where it goes:** `.claude/skills/<name>/` in the user's project.
   **Write `.claude/skills/<name>/SKILL.md`:**
   ```markdown
   ---
   name: <name>
   description: Use when <trigger situations, with the words the PI would actually use>. <what it produces>.
   ---
   # <Title>
   **Owner:** <agent> · **Consult:** <agents>
   ## Inputs
   ## Procedure   (numbered, concrete: commands, parameters, checks, stop points)
   ## Validation  (benchmark with a known answer; what would falsify the result)
   ## Output
   ## Limits and approvals
   ```
   - The description decides when the skill fires: make it specific.
   - Every number or rule must come from the PI, a computed result in the project, or a
     verified source (cite it). Never write recalled numbers.
   - Put long reference material (tables, templates, scripts) in extra files in the same folder
     and link them from SKILL.md. They are read only when needed.
4. **Validate:** the YAML frontmatter must parse.
5. **Show the PI the new file** and say which agents will use it. A skill changes future
   behaviour, so it needs the PI's approval (team rule 1).
6. A new skill is available from the next agent invocation; a running session may need a restart.
