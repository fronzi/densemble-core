# Templates

## module_template.py
```python
"""Zero-point energy from harmonic frequencies: a template for a small, testable research tool.

    python module_template.py 1000 1500 --json zpe.json

Copy this file, rename it, and replace the physics. Keep the structure: constants from scipy, units in
names, a pure function, a CLI built in main(argv), JSON output with assumptions, and a provenance record.
"""
from __future__ import annotations

import argparse, hashlib, json, platform, sys
from datetime import datetime, timezone

import numpy as np
from scipy import constants as C

CM1_TO_EV = C.h * C.c * 100.0 / C.e          # energy of 1 cm^-1 in eV (CODATA via scipy)


def zero_point_energy_eV(freq_cm1, imaginary="error"):
    """Harmonic zero-point energy, E_ZPE = (1/2) * sum_i h c nu_i, in eV.

    freq_cm1: wavenumbers in cm^-1. Imaginary modes are given as negative numbers (phonopy convention).
    imaginary: "error" (default) raises on a negative mode; "drop" ignores negative modes.
    """
    f = np.asarray(freq_cm1, dtype=float)
    if f.ndim != 1:
        raise ValueError("freq_cm1 must be a 1-D sequence")
    if np.isnan(f).any():
        raise ValueError("freq_cm1 contains NaN")
    if (f < 0).any():
        if imaginary == "error":
            raise ValueError(f"{int((f < 0).sum())} imaginary mode(s): structure not at a minimum")
        f = f[f >= 0]
    return 0.5 * CM1_TO_EV * float(np.sum(f))


def provenance(args, inputs=()):
    return {"tool": "zero_point_energy", "arguments": vars(args), "python": platform.python_version(),
            "numpy": np.__version__, "utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "inputs_sha256": {p: hashlib.sha256(open(p, "rb").read()).hexdigest() for p in inputs}}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("freq_cm1", nargs="+", type=float, help="harmonic wavenumbers in cm^-1")
    ap.add_argument("--drop-imaginary", action="store_true", help="ignore negative (imaginary) modes")
    ap.add_argument("--json", help="write the result and its assumptions to this file")
    a = ap.parse_args(argv)
    zpe = zero_point_energy_eV(a.freq_cm1, "drop" if a.drop_imaginary else "error")
    print(f"ZPE = {zpe:.6f} eV")
    if a.json:
        out = {"zpe_eV": zpe, "n_modes": len(a.freq_cm1),
               "assumptions": ["harmonic approximation", "imaginary modes " + ("dropped" if a.drop_imaginary else "rejected")],
               "provenance": provenance(a)}
        with open(a.json, "x") as fh:                 # "x": never overwrite an earlier result
            json.dump(out, fh, indent=2)
    return 0


if __name__ == "__main__":
    sys.exit(main())
```

## test_template.py
```python
"""Tests for module_template.py, one per level of the scientific-python skill. Run: pytest -q"""
import importlib.util, json
from pathlib import Path

import numpy as np
import pytest
from scipy import constants as C

spec = importlib.util.spec_from_file_location("tool", Path(__file__).with_name("module_template.py"))
tool = importlib.util.module_from_spec(spec); spec.loader.exec_module(tool)


# Level 1: unit tests and edge cases
def test_empty_input_gives_zero():
    assert tool.zero_point_energy_eV([]) == 0.0


def test_bad_input_is_rejected():
    for bad in ([np.nan], [[1.0, 2.0]]):
        with pytest.raises(ValueError):
            tool.zero_point_energy_eV(bad)


def test_imaginary_modes_rejected_by_default_and_dropped_on_request():
    with pytest.raises(ValueError, match="imaginary"):
        tool.zero_point_energy_eV([-50.0, 1000.0])
    assert tool.zero_point_energy_eV([-50.0, 1000.0], "drop") == tool.zero_point_energy_eV([1000.0])


# Level 2: properties (additivity and linear scaling); hypothesis is optional
def test_additive_and_linear():
    rng = np.random.default_rng(0)
    a, b = rng.uniform(10, 4000, 7), rng.uniform(10, 4000, 5)
    np.testing.assert_allclose(tool.zero_point_energy_eV(np.r_[a, b]),
                               tool.zero_point_energy_eV(a) + tool.zero_point_energy_eV(b), rtol=1e-12)
    np.testing.assert_allclose(tool.zero_point_energy_eV(3 * a), 3 * tool.zero_point_energy_eV(a), rtol=1e-12)


# Level 3: known answer (validation: nothing fitted). One mode of 1 cm^-1 -> (1/2) h c (100 m^-1), in eV.
def test_single_mode_matches_codata():
    expected = 0.5 * C.h * C.c * 100.0 / C.e
    np.testing.assert_allclose(tool.zero_point_energy_eV([1.0]), expected, rtol=1e-12)
    np.testing.assert_allclose(expected, 6.1992e-5, rtol=1e-4)    # independent order-of-magnitude check


# Level 4 (regression on a real output file) needs data from the PI: add it when available, never invent it.


def test_cli_writes_json_and_never_overwrites(tmp_path):
    out = tmp_path / "zpe.json"
    assert tool.main(["1000", "--json", str(out)]) == 0
    data = json.loads(out.read_text())
    assert data["zpe_eV"] > 0 and "provenance" in data
    with pytest.raises(FileExistsError):
        tool.main(["1000", "--json", str(out)])
```
