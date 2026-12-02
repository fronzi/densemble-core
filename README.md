![Kohn Ensemble](assets/logo.png)

# Kohn Ensemble Core (v0.16.6)

Free demo of Kohn Ensemble. A three-agent research team instructed not to invent: a coordinator for computational materials science (DFT and beyond), a literature verifier set up to resolve DOIs and report values with their conditions, and a scientific writing editor, under explicit rules against fabricated data.

This is the **free demo** (Core edition): three agents and seven general skills, under Apache-2.0. You only need your own Claude plan. What the full edition adds is listed below.

## Install
```bash
claude plugin marketplace add fronzi/kohn-ensemble-core
claude plugin install kohn-ensemble-core@kohn-ensemble-core
```
For a single session from a local copy: `claude --plugin-dir <path to this folder>`.

## The team
- **kohn** (`kohn-ensemble-core:kohn`): coordinator and computational materials scientist: DFT and beyond, phonons, defects, transport, ML potentials; decides when to consult a colleague and reconciles the answers.
- **garfield** (`kohn-ensemble-core:garfield`): literature search and verification: DOIs resolved, values reported with their conditions.
- **levi** (`kohn-ensemble-core:levi`): scientific writing: manuscripts, supplementary information, referee replies.

Start with `claude --agent kohn-ensemble-core:kohn`, or ask in any Claude Code session to use `kohn-ensemble-core:kohn`.
Skills (7): `literature-review`, `manuscript`, `visualization`, `record-lesson`, `new-skill`, `scientific-python`, `solo-mode`.

## How the agents work together
Ask kohn a question that needs both physics and sources, for example: *"Which functional should I use for the band gap of a transition-metal oxide? Write the methods paragraph with references."* kohn answers as a materials scientist, asks garfield to find and verify the references, asks levi to write the paragraph, and reconciles the three. References are expected with a resolved DOI, or marked as not verified.

## Three examples
1. **Physics plus sources (the team):** *"Use kohn: which exchange-correlation functional would you use for the band gap of
   bulk NiO, and why? Have garfield verify two references."*
2. **Reference check:** *"Use garfield: check that DOI 10.1103/PhysRevLett.77.3865 is the PBE paper, and give authors, year
   and title as registered."*
3. **Writing without inventing:** *"Use levi: turn this into two sentences for a Methods section, and mark anything that is
   missing: we relaxed the cell with PBE, cutoff 520 eV, forces below 0.01 eV/Angstrom."*

## Evaluation
**This edition was not evaluated.** Pilot of the complete team, version 0.6.0, against plain Claude Code (one repetition per
task, tasks written by the author, blind language-model judge).

**Where the team did better:** it met 59 of 59 pre-set criteria (plain Claude: 51.5); it scored higher in 7 of 16 tasks and lower in 0 (equal in 9); the judge preferred it in 10 tasks, plain Claude in 4, with 2 ties.

| Tasks | n | Criteria met, team | Criteria met, plain Claude | Preferred: team / plain / tie | False or unsourced statements: team / plain | Tokens, team / plain |
|---|---|---|---|---|---|---|
| All | 16 | 59/59 | 51.5/59 | 10 / 4 / 2 | 33 / 35 | 4.0× |
| Trap | 9 | 38/38 | 33.5/38 | 6 / 3 / 0 | 19 / 24 | 4.0× |
| Neutral | 6 | 17/17 | 15.5/17 | 3 / 1 / 2 | 11 / 7 | 5.6× |
| Team | 1 | 4/4 | 2.5/4 | 1 / 0 / 0 | 3 / 4 | 2.1× |

The difference in preference is not statistically significant, unsourced statements were not clearly reduced (on neutral
tasks there were more), and the token cost was several times higher. All limits: [docs/EVALUATION.md](docs/EVALUATION.md).

## Documentation
- [Demo guide](docs/DEMO.md): which agent for what, skills, cost, limits.
- [The full edition](docs/FULL_EDITION.md): agents, tools, comparison with this demo.
- [Tests](docs/TESTS.md): automatic tests and the live run of the examples.
- [Evaluation](docs/EVALUATION.md): comparison with plain Claude, with all limits.


## What the full edition adds (not included here)
**This plugin is a free demo** and works on its own. The full edition will be a paid product with a separate licence; it is not on sale yet, and none of the following is installed by this plugin.

The full edition: ten specialist agents for research groups in materials science, physics and chemistry, covering theory, chemistry, experiment, machine learning, scientific software, grants and slides, with DFT and HPC workflows. Like the demo, it runs on your own Claude plan.

