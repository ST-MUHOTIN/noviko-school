# NOVIKO

**A mobile-first learning platform for social media projects**

![Focus](https://img.shields.io/badge/Focus-Education%20%26%20Analytics-1677FF)
![Status](https://img.shields.io/badge/Status-Product%20Specifications-00A8B5)
![Platforms](https://img.shields.io/badge/Integrations-Instagram%20%7C%20TikTok-7C4DFF)

NOVIKO brings learning, project management and audience research into one workspace. Its product design helps learners move from a lesson to a real project, understand their audience, and turn research into an actionable content plan.

## The school

Courses and lessons are designed to connect practical learning with individual projects. Learners can return to their materials and apply what they learn in a dedicated project workspace.

## The project workspace

| Module | Purpose |
| --- | --- |
| School | Courses and lessons |
| Projects | Separate goals, context and materials |
| Analytics | Audience, market and competitor research |
| Project Brain | Structured project knowledge and confirmed decisions |
| Content | Content planning and preparation |
| Packaging | Project positioning and presentation |
| Statistics | Period comparisons and reporting |

## Research and search

The proposed research workflow starts with a project brief and an audience hypothesis. It breaks the research into focused questions, gathers available evidence and synthesizes findings into a strategy. Project Brain provides context to later tools. Users review important decisions and can revise hypotheses as evidence changes.

```mermaid
flowchart TD
    A["Project brief"] --> B["Research questions"]
    B --> C["Evidence and analysis"]
    C --> D["Strategy review"]
    D --> E["Project Brain"]
    E --> F["Content and reporting"]
```

## Instagram and TikTok

The integration design uses separate platform adapters. Planned capabilities include authorized account connection, retrieval of permitted metrics and content, and analysis to support recommendations. Available features depend on platform API policies, account type and approved permissions. External publishing requires explicit user approval.

## Development status

Product and technical specifications have been prepared for the school, project workspaces, analytics, content, promotion, statistics and project knowledge. These documents describe intended screens and module relationships. Working Instagram and TikTok integrations have not been verified in this public description.

## Roadmap

- Validate the school and project navigation with users.
- Define adapter permissions and data contracts for each platform.
- Implement and test authorized integration flows.
- Verify metric provenance and reporting against source data.

## Engineering principles

- Isolate data between projects.
- Protect credentials and request only necessary permissions.
- Separate measured data from AI interpretations.
- Mark missing data explicitly and preserve source context.
- Require user approval for external publishing.

## About this repository

This repository describes a selected part of the NOVIKO product. It does not contain the proprietary application source code.

## Design documents

- [Research design](docs/research-design.md)
- [Project Brain design](docs/project-brain-design.md)
- [Development status](docs/implementation-status.md)

## Working code

[Social metrics normalizer](metrics/README.md) validates mapped data from Instagram and TikTok. It includes a CLI, synthetic example and unit tests. It does not connect to platform APIs.

## License and contributions

The standalone metrics utility is MIT licensed in [metrics/LICENSE](metrics/LICENSE). See [CONTRIBUTING.md](CONTRIBUTING.md) and [SECURITY.md](SECURITY.md). The proprietary NOVIKO application is excluded.

## Deep Research prototype

[Research planner](research/README.md) turns a brief into initial questions for review. The prototype uses templates and does not collect evidence or run an AI research agent. Its code is MIT licensed.

## Validation

The project owner reports that 62 people tested the NOVIKO application. This count is self-reported and does not represent adoption of the public code. See [validation notes](docs/validation.md).

## Installable Python package

The [noviko-research package](PACKAGE.md) exposes research planning, evidence validation, competitor ranking and metrics normalization through a Python API and CLI.

```bash
python -m pip install .
noviko-research report examples/research-report.json
```

Install from this repository checkout. The package is not published to PyPI. Examples use synthetic data and all reports require review.

## Demo and release notes

Run the local synthetic demo after installation.

```bash
python -m pip install .
python examples/demo.py
```

See [0.1.0 release notes](RELEASE_NOTES_0.1.0.md). The demo uses synthetic data and does not call external services.

## Help wanted

Developers are welcome to try the package, review the JSON formats, or contribute fixes. [Share feedback or find a starting task](https://github.com/ST-MUHOTIN/noviko-school/issues/1).
