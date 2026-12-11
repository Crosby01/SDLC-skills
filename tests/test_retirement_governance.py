"""Tests for project retirement and decommissioning governance."""

from __future__ import annotations

import copy
import unittest
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator, FormatChecker

from scripts.validate_repository import validate_retirement_record

ROOT = Path(__file__).resolve().parents[1]
SCHEMA = yaml.safe_load((ROOT / "schemas" / "retirement.schema.yaml").read_text(encoding="utf-8"))
EXAMPLE = yaml.safe_load((ROOT / "evaluations" / "schema-examples" / "retirement.example.yaml").read_text(encoding="utf-8"))
VALIDATOR = Draft202012Validator(SCHEMA, format_checker=FormatChecker())


class RetirementGovernanceTests(unittest.TestCase):
    def errors(self, record):
        schema_errors = list(VALIDATOR.iter_errors(record))
        policy_errors = validate_retirement_record(record)
        return schema_errors + [ValueError(item) for item in policy_errors]

    def test_planned_example_is_valid(self):
        self.assertEqual(self.errors(EXAMPLE), [])

    def test_approved_status_requires_owner_approval(self):
        record = copy.deepcopy(EXAMPLE)
        record["status"] = "approved"
        self.assertTrue(self.errors(record))

    def test_owner_cannot_approve_own_retirement_request(self):
        record = copy.deepcopy(EXAMPLE)
        record["status"] = "approved"
        record["owner_approval"] = {
            "approved_by": record["requested_by"],
            "approved_at": "2026-12-11T19:00:00Z",
            "decision": "approved",
            "evidence": "approval record",
        }
        self.assertTrue(self.errors(record))

    def test_unresolved_consumers_block_approval(self):
        record = copy.deepcopy(EXAMPLE)
        record["status"] = "approved"
        record["owner_approval"] = {
            "approved_by": "product-owner",
            "approved_at": "2026-12-11T19:00:00Z",
            "decision": "approved",
            "evidence": "approval record",
        }
        record["dependencies"]["inventory_status"] = "in_progress"
        self.assertTrue(self.errors(record))

    def test_delete_requires_data_owner_and_cleared_legal_hold(self):
        record = copy.deepcopy(EXAMPLE)
        record["data"]["disposition"] = "delete"
        self.assertTrue(self.errors(record))

    def test_deprovision_requires_explicit_approval(self):
        record = copy.deepcopy(EXAMPLE)
        record["infrastructure"]["deprovision_required"] = True
        self.assertTrue(self.errors(record))

    def test_completed_retirement_requires_shutdown_evidence(self):
        record = copy.deepcopy(EXAMPLE)
        record["status"] = "completed"
        self.assertTrue(self.errors(record))

    def test_completion_requires_credentials_and_workload_shutdown(self):
        record = copy.deepcopy(EXAMPLE)
        record["status"] = "completed"
        record["owner_approval"] = {
            "approved_by": "product-owner",
            "approved_at": "2026-12-11T19:00:00Z",
            "decision": "approved",
            "evidence": "approval record",
        }
        record["verification"].update({
            "shutdown_status": "verified",
            "verified_by": "independent-reviewer",
            "verified_at": "2026-12-11T20:00:00Z",
            "evidence": ["quality/retirement/shutdown-verification.md"],
        })
        record["credentials"]["revocation_status"] = "completed"
        self.assertEqual(self.errors(record), [])


if __name__ == "__main__":
    unittest.main()
