# Development status

## Prepared design materials
- School and project workspace screen specifications
- Research orchestration and brief design
- Content and presentation workflows
- Statistics and reporting requirements
- Project knowledge and module relationships

These are design deliverables. Their existence does not establish that every feature is deployed.

## Public scope
This repository contains selected design documentation for NOVIKO School. Instagram and TikTok adapters are integration targets. Working integrations, platform approvals and production availability have not been verified here.

## Next decisions
- Confirm which standalone components can be released under an open-source license.
- Validate platform permissions before implementing social integrations.
- Review the research workflow with real users and record feedback with consent.

## Maintenance
Track proposed changes through issues and pull requests. Record actual changes and their rationale when they occur.

## Public code added

The `metrics` directory contains a standalone Python normalizer, sample data and unit tests. It accepts already mapped metrics and does not connect to social APIs. A GitHub Actions workflow is configured to run the tests.
