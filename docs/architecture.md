# School workspace architecture

## Scope

This is a proposed architecture for the public NOVIKO school workspace. It describes the product design and does not claim a deployed implementation.

## Components

- School catalog: courses, lessons and learning progress.
- Project workspace: project brief, goals, resources and module navigation.
- Research service: turns a brief into research questions and collects evidence.
- Project Brain: stores confirmed project facts, decisions and document references.
- Content planning: consumes approved context to prepare drafts.
- Reporting: calculates metrics from available sources and explains changes.

## Data flow

```mermaid
flowchart TD
  L[Lesson] --> P[Project brief]
  P --> R[Research]
  R --> V[User review]
  V --> B[Project Brain]
  B --> C[Content planning]
  B --> S[Reporting]
```

## Boundaries

Each project has its own access controls and data. Research outputs retain source references. Users review important changes before they enter Project Brain. Missing metrics remain unavailable until a valid source supplies them.

## Acceptance criteria

1. A learner can open a lesson and navigate to a project workspace.
2. Research results can be reviewed with their sources.
3. Confirmed decisions become available to downstream tools.
4. A user cannot access another user's project without authorization.
