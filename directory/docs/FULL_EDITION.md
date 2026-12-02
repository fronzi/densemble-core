# The full edition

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

## Demo and full edition
| | Demo (this plugin) | Full edition |
|---|---|---|
| Agents | 3: kohn, garfield, levi | 10 |
| Skills | 5 | 15 |
| Coordinator consults | garfield, levi | all scientific agents, within the same budget (at most 3 consultations per request) |
| Round tables | no | yes, only on request |
| Slides (PDF, PPTX, LaTeX Beamer) | no | yes, only on request |
| HPC job scripts (PBS, Slurm) | no | yes, preparation only: no agent submits jobs |
| One-agent mode | no | yes |
| Agents can use the shell | no | yes, with a safety guard |
| Licence | Apache-2.0 | proprietary |

## How it is used
- **Default:** kohn answers alone, and consults a specialist only when the question leaves its domain.
- **Direct:** ask a specialist by name, for example "ask noether to check this derivation".
- **Round table:** on request, 2 to 4 agents assess the question independently, then criticise each other; kohn reports agreements and
  open disagreements. It costs many more tokens.
- **Slides:** faraday works alone, from existing results, for an audience you state.

## What was evaluated
The pilot in [EVALUATION.md](EVALUATION.md) is for the complete team at version 0.6.0. hopper was added later and was not evaluated.

## Availability
The full edition is not on sale yet.
