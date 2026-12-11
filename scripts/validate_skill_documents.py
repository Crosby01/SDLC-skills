#!/usr/bin/env python3
"""Verify that each Skill's human-readable instructions match its manifest."""

from __future__ import annotations

import re
import sys
from pathlib import Path
from typing import Any

import yaml

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"

MARKERS = {
    "skill_id": re.compile(r"^\s*-\s+\*\*Skill ID:\*\*\s+`([^\`]+)`\s*$", re.MULTILINE),
    "version": re.compile(r"^\s*-\s+\*\*Version:\*\*\s+`([^\`]+)`\s*$", re.MULTILINE),
}


def validate_skill_pair(manifest: Any, instruction_text: str) -> list[str]:
    """Return consistency errors for one parsed manifest and its SKILL.md."""
    errors: list[str] = []
    if not isinstance(manifest, dict):
        return ["skill.yaml must contain a YAML mapping."]

    for field, pattern in MARKERS.items():
        expected = manifest.get(field)
        matches = pattern.findall(instruction_text)
        if len(matches) != 1:
            errors.append(
                f"SKILL.md must contain exactly one `{field}` marker; found {len(matches)}."
            )
        elif not isinstance(expected, str) or not expected.strip():
            errors.append(f"skill.yaml must define a non-empty `{field}`.")
        elif matches[0] != expected:
            errors.append(
                f"SKILL.md {field} '{matches[0]}' does not match skill.yaml '{expected}'."
            )
    return errors


def main() -> int:
    errors: list[str] = []
    checked = 0

    if not SKILLS.is_dir():
        print("FAILED: skills/ directory is missing.")
        return 1

    for directory in sorted(path for path in SKILLS.iterdir() if path.is_dir()):
        manifest_path = directory / "skill.yaml"
        instruction_path = directory / "SKILL.md"
        if not manifest_path.is_file():
            errors.append(f"{manifest_path.relative_to(ROOT)} is missing.")
            continue
        if not instruction_path.is_file():
            errors.append(f"{instruction_path.relative_to(ROOT)} is missing.")
            continue

        try:
            with manifest_path.open("r", encoding="utf-8") as stream:
                manifest = yaml.safe_load(stream)
            instruction_text = instruction_path.read_text(encoding="utf-8")
        except Exception as exc:
            errors.append(f"{directory.relative_to(ROOT)}: unable to read Skill files: {exc}")
            continue

        checked += 1
        for error in validate_skill_pair(manifest, instruction_text):
            errors.append(f"{directory.relative_to(ROOT)}: {error}")

    print(f"Checked manifest/document identity for {checked} Skills.")
    if errors:
        print(f"FAILED: {len(errors)} issue(s) found:")
        for error in errors:
            print(f" - {error}")
        return 1

    print("PASS: every Skill document matches its manifest Skill ID and version.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
