#!/usr/bin/env python3
"""Validate SDLC repository structure, Skill manifests, and schema example records."""

from __future__ import annotations

import sys
from pathlib import Path
from typing import Iterator

import yaml
from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[1]
SCHEMAS = ROOT / "schemas"
SKILLS = ROOT / "skills"
MATRIX = ROOT / "orchestrator" / "skill-routing" / "SKILL-ROUTING-MATRIX.md"
EXAMPLES = ROOT / "evaluations" / "schema-examples"
REQUIRED_EXAMPLES = {
    "project.example.yaml", "gate.example.yaml", "agent-task.example.yaml",
    "adr.example.yaml", "gate-run.example.yaml",
    "security-finding.example.yaml", "service-objective.example.yaml", "slo-attainment.example.yaml",
    "skill-change-proposal.example.yaml", "retirement.example.yaml",
}


def load_yaml(path: Path):
    with path.open("r", encoding="utf-8") as stream:
        return yaml.safe_load(stream)


def iter_schema_formats(value: object) -> Iterator[str]:
    """Yield every JSON Schema format declared in a schema document."""
    if isinstance(value, dict):
        format_name = value.get("format")
        if isinstance(format_name, str):
            yield format_name
        for child in value.values():
            yield from iter_schema_formats(child)
    elif isinstance(value, list):
        for child in value:
            yield from iter_schema_formats(child)


def validate_skill_change_proposal_approval(instance: object) -> str | None:
    """Reject self-approval of a central Skill change proposal."""
    if not isinstance(instance, dict) or instance.get("status") != "approved":
        return None
    approval = instance.get("approval") or {}
    approver = approval.get("approved_by")
    if approver in {instance.get("proposed_by"), instance.get("implementation_by")}:
        return "approval.approved_by must be independent of proposed_by and implementation_by."
    return None


def validate_retirement_record(instance: object) -> list[str]:
    """Enforce retirement authorization and completion rules beyond JSON Schema."""
    if not isinstance(instance, dict):
        return ["retirement record must be a YAML mapping."]
    errors: list[str] = []
    status = instance.get("status")
    approval = instance.get("owner_approval") or {}
    if status in {"approved", "in_progress", "completed"}:
        if approval.get("decision") != "approved":
            errors.append("approved, in_progress, and completed retirement requires explicit owner approval.")
        if approval.get("approved_by") != instance.get("owner"):
            errors.append("retirement approval must be recorded against the accountable project owner.")
        if approval.get("approved_by") == instance.get("requested_by"):
            errors.append("retirement requester cannot approve their own retirement request.")
        if instance.get("dependencies", {}).get("inventory_status") != "completed":
            errors.append("retirement cannot be approved before dependency inventory is completed.")
    data = instance.get("data", {})
    if data.get("disposition") in {"archive", "export", "migrate", "delete"}:
        if not data.get("data_owner") or not data.get("disposition_approved_by") or not data.get("disposition_approved_at"):
            errors.append("data archive/export/migration/deletion requires explicit data-owner approval and timestamp.")
    if data.get("disposition") == "delete":
        if not data.get("deletion_approved_by") or not data.get("deletion_approved_at"):
            errors.append("data deletion requires a specific deletion approval and timestamp.")
        if data.get("legal_hold") != "cleared":
            errors.append("data deletion is blocked until legal hold is confirmed cleared.")
    backup = instance.get("backup_restore", {})
    if data.get("persistent_data") and backup.get("required") and status in {"in_progress", "completed"}:
        if backup.get("status") != "restore_tested":
            errors.append("persistent data retirement requires a successful restore test before execution.")
    infrastructure = instance.get("infrastructure", {})
    if infrastructure.get("deprovision_required") and not infrastructure.get("approval"):
        errors.append("infrastructure deprovisioning requires explicit approval.")
    if status == "completed":
        if not instance.get("verification", {}).get("evidence"):
            errors.append("retirement completion requires shutdown verification evidence.")
        if instance.get("verification", {}).get("shutdown_status") != "verified":
            errors.append("retirement cannot be completed without verified shutdown.")
        if instance.get("credentials", {}).get("revocation_status") not in {"completed", "not_applicable"}:
            errors.append("retirement cannot be completed before credential revocation or approved not-applicable status.")
    return errors


