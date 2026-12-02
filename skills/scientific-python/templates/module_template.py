#!/usr/bin/env python3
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
