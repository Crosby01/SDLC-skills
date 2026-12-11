"""Regression tests for SLO approval and attainment evidence contracts."""
from __future__ import annotations
import copy
import unittest
from pathlib import Path
import yaml
from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[1]
def load(name):
    return yaml.safe_load((ROOT / name).read_text(encoding="utf-8"))

OBJECTIVE = load("schemas/service-objective.schema.yaml")
OBJECTIVE_EXAMPLE = load("evaluations/schema-examples/service-objective.example.yaml")
ATTAINMENT = load("schemas/slo-attainment.schema.yaml")
ATTAINMENT_EXAMPLE = load("evaluations/schema-examples/slo-attainment.example.yaml")
OV = Draft202012Validator(OBJECTIVE, format_checker=FormatChecker())
AV = Draft202012Validator(ATTAINMENT, format_checker=FormatChecker())

class SloGovernanceTests(unittest.TestCase):
    def test_proposed_objective_is_valid(self):
        self.assertEqual(list(OV.iter_errors(OBJECTIVE_EXAMPLE)), [])
    def test_active_without_target_is_rejected(self):
        r=copy.deepcopy(OBJECTIVE_EXAMPLE); r["status"]="active"; r.pop("target")
        self.assertTrue(list(OV.iter_errors(r)))
    def test_active_without_approval_is_rejected(self):
        r=copy.deepcopy(OBJECTIVE_EXAMPLE); r["status"]="active"; r["target"]["target_type"]="internal_objective"
        self.assertTrue(list(OV.iter_errors(r)))
    def test_active_with_proposed_target_type_is_rejected(self):
        r=copy.deepcopy(OBJECTIVE_EXAMPLE); r["status"]="active"; r["target"].update({"approved_by":"owner","approved_at":"2026-12-11T19:00:00Z"})
        self.assertTrue(list(OV.iter_errors(r)))
    def test_active_with_approval_is_valid(self):
        r=copy.deepcopy(OBJECTIVE_EXAMPLE); r["status"]="active"; r["target"].update({"target_type":"internal_objective","approved_by":"owner","approved_at":"2026-12-11T19:00:00Z"})
        self.assertEqual(list(OV.iter_errors(r)), [])
    def test_sli_requires_event_population(self):
        r=copy.deepcopy(OBJECTIVE_EXAMPLE); r["sli"].pop("total_event_population")
        self.assertTrue(list(OV.iter_errors(r)))
    def test_attainment_example_is_valid(self):
        self.assertEqual(list(AV.iter_errors(ATTAINMENT_EXAMPLE)), [])
    def test_attainment_requires_evidence_reference(self):
        r=copy.deepcopy(ATTAINMENT_EXAMPLE); r["evidence_refs"]=[]
        self.assertTrue(list(AV.iter_errors(r)))
    def test_attainment_requires_measurement_query(self):
        r=copy.deepcopy(ATTAINMENT_EXAMPLE); r.pop("measurement_query")
        self.assertTrue(list(AV.iter_errors(r)))
    def test_insufficient_data_is_explicit(self):
        r=copy.deepcopy(ATTAINMENT_EXAMPLE); r["result"]="insufficient_data"; r["evidence_refs"]=[]
        self.assertTrue(list(AV.iter_errors(r)))

if __name__ == "__main__":
    unittest.main()
