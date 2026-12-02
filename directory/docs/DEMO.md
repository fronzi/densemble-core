# Demo guide (Kohn Ensemble Core)

Three agents for research in computational materials science. They assist a researcher; a qualified person must check
every result.

## Start
1. Install the plugin from the directory, then open a new session.
2. Ask *"use kohn: ..."*.

## Which agent for what
| You want | Ask | Example |
|---|---|---|
| An answer on DFT, phonons, defects, transport | kohn | "Use kohn: how do I converge k-points for a metal slab?" |
| A reference, a DOI, a reported value with its conditions | garfield | "Use garfield: find and verify two papers on DFT+U for NiO." |
| A paragraph, a caption, a referee reply | levi | "Use levi: shorten this abstract without changing any number." |
| Physics, sources and text together | kohn | kohn consults garfield and levi when the question needs them |

## Skills
| Skill | Use |
|---|---|
| literature-review | search, verify and tabulate sources |
| manuscript | draft, revise and check a manuscript |
| visualization | figures in two styles from the same data |
| scientific-python | research code with tests against known answers |
| new-skill | teach a new procedure |

## Cost
Each consultation starts a new context and uses more tokens. For simple questions ask one agent by name.

## Limits
- Agents can be wrong. They are instructed to mark what they did not verify; check it.
- Literature checks need web access. Paywalled papers cannot be read: the agent should say so.
- Agents have no shell in this edition: run the code they propose yourself.
- This edition was not part of the evaluation: see [EVALUATION.md](EVALUATION.md).
