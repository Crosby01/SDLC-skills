# Project Retirement and Decommissioning Plan

- Retirement ID: RET-0000
- Project ID / repository:
- Requested by:
- Accountable product/project owner:
- Technical lead:
- Status: DRAFT / PLANNED / APPROVED / IN_PROGRESS / BLOCKED / COMPLETED / CANCELLED
- Target shutdown window:

## 1. Scope and exclusions
- Systems, services, environments, accounts, and vendors in scope:
- Explicit exclusions:
- Components shared with other projects:

## 2. Dependency and consumer inventory
| Dependency/consumer | Owner | Impact | Migration/notification required | Status | Evidence |
|---|---|---|---|---|---|
- Inventory complete:
- No remaining consumers verified by:
- Evidence:

## 3. User, business, and contractual impact
- Active users/customers:
- User impact:
- Communication/notice requirements and owner:
- Contractual/vendor review:
- Support and transition commitments:

## 4. Data disposition and authority
- Data owner:
- Persistent data exists: YES / NO
- Disposition: RETAIN / ARCHIVE / EXPORT / MIGRATE / DELETE / NONE
- Retention policy and expiry:
- Legal hold status: NOT ASSESSED / CLEARED / ACTIVE / NOT APPLICABLE
- Export/archive/migration evidence:
- Deletion approval (must be explicit and attributable):
- Data deletion execution evidence (only after approval):

## 5. Backup and recovery
- Backup required:
- Backup scope and location:
- Restore test required:
- Restore test result/evidence:
- Retention and access restrictions:

## 6. Workload shutdown
| Item | Inventory | Planned action | Completion status | Evidence |
|---|---|---|---|---|
| Scheduled jobs | | | | |
| Queues/workers | | | | |
| Webhooks/integrations | | | | |
| Traffic/DNS/routes | | | | |
| Monitoring/alerts | | | | |

## 7. Credentials and access
- Service accounts, API keys, certificates, tokens, secrets, integrations inventoried:
- Revocation order and owner:
- Credential revocation evidence:
- Human access and vendor access review:
- Preserve audit evidence; never paste secret values into this record.

## 8. Infrastructure and recurring costs
- Infrastructure to deprovision:
- Shared-resource impact:
- Vendor/subscription cancellation:
- Explicit deprovision approval and evidence:
- Final billing/contract confirmation:

## 9. Authorization gate — before destructive actions
- Product/project owner decision and approval evidence:
- Data owner approval for data disposition:
- Legal/privacy/security/contract approvals where applicable:
- Technical dependency and backup/recovery checks:
- Authorized scope and actions:
- Prohibited or excluded actions:
- Approved execution window:
- Rollback/containment plan:

No data deletion, credential revocation, account closure, vendor cancellation, or infrastructure deprovisioning is authorized merely because this plan exists. Each action must be within the explicitly approved scope and timing. Unknown ownership, active legal hold, unresolved consumers, failed restore checks where required, or missing approvals BLOCK execution.

## 10. Execution and verification
- Execution log with actor, timestamp, action, and evidence:
- Workloads stopped:
- Traffic disabled/redirected:
- Credentials revoked:
- Data disposition completed:
- Infrastructure deprovisioned only if authorized:
- Shutdown verified by an independent reviewer:
- Residual obligations and their owners:
- Final evidence references:

## 11. Closure
- Owner closure approval:
- Technical verification:
- Remaining data retention/deletion dates:
- Outstanding vendor/contract items:
- Project registry status updated:
- Repository archived or retained:
- Lessons captured without copying sensitive data into central standards:
