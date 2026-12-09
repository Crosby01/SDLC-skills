# Schema Example Fixtures

These seven YAML records are representative, non-production examples for the project, gate, agent-task, ADR, gate-run, security-finding, and service-objective schemas.

The repository validator requires all seven fixtures, validates each against its matching schema, and checks JSON Schema date/date-time formats. These fixtures prove structural compatibility only; they are not approved project decisions, real security findings, operational SLO commitments, or evidence that a quality gate passed.

Run from the repository root:

```bash
python -m pip install PyYAML jsonschema
python scripts/validate_repository.py
```
