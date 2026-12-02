---
name: visualization
description: Use whenever creating or revising a scientific figure or plot — two styles from the same data, publication quality, caveats, render-and-inspect check.
---

# Scientific visualization skill

**Owner:** all agents · **Consult:** levi (captions)

For every plot create two outputs from the same canonical data:
- A: classical editorial style
- B: contemporary visual style

Verify physical units, axis definitions, legends, accessible contrast, uncertainty and honest scales. Never add smoothing, interpolation or transformations without disclosure. Produce reusable Python code, source data manifest, PDF/SVG/PNG exports when feasible and a QA checklist. The PI chooses the preferred design. Publishing a template to a shared repository is a separate approval-gated workflow.

## PI standing rules (from the PI's global instructions)
- Publication quality by default: vector PDF plus PNG, one consistent palette and style per project, every axis labelled with units.
- **Always render the PNG and look at it (Read tool) before calling a figure done.** Overlapping labels are the most common defect and are invisible from the code.
- Every figure ships its caveats, on the figure or in a companion `<figure>_caveats.md`, kept current when the numbers change.
- No number enters a figure unless it was computed in the project or fetched from a cited source.
