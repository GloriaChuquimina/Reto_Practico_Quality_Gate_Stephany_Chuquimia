"""Suite de tests del Quality Gate — Reto práctico Certificación 6."""

import math
import pytest
from src.quality_gate import (
    flake_rate,
    defect_leakage,
    test_effectiveness as calc_test_effectiveness,
    fairness_gap,
    psi,
    quality_gate,
)


def test_flake_rate_normal():
    assert flake_rate(9, 100) == pytest.approx(0.09)


def test_flake_rate_zero_total():
    assert flake_rate(5, 0) == 0.0


def test_flake_rate_zero_flaky():
    assert flake_rate(0, 50) == 0.0


def test_defect_leakage_normal():
    assert defect_leakage(4, 25) == pytest.approx(0.16)


def test_defect_leakage_zero_total():
    assert defect_leakage(3, 0) == 0.0


def test_defect_leakage_zero_prod():
    assert defect_leakage(0, 20) == 0.0


def test_effectiveness_normal():
    assert calc_test_effectiveness(17, 20) == pytest.approx(0.85)


def test_effectiveness_zero_total():
    assert calc_test_effectiveness(0, 0) == 1.0


def test_effectiveness_perfect():
    assert calc_test_effectiveness(30, 30) == 1.0


def test_fairness_gap_normal():
    assert fairness_gap({"north": 0.80, "south": 0.55}) == pytest.approx(0.25)


def test_fairness_gap_one_region():
    assert fairness_gap({"north": 0.70}) == 0.0


def test_fairness_gap_empty():
    assert fairness_gap({}) == 0.0


def test_psi_identical():
    assert psi([0.5, 0.5], [0.5, 0.5]) == pytest.approx(0.0)


def test_psi_with_zeros():
    result = psi([0.0, 1.0], [0.1, 0.9])
    assert isinstance(result, float)
    assert not math.isnan(result)


def test_quality_gate_all_pass():
    metrics = {
        "flake_rate": 0.05,
        "defect_leakage": 0.10,
        "test_effectiveness": 0.90,
        "fairness_gap": 0.20,
        "psi": 0.15,
    }
    result = quality_gate(metrics)
    assert result["passed"] is True
    assert all(result["checks"].values())


def test_quality_gate_blocks_on_leakage():
    metrics = {
        "flake_rate": 0.05,
        "defect_leakage": 0.14,
        "test_effectiveness": 0.90,
        "fairness_gap": 0.20,
        "psi": 0.15,
    }
    result = quality_gate(metrics)
    assert result["passed"] is False
    assert result["checks"]["defect_leakage"] is False
    assert result["checks"]["flake_rate"] is True