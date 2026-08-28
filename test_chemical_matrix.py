"""
Unit tests for the ChemSafe-Sense Chemical Hazard Matrix and Sensor Detection Evaluation.
"""

import pytest
from backend.chemical_matrix import (
    get_chemical_info,
    get_all_chemicals,
    evaluate_sensor_detection_efficacy,
    CHEMICAL_DATABASE
)

def test_chemical_lookup_by_code():
    h2so4 = get_chemical_info("CHEM-H2SO4")
    assert h2so4 is not None
    assert "Sulfuric Acid" in h2so4["name"]
    assert h2so4["formula"] == "H2SO4"
    assert h2so4["cas_number"] == "7664-93-9"
    assert h2so4["nfpa"]["health"] == 3
    assert h2so4["nfpa"]["special"] == "W"

def test_chemical_lookup_by_name_and_formula():
    acetone = get_chemical_info("acetone")
    assert acetone is not None
    assert acetone["cas_number"] == "67-64-1"

    hcl = get_chemical_info("HCL")
    assert hcl is not None
    assert "Hydrochloric Acid" in hcl["name"]

def test_all_chemicals_count():
    chemicals = get_all_chemicals()
    assert len(chemicals) >= 7
    codes = [c["id"] for c in chemicals]
    assert "CHEM-H2SO4" in codes
    assert "CHEM-ACETONE" in codes
    assert "CHEM-NAOH" in codes
    assert "CHEM-TOLUENE" in codes

def test_sensor_efficacy_evaluation():
    # Sulfuric acid (high dielectric, ionic) -> Resistive should be EXCELLENT
    res_eval = evaluate_sensor_detection_efficacy("CHEM-H2SO4", "resistive")
    assert res_eval["efficacy"] == "EXCELLENT"
    assert res_eval["score"] >= 90

    # Toluene (non-polar hydrocarbon) -> Resistive should be POOR, Optical should be EXCELLENT
    tol_res = evaluate_sensor_detection_efficacy("CHEM-TOLUENE", "resistive")
    assert tol_res["efficacy"] == "POOR"
    assert tol_res["score"] <= 30

    tol_opt = evaluate_sensor_detection_efficacy("CHEM-TOLUENE", "optical")
    assert tol_opt["efficacy"] == "EXCELLENT"
    assert tol_opt["score"] >= 95
