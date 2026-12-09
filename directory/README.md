# Densemble Core (v0.18.3)

Free demo of Densemble. A three-agent research team instructed not to invent: a coordinator for computational materials science (DFT and beyond), a literature verifier set up to resolve DOIs and report values with their conditions, and a scientific writing editor, under explicit rules against fabricated data.

This is the **free demo** (Core edition): three agents and five general skills, under Apache-2.0. You only need your own Claude plan. What the full edition adds is listed below.

## A research team you can teach
Densemble starts with specialists that are instructed to name their sources, state their assumptions and mark what they did not verify.
Then you make it yours: teach it your procedures, conventions and checks, **discuss them with the agents, and refine, replace or remove them as
your work changes**.

- **Starts from rules, not from scratch:** tested in an internal pilot (see Evaluation below).
- **Grows with your work:** teach a procedure once and reuse it.
- **You stay in control:** the agents propose, you decide. They are instructed not to publish or submit anything without you.


## The team
- **kohn** (`densemble-core:kohn`): coordinator and computational materials scientist: DFT and beyond, phonons, defects, transport, ML potentials; decides when to consult a colleague and reconciles the answers.
- **garfield** (`densemble-core:garfield`): literature search and verification: DOIs resolved, values reported with their conditions.
- **levi** (`densemble-core:levi`): scientific writing: manuscripts, supplementary information, referee replies.

Ask Claude to use `densemble-core:kohn`.
Skills (5): `literature-review`, `manuscript`, `visualization`, `scientific-python`, `new-skill`.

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
**This edition was not evaluated.** In an internal pilot of the complete team (version 0.6.0, 16 tasks, one run each, criteria written by the author) it met 59 of 59 criteria. Against the same model without the team it scored higher in 7 tasks, equal in 9 and lower in none. A language-model judge preferred it in 10, the other in 4 (2 ties: too few tasks to be conclusive), and counted similar numbers of false or unsourced statements (33 and 35). It uses more tokens. [Full results and limits](docs/EVALUATION.md).

## Documentation
- [Demo guide](docs/DEMO.md): which agent for what, skills, cost, limits.
- [The full edition](docs/FULL_EDITION.md): agents, tools, comparison with this demo.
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

Questions about the full edition: open an issue at https://github.com/fronzi/densemble-core/issues. Issues are public: do not include personal or confidential information.

## Rules the agents follow
The agents are instructed not to invent numbers, results or citations; they can still make mistakes. A value should be taken from a source they name, computed in
your project, or marked "not verified". Claims are labelled as evidence, calculation, hypothesis, conjecture or
proof. Nothing is published, pushed or submitted without you. Every result must be checked by a qualified person.

## What the plugin runs, reads and sends
- **Nothing runs.** The plugin has text files and an icon: no hook, script, server or telemetry.
- **The agents have no shell.** They read and edit files, search and fetch web pages with Claude's own tools, under your permission
  settings. They cannot run code, submit jobs, push or delete folders. Run the code they propose yourself.
- **Services that may receive data.** When you ask for a literature check, the agents send the search terms, titles or DOIs to
  Crossref (api.crossref.org), arXiv (export.arxiv.org), OpenAlex (api.openalex.org), Semantic Scholar (api.semanticscholar.org) or
  doi.org. A web search or page you ask for goes through Claude's web tools to the sites involved, for example publishers or software
  manuals. Agents are instructed never to send your identity or email. Do not put confidential text in a search.
- **Personal data.** The agents read the files you point to and public bibliographic records, which contain authors' names. The plugin has
  no service and retains nothing; at your request an agent can write such names into files of your project, for example a bibliography.
- **No persistent agent memory.** The repository https://github.com/fronzi/densemble-core also has a version for Claude Code with
  agent memory, a safety guard and a one-agent mode.

## Privacy, support, troubleshooting
Privacy policy: [PRIVACY.md](PRIVACY.md). Support: https://github.com/fronzi/densemble-core/issues. If an agent is not found, open a new session.

## Licence
Apache License 2.0: see `LICENSE` and `NOTICE`. "Densemble" is used as the project name; the licence does not grant rights to use the name for other products.

---
Generated from the Densemble sources. Do not edit these files by hand.
