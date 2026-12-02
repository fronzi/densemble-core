# Tests of the demo

## Automatic tests
`python3 -m unittest discover -s tests -v` (Python 3.9 or later, no packages). They check the files and the two hook scripts. They
do **not** check the quality of scientific answers.

| Checked | How |
|---|---|
| Manifest, licence, privacy policy, the three agents | files read and parsed |
| Safety guard | the script is run on commands that must be blocked and on commands that must pass |
| Solo mode | the hook blocks only the session that switched it on, and lifts the block |
| Documentation | the evaluation table includes the unfavourable results; the README lists the full edition as not included |

## Live run of the three README examples
2026-12-02, one run each, Sonnet, plugin version 0.16.0. Read by the author's assistant, not by an independent expert.

| Example | What happened | Estimated cost (USD) |
|---|---|---|
| kohn and garfield: functional for the NiO gap | kohn consulted garfield; two references returned with DOIs. garfield said it could not read one of them (closed access) and marked its values as second-hand | 0.60 |
| garfield: is this DOI the PBE paper? | confirmed from the Crossref record, and reported a 1997 erratum. Its shell commands were refused, and it said so | 0.34 |
| levi: two Methods sentences | used only the three values given, marked everything else as not specified. The result is too cluttered to use as it is | 0.23 |

One run per example does not measure reliability. For the comparison with plain Claude see [EVALUATION.md](EVALUATION.md).
