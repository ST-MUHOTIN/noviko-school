# Social integrations

## Scope

Instagram and TikTok are planned integration targets. Platform permissions and API eligibility must be verified before implementation.

## Adapter contract

- Authorize an account using the platform's supported flow.
- Record granted scopes and token expiry securely.
- Retrieve permitted content and metrics with source timestamps.
- Normalize results for project analytics without inventing unavailable values.
- Revoke access and remove stored credentials when disconnected.

## Milestones

| Stage | Deliverable | Verification |
| --- | --- | --- |
| 1 | Review official APIs and account eligibility | Document supported scopes and restrictions |
| 2 | Implement authorization and disconnect | Test success, denial and expiry |
| 3 | Import permitted metrics | Compare sample values with source data |
| 4 | Connect analytics to Project Brain | Review provenance and user approval |
| 5 | Evaluate publishing separately | Require explicit approval and platform permissions |

## Safety and privacy

Keep secrets out of source control and logs. Limit access by project. Handle rate limits with bounded retries. Do not treat missing data as zero.

## Status

These are design milestones. Working integrations and API approvals have not been verified here.
