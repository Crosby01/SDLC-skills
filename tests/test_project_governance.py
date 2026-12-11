import copy
import unittest
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator, FormatChecker

from scripts.validate_project_governance import validate_project

ROOT = Path(__file__).resolve().parents[1]
SCHEMA = yaml.safe_load((ROOT / "schemas/project.schema.yaml").read_text(encoding="utf-8"))
EXAMPLE = yaml.safe_load((ROOT / "evaluations/schema-examples/project.example.yaml").read_text(encoding="utf-8"))
VALIDATOR = Draft202012Validator(SCHEMA, format_checker=FormatChecker())


class ProjectGovernanceSchemaTests(unittest.TestCase):
    def errors(self, record):
        return list(VALIDATOR.iter_errors(record))

    def test_example_is_valid(self):
        self.assertEqual(self.errors(EXAMPLE), [])

    def test_owner_is_required(self):
        record = copy.deepcopy(EXAMPLE)
        record.pop("owner")
        self.assertTrue(self.errors(record))

    def test_tier_rationale_is_required(self):
        record = copy.deepcopy(EXAMPLE)
        record.pop("tier_rationale")
        self.assertTrue(self.errors(record))

    def test_each_minimum_control_is_required(self):
        required = {
            "version_control", "automated_tests", "secret_hygiene",
            "input_validation", "conditional_authorization",
            "conditional_data_recovery", "setup_documentation",
        }
        for control_id in required:
            with self.subTest(control_id=control_id):
                record = copy.deepcopy(EXAMPLE)
                record["minimum_controls"] = [
                    item for item in record["minimum_controls"]
                    if item["control_id"] != control_id
                ]
                self.assertTrue(self.errors(record))

    def test_operational_project_requires_maintainer_support_and_review(self):
        record = copy.deepcopy(EXAMPLE)
        record["lifecycle"] = {"operational": True}
        self.assertTrue(self.errors(record))

    def test_non_operational_project_does_not_need_technical_maintainer(self):
        record = copy.deepcopy(EXAMPLE)
        record["lifecycle"] = {"operational": False}
        self.assertEqual(self.errors(record), [])

    def test_not_applicable_control_requires_rationale_and_approver(self):
        record = copy.deepcopy(EXAMPLE)
        control = next(
            item for item in record["minimum_controls"]
            if item["control_id"] == "conditional_authorization"
        )
        control["status"] = "NOT_APPLICABLE"
        self.assertTrue(self.errors(record))

    def test_blocked_control_requires_rationale(self):
        record = copy.deepcopy(EXAMPLE)
        control = next(
            item for item in record["minimum_controls"]
            if item["control_id"] == "automated_tests"
        )
        control["status"] = "BLOCKED"
        control.pop("rationale", None)
        self.assertTrue(self.errors(record))

    def test_baseline_commit_must_be_full_40_character_sha(self):
        record = copy.deepcopy(EXAMPLE)
        record["engineering_baseline"]["commit"] = "a1b2c3d"
        self.assertTrue(self.errors(record))

    def test_duplicate_control_ids_fail(self):
        record = copy.deepcopy(EXAMPLE)
        record["minimum_controls"].append(copy.deepcopy(record["minimum_controls"][0]))
        errors = validate_project(record, VALIDATOR, "fixture")
        self.assertTrue(any("duplicate control_id" in error for error in errors))

    def test_overall_pass_is_rejected_when_a_minimum_control_is_blocked(self):
        record = copy.deepcopy(EXAMPLE)
        record["quality"]["result"] = "PASS"
        errors = validate_project(record, VALIDATOR, "fixture")
        self.assertTrue(any("cannot be PASS" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
