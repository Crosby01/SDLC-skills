"""Regression tests for the agent-task JSON Schema lifecycle contract."""

from __future__ import annotations

import copy
import unittest
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[1]
SCHEMA = yaml.safe_load((ROOT / "schemas" / "agent-task.schema.yaml").read_text(encoding="utf-8"))
EXAMPLE = yaml.safe_load((ROOT / "evaluations" / "schema-examples" / "agent-task.example.yaml").read_text(encoding="utf-8"))
VALIDATOR = Draft202012Validator(SCHEMA, format_checker=FormatChecker())


class AgentTaskSchemaTests(unittest.TestCase):
    def test_proposed_example_is_valid(self) -> None:
        self.assertEqual(list(VALIDATOR.iter_errors(EXAMPLE)), [])

    def test_input_artifact_requires_version_or_full_commit_sha(self) -> None:
        record = copy.deepcopy(EXAMPLE)
        record["input_artifacts"][0].pop("version")
        self.assertTrue(list(VALIDATOR.iter_errors(record)))

    def test_dispatched_task_requires_explicit_approval(self) -> None:
        record = copy.deepcopy(EXAMPLE)
        record["status"] = "dispatched"
        self.assertTrue(list(VALIDATOR.iter_errors(record)))

    def test_accepted_task_requires_result_validation_and_review(self) -> None:
        record = copy.deepcopy(EXAMPLE)
        record["status"] = "accepted"
        self.assertTrue(list(VALIDATOR.iter_errors(record)))

    def test_accepted_task_rejects_non_passing_validation(self) -> None:
        record = copy.deepcopy(EXAMPLE)
        record.update({
            "status": "accepted",
            "approval": {
                "approved_by": "project-owner",
                "approved_at": "2026-12-11T19:10:00Z",
            },
            "result": {
                "summary": "API contract review completed.",
                "returned_at": "2026-12-11T19:20:00Z",
                "tests": [],
            },
            "validation": {
                "result": "REWORK",
                "validated_by": "orchestrator",
                "validated_at": "2026-12-11T19:30:00Z",
            },
            "review": {
                "reviewer": "independent-reviewer",
                "reviewed_at": "2026-12-11T19:40:00Z",
                "decision": "accepted",
            },
        })
        self.assertTrue(list(VALIDATOR.iter_errors(record)))

    def test_accepted_task_with_passing_validation_and_independent_review_is_valid(self) -> None:
        record = copy.deepcopy(EXAMPLE)
        record.update({
            "status": "accepted",
            "approval": {
                "approved_by": "project-owner",
                "approved_at": "2026-12-11T19:10:00Z",
            },
            "result": {
                "summary": "API contract review completed.",
                "returned_at": "2026-12-11T19:20:00Z",
                "commit": "0123456789abcdef0123456789abcdef01234567",
                "tests": [{
                    "name": "OpenAPI lint",
                    "command": "redocly lint openapi.yaml",
                    "expected": "Exit code 0",
                    "actual": "Exit code 0",
                    "status": "passed",
                    "evidence": ["quality/evidence/openapi-lint.txt"],
                }],
            },
            "validation": {
                "result": "PASS",
                "validated_by": "orchestrator",
                "validated_at": "2026-12-11T19:30:00Z",
                "evidence": ["quality/evidence/review-validation.md"],
                "unresolved_issues": [],
            },
            "review": {
                "reviewer": "independent-reviewer",
                "reviewed_at": "2026-12-11T19:40:00Z",
                "decision": "accepted",
                "evidence": ["quality/evidence/independent-review.md"],
            },
        })
        self.assertEqual(list(VALIDATOR.iter_errors(record)), [])

    def test_blocked_task_requires_a_reason(self) -> None:
        record = copy.deepcopy(EXAMPLE)
        record["status"] = "blocked"
        self.assertTrue(list(VALIDATOR.iter_errors(record)))


if __name__ == "__main__":
    unittest.main()
