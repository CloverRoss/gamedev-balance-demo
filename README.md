# Game Dev Pipeline

Conversational interface (NOT Discord) over Clover's gamedev pipeline
supporting three role-streams: artists (data producers), designers
(data manipulators / pipeline entry), engineers (system creators).

mg-id: mg-5349
Status: In Progress 2026-05-14 — P0 v1 ALL SHIPPED (5/5: form-factor,
fork-model, designer tasks, designer-cli demo, designer safety).
P1 cascade in progress (P1 #6 artist taxonomy + v1 SHIPPED).

## Vision

Conversational, non-Discord interface for the gamedev pipeline.
Form-factor open at kickoff (Claniel-style standalone / Slack tool /
in-engine plugin — architect picks at v1 design). Humans primary;
agents support every stream except engineering where agents can also
create.

## Decisions

- **Form-factor: Claniel-style standalone** (see [docs/FORM_FACTOR.md](docs/FORM_FACTOR.md))
  — ds-a8c9 / P0 #1.
- **Fork model: fork-with-upstream-remote** (see [docs/FORK_MODEL.md](docs/FORK_MODEL.md))
  — ds-4501 / P0 #2.
- **Designer task taxonomy: 7 canonical tasks** (see [docs/DESIGNER_TASKS.md](docs/DESIGNER_TASKS.md))
  — ds-fc22 / P0 #3.
- **Designer agent safety boundaries** (see [docs/DESIGNER_SAFETY.md](docs/DESIGNER_SAFETY.md))
  — ds-8308 / P0 #5. Allowlist + hard-reject list + audit trail +
  per-class override.
- **Artist task taxonomy: 7 canonical tasks** (see [docs/ARTIST_TASKS.md](docs/ARTIST_TASKS.md))
  — ds-7c43 / P1 #6. v1 ships asset-metadata authoring; safety
  boundary inherits from DESIGNER_SAFETY.md verbatim.
- **Engineer agent CREATE parity** (see [docs/ENGINEER_PARITY.md](docs/ENGINEER_PARITY.md))
  — ds-e7e0 / P1 #7. Engineer agents = polecats (existing pogo infra);
  full create surface for fork code; no designer-style safety-class
  system. Baseline merges still go via PR + review.

## Goals

- Three role-streams scoped + tooled: artists, designers, engineers.
- Conversational UX, NOT Discord.
- Agent role-fit per stream: support for artist + designer, full
  create-parity for engineering.
- Baseline gamedev-pipeline repo with fork-per-project workflow.
- Unblocks mg-4075 Multiplayer World (the next gamedev project).

## Constraints + risks

- **Scope creep**: three role-streams in parallel could never ship.
  Mitigation: architect scopes v1 to ONE stream first; **designer
  recommended** (per director).
- **Form-factor lock-in**: picking the conversational shell wrong
  costs migration later. Mitigation: architect decides at v1 with
  rollback documented.
- **Baseline-fork dependency-management**: open architect problem
  (how do forks pull baseline updates).

## Acceptance criteria

- Baseline gamedev-pipeline repo exists with fork workflow documented.
- v1 ships tooling for ONE role-stream (designer recommended).
- Conversational interface form-factor decided + v1 shipped.
- Programmers have full polecat-author parity.
- mg-4075 Multiplayer World unblocked (next-Project dependency).

## Out of scope

- Building a specific game (mg-4075 handles that).
- Engine-specific tooling at v1.
- Generative asset AI.
- Parallel 3-stream v1 (one stream first; others queue as P1/P2).

## Roadmap

Full canonical list with intent + Filing lines: [ROADMAP.md](ROADMAP.md).
3-tier P0 / P1 / P2 structure scoping v1 around the designer
role-stream first, with artist + engineer streams as follow-on tiers.
Form-factor decision + baseline-fork model are gating P0 items.
