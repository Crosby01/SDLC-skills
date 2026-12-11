"""Regression tests for central Skill change proposal governance."""

from __future__ import annotations

import copy
import unittest
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[1]
SCHEMA = yaml.safe_load((ROOT / "schemas" / "skill-change-proposal.schema.yaml").read_text(encoding="utf-8"))
EXAMPLE = yaml.safe_load((ROOT / "evaluations" / "schema-examples" / "skill-change-proposal.example.yaml").read_text(encoding="utf-8"))
VALIDATOR = Draft202012Validator(SCHEMA, format_checker=FormatChecker())


def proposal_errors(record: dict) -> list:
    errors = list(VALIDATOR.iter_errors(record))
    if record.get("status") == "approved":
        approver = (record.get("approval") or {}).get("approved_by")
        if approver in {record.get("proposed_by"), record.get("implementation_by")}:
            errors.append(ValueError("Approver must be independent of proposer and implementer."))
    return errors


class SkillChangeProposalTests(unittest.TestCase):
    def test_proposed_example_is_valid(self) -> None:
        self.assertEqual(list(proposal_errors(EXAMPLE)), [])

    def test_source_requires_evidence(self) -> None:
        record = copy.deepcopy(EXAMPLE)
        record["source"]["evidence"] = []
        self.assertTrue(list(VALIDATOR.iter_errors(record)))

    def test_proposal_requires_regression_case(self) -> None:
        record = copy.deepcopy(EXAMPLE)
        record["regression"]["cases"] = []
        self.assertTrue(list(VALIDATOR.iter_errors(record)))

    def test_approved_proposal_requires_approval_record(self) -> None:
        record = copy.deepcopy(EXAMPLE)
        record["status"] = "approved"
        self.assertTrue(list(VALIDATOR.iter_errors(record)))

    def test_approved_proposal_with_approval_is_valid(self) -> None:
        record = copy.deepcopy(EXAMPLE)
        record["status"] = "approved"
        record["approval"] = {
            "approved_by": "independent-repository-owner",
            "approved_at": "2026-12-11T20:40:00Z",
            "pull_request": "https://github.com/example-org/central-skills/pull/42",
        }
        self.assertEqual(list(VALIDATOR.iter_errors(record)), [])

    def test_proposer_cannot_approve_own_change(self) -> None:
        record = copy.deepcopy(EXAMPLE)
        record["status"] = "approved"
        record["approval"] = {
            "approved_by": record["proposed_by"],
            "approved_at": "2026-12-11T20:40:00Z",
            "pull_request": "https://github.com/example-org/central-skills/pull/42",
        }
        self.assertTrue(proposal_errors(record))

    def test_implementer_cannot_approve_own_change(self) -> None:
        record = copy.deepcopy(EXAMPLE)
        record["status"] = "approved"
        record["approval"] = {
            "approved_by": record["implementation_by"],
            "approved_at": "2026-12-11T20:40:00Z",
            "pull_request": "https://github.com/example-org/central-skills/pull/42",
        }
        self.assertTrue(proposal_errors(record))

    def test_product_specific_finding_needs_no_central_approval(self) -> None:
        record = copy.deepcopy(EXAMPLE)
        record["classification"] = "product_specific"
        self.assertEqual(list(VALIDATOR.iter_errors(record)), [])

    def test_missing_target_skill_version_is_rejected(self) -> None:
        record = copy.deepcopy(EXAMPLE)
        record["target"].pop("current_version")
        self.assertTrue(list(VALIDATOR.iter_errors(record)))


if __name__ == "__main__":
    unittest.main()