def main() -> int:
    errors: list[str] = []
    schema_files = sorted(SCHEMAS.glob("*.yaml"))
    parsed_schemas: dict[str, dict] = {}
    if not schema_files:
        errors.append("No YAML schemas found under schemas/.")

    for path in schema_files:
        try:
            schema = load_yaml(path)
            if not isinstance(schema, dict):
                raise ValueError("schema document must be a YAML mapping")
            Draft202012Validator.check_schema(schema)
            parsed_schemas[path.name] = schema
        except Exception as exc:
            errors.append(f"{path.relative_to(ROOT)}: invalid schema: {exc}")

    format_checker = FormatChecker()
    declared_formats = {
        format_name
        for schema in parsed_schemas.values()
        for format_name in iter_schema_formats(schema)
    }
    missing_formats = declared_formats.difference(format_checker.checkers)
    for format_name in sorted(missing_formats):
        errors.append(
            f"JSON Schema format '{format_name}' is used but no checker is registered. "
            "Install the corresponding validation dependency."
        )

    skill_schema = parsed_schemas.get("skill.schema.yaml")
    skill_validator = Draft202012Validator(skill_schema, format_checker=format_checker) if skill_schema else None
    if skill_validator is None:
        errors.append("schemas/skill.schema.yaml could not be loaded.")

    skill_dirs = sorted(path for path in SKILLS.iterdir() if path.is_dir())
    if not skill_dirs:
        errors.append("No Skill directories found under skills/.")

    seen_ids: dict[str, Path] = {}
    checked = 0
    for directory in skill_dirs:
        manifest_path = directory / "skill.yaml"
        instruction_path = directory / "SKILL.md"
        if not manifest_path.is_file():
            errors.append(f"{directory.relative_to(ROOT)} is missing skill.yaml.")
            continue
        if not instruction_path.is_file():
            errors.append(f"{directory.relative_to(ROOT)} is missing SKILL.md.")
        try:
            manifest = load_yaml(manifest_path)
        except Exception as exc:
            errors.append(f"{manifest_path.relative_to(ROOT)}: invalid YAML: {exc}")
            continue
        if not isinstance(manifest, dict):
            errors.append(f"{manifest_path.relative_to(ROOT)} must contain a YAML mapping.")
            continue
        checked += 1
        if skill_validator:
            for issue in skill_validator.iter_errors(manifest):
                location = ".".join(str(part) for part in issue.path) or "<root>"
                errors.append(f"{manifest_path.relative_to(ROOT)} [{location}]: {issue.message}")
        skill_id = manifest.get("skill_id")
        if isinstance(skill_id, str) and skill_id.strip():
            if skill_id in seen_ids:
                errors.append(f"Duplicate skill_id '{skill_id}' in {seen_ids[skill_id].relative_to(ROOT)} and {manifest_path.relative_to(ROOT)}.")
            else:
                seen_ids[skill_id] = manifest_path
        references = manifest.get("references", [])
        if not isinstance(references, list):
            errors.append(f"{manifest_path.relative_to(ROOT)}: references must be a list.")
            continue
        for reference in references:
            if not isinstance(reference, str) or not reference.strip():
                errors.append(f"{manifest_path.relative_to(ROOT)}: reference entries must be non-empty strings.")
                continue
            target = (directory / reference).resolve()
            if not target.is_relative_to(directory.resolve()):
                errors.append(f"{manifest_path.relative_to(ROOT)}: reference escapes its Skill directory: {reference}")
            elif not target.is_file():
                errors.append(f"{manifest_path.relative_to(ROOT)}: missing reference file: {reference}")

    if MATRIX.is_file():
        matrix_text = MATRIX.read_text(encoding="utf-8")
        for skill_id in seen_ids:
            if skill_id not in matrix_text:
                errors.append(f"Skill ID '{skill_id}' is missing from the Skill Routing Matrix.")
    else:
        errors.append("Skill Routing Matrix is missing.")

    found_examples = {p.name for p in EXAMPLES.glob("*.example.yaml")} if EXAMPLES.is_dir() else set()
    for missing in sorted(REQUIRED_EXAMPLES - found_examples):
        errors.append(f"Required schema example is missing: evaluations/schema-examples/{missing}")
    for unexpected in sorted(found_examples - REQUIRED_EXAMPLES):
        errors.append(f"Example has no registered schema contract: evaluations/schema-examples/{unexpected}")

    validated_examples = 0
    for example_path in sorted(EXAMPLES.glob("*.example.yaml")) if EXAMPLES.is_dir() else []:
        schema_name = example_path.name.replace(".example.yaml", ".schema.yaml")
        schema = parsed_schemas.get(schema_name)
        if schema is None:
            errors.append(f"{example_path.relative_to(ROOT)}: matching schema {schema_name} was not loaded.")
            continue
        try:
            instance = load_yaml(example_path)
            validator = Draft202012Validator(schema, format_checker=format_checker)
            for issue in validator.iter_errors(instance):
                location = ".".join(str(part) for part in issue.path) or "<root>"
                errors.append(f"{example_path.relative_to(ROOT)} [{location}]: {issue.message}")
            if example_path.name == "skill-change-proposal.example.yaml":
                approval_issue = validate_skill_change_proposal_approval(instance)
                if approval_issue:
                    errors.append(f"{example_path.relative_to(ROOT)}: {approval_issue}")
            if example_path.name == "retirement.example.yaml":
                for retirement_issue in validate_retirement_record(instance):
                    errors.append(f"{example_path.relative_to(ROOT)}: {retirement_issue}")
            validated_examples += 1
        except Exception as exc:
            errors.append(f"{example_path.relative_to(ROOT)}: invalid YAML or validation error: {exc}")

    print(f"Validated {checked} Skill manifests, {len(schema_files)} YAML schemas, and {validated_examples} schema examples.")
    print(f"Found {len(seen_ids)} unique stable Skill IDs.")
    if errors:
        print(f"FAILED: {len(errors)} issue(s) found:")
        for error in errors:
            print(f" - {error}")
        return 1
    print("PASS: schemas, Skill manifests, instruction files, references, routing entries, and schema examples are consistent.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
