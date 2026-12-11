#!/usr/bin/env python3
"""Validate project records, minimum engineering controls, and lifecycle ownership."""

from __future__ import annotations

import sys
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[1]
SCHEMA_PATH = ROOT / "schemas" / "project.schema.yaml"
EXAMPLE_PATH = ROOT / "evaluations" / "schema-examples" / "project.example.yaml"
PROJECTS_DIR = ROOT / "project-registry" / "projects"

REQUIRED_CONTROLS = {
    "version_control", "automated_tests", "secret_hygiene", "input_validation",
    "conditional_authorization", "conditional_data_recovery", "setup_documentation",
}


def validate_project(record: object, validator: Draft202012Validator, label: str) -> list[str]:
    errors: list[str] = []
    if not isinstance(record, dict):
        return [f"{label}: project record must be a YAML mapping."]

    for issue in validator.iter_errors(record):
        location = ".".join(str(part) for part in issue.path) or "<root>"
        errors.append(f"{label} [{location}]: {issue.message}")

    controls = record.get("minimum_controls", [])
    if isinstance(controls, list):
        seen: set[str] = set()
        for index, control in enumerate(controls):
            if not isinstance(control, dict):
                continue
            control_id = control.get("control_id")
            if isinstance(control_id, str):
                if control_id in seen:
                    errors.append(f"{label} [minimum_controls.{index}]: duplicate control_id '{control_id}'.")
                seen.add(control_id)

        quality = record.get("quality")
        if isinstance(quality, dict) and quality.get("result") == "PASS":
            blocked = [
                item.get("control_id") for item in controls
                if isinstance(item, dict) and item.get("status") == "BLOCKED"
            ]
            if blocked:
                errors.append(
                    f"{label}: quality.result cannot be PASS while minimum controls are BLOCKED: "
                    + ", ".join(blocked)
                )
    return errors


def main() -> int:
    try:
        schema = yaml.safe_load(SCHEMA_PATH.read_text(encoding="utf-8"))
        Draft202012Validator.check_schema(schema)
        validator = Draft202012Validator(schema, format_checker=FormatChecker())
    except Exception as exc:
        print(f"FAILED: unable to load project schema: {exc}")
        return 1

    paths = [EXAMPLE_PATH]
    if PROJECTS_DIR.is_dir():
        paths.extend(sorted(PROJECTS_DIR.glob("*.yaml")))
        paths.extend(sorted(PROJECTS_DIR.glob("*.yml")))

    errors: list[str] = []
    checked = 0
    for path in paths:
        try:
            record = yaml.safe_load(path.read_text(encoding="utf-8"))
        except Exception as exc:
            errors.append(f"{path.relative_to(ROOT)}: invalid YAML: {exc}")
            continue
        checked += 1
        errors.extend(validate_project(record, validator, str(path.relative_to(ROOT))))

    print(f"Validated {checked} project record(s) against ownership, lifecycle, and minimum-control policy.")
    if errors:
        print(f"FAILED: {len(errors)} issue(s) found:")
        for error in errors:
            print(f" - {error}")
        return 1
    print("PASS: project records meet ownership, lifecycle, and minimum-control requirements.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
