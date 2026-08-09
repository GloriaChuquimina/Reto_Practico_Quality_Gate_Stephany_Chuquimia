"""Quality gate — Reto práctico de Certificación 6.

Implementa las funciones marcadas con TODO. La suite en
tests/test_quality_gate.py valida cada una: cuando todo esté bien
implementado vas a ver 14 passed.

Regla del reto: no modifiques THRESHOLDS ni los tests.
"""

import json
import math

# Umbrales del curso (Día 1 + Día 2)
THRESHOLDS = {
    "flake_rate": 0.10,          # falla si >
    "defect_leakage": 0.12,      # falla si >
    "test_effectiveness": 0.85,  # falla si <
    "fairness_gap": 0.25,        # falla si >
    "psi": 0.25,                 # falla si >
}


def flake_rate(flaky_tests: int, total_tests: int) -> float:
    """Tests flaky / tests ejecutados.

    Caso borde: si total_tests es 0, devuelve 0.0
    """
    if total_tests == 0:
        return 0.0
    return flaky_tests / total_tests


def defect_leakage(prod_defects: int, total_defects: int) -> float:
    """Defectos en producción / defectos totales.

    Caso borde: si total_defects es 0 → 0.0
    """
    if total_defects == 0:
        return 0.0
    return prod_defects / total_defects


def test_effectiveness(defects_found_in_test: int, total_defects: int) -> float:
    """Defectos hallados en testing / defectos totales.

    Caso borde: si total_defects es 0 → 1.0
    """
    if total_defects == 0:
        return 1.0
    return defects_found_in_test / total_defects


def fairness_gap(approval_rates: dict[str, float]) -> float:
    """max(tasa) - min(tasa) entre regiones.

    Caso borde: 0 o 1 región → 0.0
    """
    if len(approval_rates) < 2:
        return 0.0
    rates = list(approval_rates.values())
    return max(rates) - min(rates)


def psi(expected_pct: list[float], actual_pct: list[float]) -> float:
    """PSI = Σ (actual − esperado) × ln(actual / esperado)

    Si algún valor es 0, se reemplaza por 0.0001.
    """
    total = 0.0
    for expected, actual in zip(expected_pct, actual_pct):
        expected = expected if expected > 0 else 0.0001
        actual = actual if actual > 0 else 0.0001
        total += (actual - expected) * math.log(actual / expected)
    return total


def quality_gate(metrics: dict[str, float]) -> dict:
    """Evalúa las 5 métricas contra THRESHOLDS."""
    checks = {
        "flake_rate": metrics["flake_rate"] <= THRESHOLDS["flake_rate"],
        "defect_leakage": metrics["defect_leakage"] <= THRESHOLDS["defect_leakage"],
        "test_effectiveness": metrics["test_effectiveness"] >= THRESHOLDS["test_effectiveness"],
        "fairness_gap": metrics["fairness_gap"] <= THRESHOLDS["fairness_gap"],
        "psi": metrics["psi"] <= THRESHOLDS["psi"],
    }
    return {
        "checks": checks,
        "passed": all(checks.values())
    }


if __name__ == "__main__":
    # Release de ejemplo (leakage roto: 0.14 > 0.12)
    release = {
        "flake_rate": flake_rate(18, 200),
        "defect_leakage": defect_leakage(28, 200),
        "test_effectiveness": test_effectiveness(172, 200),
        "fairness_gap": fairness_gap(
            {"north": 0.78, "south": 0.61, "east": 0.70, "west": 0.66}
        ),
        "psi": psi(
            [0.25, 0.25, 0.25, 0.25],
            [0.22, 0.24, 0.27, 0.27],
        ),
    }
    print(json.dumps(quality_gate(release), indent=2))