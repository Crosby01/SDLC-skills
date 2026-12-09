#!/usr/bin/env python3
"""Smoke-check that schema-backed Markdown templates expose their contract fields.

This is a presence-based guard against template drift, not a replacement for
JSON Schema validation or human semantic review.
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

CONTRACTS: dict[str, tuple[str, ...]] = {
    "templates/project-initialization/PROJECT-INITIALIZATION.md": (
        "Project ID:", "Product name:", "Repository:", "Product workspace:",
        "Initial status:", "Current stage:", "Tier: light / standard / full",
        "Skills release/version:", "Skills commit SHA:",
    ),
    "templates/agent-handoff/AGENT-TASK.md": (
        "Provider name:", "Agent role:", "provider.name", "provider.agent_role",
        "manual", "github_event", "api_orchestrated", "Network:", "Secrets:",
        "Merge:", "Production:", "Status:", "proposed", "in_progress", "cancelled",
    ),
    "templates/architecture-decisions/ADR-TEMPLATE.md": (
        "ADR-NNN", "PROPOSED", "ACCEPTED", "REJECTED", "SUPERSEDED",
        "**Status:**", "**Date:**", "Context", "Decision", "Options considered", "Positive",
        "Negative", "Revisit conditions",
    ),
    "templates/observability-performance/SLI-SLO-CATALOG.md": (
        "Objective ID:", "Service:", "Name:", "Definition:", "Unit:",
        "Direction:", "higher_is_better", "lower_is_better", "within_range",
        "Measurement source:", "Evaluation window:", "Owner:",
        "draft", "proposed", "approved", "active", "retired",
        "internal_objective", "contractual_sla", "regulatory_requirement",
    ),
    "templates/security-engineering/SECURITY-FINDING.md": (
        "finding_id:", "title:", "reported_at:", "affected_component:",
        "severity:", "critical", "informational", "priority:", "urgent",
        "deferred", "status:", "NEW", "FALSE_POSITIVE", "description:",
        "verification.result:", "NOT_RUN", "verification.verified_at:",
        "due_date:", "expires_at:",
    ),
    "templates/quality-gates/GATE-RUN-RECORD.md": (
        "project_id:", "gate_id:", "gate_version:", "commit_sha:", "result:",
        "executed_at:", "checks", "check_id:", "required:", "method:",
        "command", "test", "evidence_file", "human_review", "external_check",
        "status:", "SKIPPED", "approved_skip_reason:", "reviewer:", "approver:",
    ),
}


def main() -> int:
    failures: list[str] = []
    checked = 0
    for relative_path, required_markers in CONTRACTS.items():
        path = ROOT / relative_path
        if not path.is_file():
            failures.append(f"Missing template: {relative_path}")
            continue
        content = path.read_text(encoding="utf-8")
        checked += 1
        for marker in required_markers:
            if marker not in content:
                failures.append(f"{relative_path}: missing contract marker {marker!r}")

    print(f"Checked {checked} schema-backed Markdown templates.")
    if failures:
        print(f"FAILED: {len(failures)} template contract issue(s):")
        for failure in failures:
            print(f" - {failure}")
        return 1

    print("PASS: required schema-backed fields and enum markers are present in templates.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
