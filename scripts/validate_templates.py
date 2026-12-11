#!/usr/bin/env python3
"""Presence-based smoke checks for schema-backed Markdown templates.

This catches accidental removal of documented schema paths and enum markers.
It does not parse completed Markdown records, validate types, or prove semantic
equivalence with JSON Schema. Filled YAML examples are validated separately by
validate_repository.py.
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

CONTRACTS: dict[str, tuple[str, ...]] = {
    "templates/project-initialization/PROJECT-INITIALIZATION.md": (
        "`id`", "`name`", "`repository`", "`workspace`", "`status`",
        "`current_stage`", "`tier`", "`engineering_baseline.version`",
        "`engineering_baseline.commit`", "`stage_dispositions[]`",
        "REQUIRED", "ADAPTED", "NOT_APPLICABLE", "DEFERRED",
    ),
    "templates/agent-handoff/AGENT-TASK.md": (
        "`task_id`", "`project_id`", "`stage`", "`priority`",
        "`provider.name`", "`provider.agent_role`", "`provider.model`",
        "`assigned_to`", "`requested_by`", "`mode`", "`repository`",
        "`base_branch`", "`working_branch`", "`handoff_at`",
        "`skill.skill_id`", "`skill.version`", "`objective`",
        "`selection_rationale`", "`context_refs[]`", "`input_artifacts[]`",
        "`reference`", "`version`", "`commit_sha`",
        "`scope.allowed_paths[]`", "`scope.excluded_paths[]`",
        "`scope.allowed_actions[]`", "`scope.prohibited_actions[]`",
        "`acceptance_criteria[]`", "`constraints[]`",
        "`permissions.network`", "`permissions.secrets`",
        "`permissions.merge`", "`permissions.production`",
        "`approval.approved_by`", "`approval.approved_at`",
        "`result.summary`", "`result.returned_at`", "`result.commit`",
        "`result.pull_request`", "`result.changed_files[]`", "`result.tests[]`",
        "`validation.result`", "`validation.validated_by`",
        "`validation.validated_at`", "`validation.evidence[]`",
        "`validation.unresolved_issues[]`", "`review.reviewer`",
        "`review.reviewed_at`", "`review.decision`", "`review.evidence[]`",
        "low", "normal", "high", "urgent", "manual", "github_event",
        "api_orchestrated", "approved_only", "explicitly_scoped",
        "NOT_RUN", "PASS", "REWORK", "BLOCKED", "pending", "accepted",
        "rejected", "blocker_reason", "cancellation_reason",
    ),
    "templates/architecture-decisions/ADR-TEMPLATE.md": (
        "`id`", "`title`", "`status`", "`date`", "`context`", "`decision`",
        "`options[]`", "`options[].name`", "`consequences.positive[]`",
        "`consequences.negative[]`", "`validation_evidence[]`", "`revisit_conditions[]`",
        "PROPOSED", "ACCEPTED", "REJECTED", "SUPERSEDED",
    ),
    "templates/observability-performance/SLI-SLO-CATALOG.md": (
        "`objective_id`", "`service`", "`owner`", "`status`", "`sli.name`",
        "`sli.definition`", "`sli.unit`", "`measurement_source`",
        "`evaluation_window`", "`target.target_type`", "`target.approved_at`",
        "`exclusions[]`", "`limitations[]`", "`sli.good_event`", "`sli.total_event_population`", "`target.approved_by`", "proposed", "higher_is_better",
        "lower_is_better", "within_range", "contractual_sla", "regulatory_requirement",
    ),
    "templates/observability-performance/SLO-ATTAINMENT-RECORD.md": (
        "`record_id`", "`objective_id`", "`objective_status_snapshot`",
        "`evaluation_window_start`", "`evaluation_window_end`", "`evaluated_at`",
        "`evaluator`", "`measurement_source`", "`measurement_query`",
        "`good_events`", "`total_events`", "`measured_value`", "`target_value`",
        "`result`", "`evidence_refs[]`", "insufficient_data", "met", "not_met",
    ),
    "templates/security-engineering/SECURITY-FINDING.md": (
        "`finding_id`", "`title`", "`reported_at`", "`affected_component`",
        "`severity`", "`priority`", "`status`", "`description`",
        "`affected_assets[]`", "`evidence[]`", "`compensating_controls[]`",
        "`verification.result`", "`verification.verified_at`",
        "`risk_acceptance.approver`", "`risk_acceptance.expires_at`",
        "critical", "informational", "urgent", "deferred", "NOT_RUN",
    ),
    "templates/quality-gates/GATE-RUN-RECORD.md": (
        "`project_id`", "`gate_id`", "`gate_version`", "`commit_sha`",
        "`executed_at`", "`result`", "`checks[]`", "`check_id`",
        "`required`", "`method`", "`status`", "`evidence[]`",
        "`blockers[]`", "`defects[]`", "`approved_skip_reason`",
        "command", "test", "evidence_file", "human_review", "external_check",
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

    print("PASS: documented schema paths and enum markers are present.")
    print("NOTE: this is a presence-based smoke check, not semantic JSON Schema validation.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
