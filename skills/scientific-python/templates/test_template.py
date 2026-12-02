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


@pytest.mark.parametrize("bad", [[np.nan], [[1.0, 2.0]]])
def test_bad_input_is_rejected(bad):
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
