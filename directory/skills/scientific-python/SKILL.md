---
name: scientific-python
description: Use when writing, reviewing, testing, speeding up or packaging Python research code that will be reused, shared or published — pure logic separated from I/O, tests against known answers, numerical checks (units, dtype, tolerances), profiling before optimising, pinned environments, CLI with JSON output and provenance. Includes module and test templates.
---

# Scientific Python

**Owner:** kohn · **Used by:** every agent that writes code

Correct first, then clear, then fast. Follow the steps in order; say which ones you skipped and why.

## 1. Interface
- Write down inputs, outputs and **units** before any code. Put units in names (`energy_eV`, `freq_cm1`)
  or use pint. State coordinate conventions (Direct/Cartesian), spin channels, sign conventions.
- Look for an existing tool first (project `src/`, the PI's libraries, pymatgen/ASE/phonopy/SciPy).
  Do not reimplement them.

## 2. Structure
- Pure functions (compute and return) separated from reading, writing and plotting.
- Nothing runs at import time; `main(argv=None)` builds an argparse CLI; `if __name__ == "__main__": main()`.
- No hard-coded paths, species, columns or API keys. Keys come from the environment (`MP_API_KEY`).
- Start from the module template in `templates.md`.

## 3. Tests (start from the test template in `templates.md`)
Four levels. A tool is not "validated" until level 3 passes.
1. **Unit:** small inputs, edge cases (empty, NaN, a single atom, spin-polarised vs not).
2. **Properties:** invariances and identities (additivity, symmetry, scaling, conservation).
   Use hypothesis when it is installed.
3. **Known answer:** an analytic or published case, compared with a stated tolerance.
   Say whether it is a validation (nothing fitted) or a calibration (something fitted).
4. **Regression:** a real output file from the PI or a licensed public test file, never invented
   data. Record its source in `tests/fixtures/README.md`.
Tests of the logic must run in seconds, separately from any expensive calculation.

## 4. Numerical checks
- Tolerances: `numpy.testing.assert_allclose(..., rtol=, atol=)` with a reason for the values. Never use `==`
  on floats.
- dtype and precision: float64 unless there is a measured reason; watch cancellation (`expm1`, `log1p`,
  `math.fsum`, log-sum-exp) and ill-conditioned linear algebra (check `numpy.linalg.cond`).
- Seeds: `numpy.random.default_rng(seed)`, with the seed recorded in the output.
- Constants from `scipy.constants` (CODATA), not typed by hand.
- Check one result by hand or against an independent route (a different formula, code or library).

## 5. Performance
1. Measure first (`time.perf_counter`, `python -m cProfile -s cumtime`, line_profiler) on a realistic input.
2. Vectorise with NumPy. 3. Only then Numba, JAX or Cython. 4. Parallelise last (multiprocessing,
   joblib, mpi4py, dask). Report the speed-up on the same input, together with a check that the result
   did not change.

## 6. Environment and packaging
- `pyproject.toml` with the dependencies the code really imports; a lockfile (uv or conda-lock) for
  published results. Record `python --version` and package versions in the provenance.
- Installing packages or changing an environment needs the PI's approval: prepare the command.

## 7. Outputs
- `--json out.json` with numbers whose units are in the key names and the assumptions they depend on.
- A provenance file next to each output: tool, version, git commit if any, arguments, SHA-256 of the
  inputs, UTC time. Output directories are append-only: never overwrite earlier results.
- Figures follow the `visualization` skill (two styles, PDF + PNG, render and look).

## 8. Reviewing someone else's code
Check, in this order: wrong results (units, signs, indexing, off-by-one, silent broadcasting, integer
division, mutable default arguments, NaN propagation); hidden state (globals, notebook cell order);
hard-coded paths and secrets; missing tests for the numbers that matter; performance last.
Report each finding with file:line, why it is wrong, and a minimal fix. Never change a numerical result
silently: show old vs new values.

## 9. Delivery report (≤ 300 words)
What the code does; how it was tested (levels 1–4, validation or calibration); what was **not** tested;
performance if measured; open risks; how to run it (one command).