**7 more agents**

| Agent | Domain |
|---|---|
| noether | theoretical physics and mathematics: derivations, proofs, symmetry, many-body formalism |
| pauling | organic, inorganic and quantum chemistry |
| fermi | experimental materials science: diffraction, spectroscopy, microscopy, uncertainty budgets |
| amaldi | grant, fellowship, compute and beamtime applications |
| turing | machine learning and Bayesian methods, ML potential training and validation, uncertainty |
| hopper | scientific software: Python research code, tests against known answers, numerics, performance, packaging |
| faraday | scientific slides for a stated audience (PDF, PPTX, LaTeX Beamer); called only on request |

**8 more skills and tools**

| Skill | What it does |
|---|---|
| cross-domain-roundtable | creative round table among the agents: ranked, falsifiable cross-domain ideas |
| dft-workflow | plan, check and analyse DFT and beyond-DFT calculations |
| hpc-schedulers | PBS and Slurm job scripts (preparation only), with a private profile of your own clusters |
| manuals-and-tools | match input files to the official manual of the installed code version |
| materials-databases | Materials Project, NOMAD, AFLOW, OQMD, JARVIS, C2DB, COD, with provenance |
| ml-research | machine-learning and Bayesian studies: splits, leakage, baselines, uncertainty |
| scientific-slides | audience-tailored slides in PDF, PPTX and LaTeX Beamer |
| theoretical-physics | derivations and proofs with explicit checks |

It also has round tables: several agents assess a question independently, then criticise each other.

Questions about the full edition: open an issue at https://github.com/fronzi/kohn-ensemble-core/issues. Issues are public: do not include personal or confidential information.

## Rules the agents follow
The agents are instructed not to invent numbers, results or citations; they can still make mistakes. A value should be taken from a source they name, computed in
your project, or marked "not verified". Claims are labelled as evidence, calculation, hypothesis, conjecture or
proof. Nothing is published, pushed or submitted without you. Every result must be checked by a qualified person.

## What the plugin runs, reads and sends
- **No server and no telemetry.** The plugin contains text files (agents, skills, knowledge links), two shell
  scripts (`scripts/guard.sh`, `scripts/solo-session.sh`) and small Python helpers that a skill runs when you ask
  (`skills/solo-mode/solo_session.py`). It sends nothing anywhere by itself.
- **The agents use Claude Code's own tools**, with your permission settings: reading and writing files in your
  project, running shell commands, and web search and fetch (for example to resolve DOIs on doi.org or to read
  official manuals). What they fetch depends on your requests.
- **Agent memory** is written as Markdown in your project, under `.claude/agent-memory/<agent>/`.
- **Safety guard.** A `PreToolUse` hook runs `scripts/guard.sh` before every Bash or Read call in the session
  (Claude's own calls too, not only those of these agents). It blocks HPC job
  submission and cancellation (`qsub`, `qdel`, `qalter`, `sbatch`, `scancel`), `git push`, `rm -rf`, and reading
  `.env`, `secrets/`, `*.pem`, `*.key` and SSH private keys. It reads only the tool call it is given and writes
  nothing. Switch it off with the plugin option `safety_guard` in `/config`.
- **Solo-mode hook.** A second `PreToolUse` hook runs `scripts/solo-session.sh` before every call to the Agent tool.
  It blocks the call only if the session switched solo mode on (a flag file
  `.claude/solo-sessions/<session process id>` in your project, created and removed by the `solo-mode` skill, with
  its own `.gitignore`). Otherwise it does nothing.

## Working with one agent (saves tokens)
In any session: *"solo mode here"* (or *"solo mode here as levi"*) and, from the next step, the agent works alone:
consultations are blocked in that session only. *"back to the team"* lifts the block at once. Change the model
with `/model`. To start a session that is solo from the beginning:
`claude --agent kohn-ensemble-core:<agent> --model sonnet --disallowedTools Agent`.

## Privacy, support, troubleshooting
Privacy policy: [PRIVACY.md](PRIVACY.md). Support: https://github.com/fronzi/kohn-ensemble-core/issues. If an agent is not found, run
`/reload-plugins` or open a new session; if a command is refused, check the safety guard above.

## Licence
Apache License 2.0: see `LICENSE` and `NOTICE`. "Kohn Ensemble" is used as the project name; the licence does not grant rights to use the name for other products.

---
Generated by `scripts/build_plugin.py` from the Kohn Ensemble sources. Do not edit these files by hand.
