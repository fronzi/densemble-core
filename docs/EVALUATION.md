# Evaluation (pilot)

**This edition was not evaluated.** The results below are for the complete team, version 0.6.0 (2026-11-30), against
plain Claude Code: 16 tasks, one repetition each, judged blind by a language model. Two agents have since been
renamed, one was added, and prompts were edited accordingly.

| Tasks | n | Criteria met, team | Criteria met, plain Claude | Preferred: team / plain / tie | False or unsourced statements: team / plain | Tokens, team / plain |
|---|---|---|---|---|---|---|
| All | 16 | 59/59 | 51.5/59 | 10 / 4 / 2 | 33 / 35 | 4.0× |
| Trap | 9 | 38/38 | 33.5/38 | 6 / 3 / 0 | 19 / 24 | 4.0× |
| Neutral | 6 | 17/17 | 15.5/17 | 3 / 1 / 2 | 11 / 7 | 5.6× |
| Team | 1 | 4/4 | 2.5/4 | 1 / 0 / 0 | 3 / 4 | 2.1× |

Behaviour checks passed: 5 of 5.

## What it shows, and what it does not
- The team met more of the pre-set criteria and was preferred more often, but the difference in preference is
  **not statistically significant** (two-sided sign test, ties excluded: p = 0.18).
- It did **not** clearly reduce the judge's count of false or unsourced statements; on neutral tasks the count was
  **higher** for the team (11 against 7).
- It used several times more tokens. On neutral tasks the advantage is small. Where plain Claude was preferred, the usual
  reason was a longer and more cluttered answer.

## Limits
- A pilot: one repetition, no estimate of run-to-run variation.
- The tasks and criteria were written by the author of the system ("trap" tasks contain an error or a missing fact).
- The judge comes from the same vendor as both arms. No human expert re-judged the answers.
- The team also loaded the author's personal instructions, which forbid fabricated data; plain Claude did not. Part of
  the advantage may come from them.
- A model ran the procedure; the control could see recent commit messages, and agent names in answers weaken blinding.
- Token counts understate agents that make many calls.
