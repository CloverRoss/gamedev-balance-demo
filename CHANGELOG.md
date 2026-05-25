# Changelog

## v0.1.1 (2026-05-25) — Ocean migration
- Decoupled "Claniel-style standalone" framing per pj-f225 / ds-f225. Form-factor decision content unchanged; renamed to "Python-CLI standalone" to remove Claniel cross-reference. Claniel is a separate eventual Product per an-0f0d revise.

## Unreleased

- Added docs/ENGINEER_PARITY.md. Engineer agents = polecats (existing
  pogo infra). CREATE parity for fork code (create / edit / delete /
  test / commit / push / PR / changelog); baseline merges still go via
  PR + Clover review. No designer-style safety-class system (per
  Vision). Polecat template + discipline applies. First real
  engineering task on a gamedev fork is the natural verification —
  v1 is doc-only. ROADMAP P1 #7 marked SHIPPED. (ds-e7e0 / mg-5349 P1 #7)
- Added docs/ARTIST_TASKS.md. 7 canonical artist tasks per Vision
  (data producers): metadata, variants, bundles, atlas, audio cues,
  animation timing, deprecation. Each with input/output example.
  Mirrors DESIGNER_TASKS.md shape. v1 ships asset-metadata authoring
  via fork gamedev-balance-demo (`artist/cli.py` alongside
  `designer/cli.py`). Safety boundary inherits from DESIGNER_SAFETY.md
  verbatim. ROADMAP P1 #6 marked SHIPPED. (ds-7c43 / mg-5349 P1 #6)
- Revised docs/FORM_FACTOR.md per ds-5cb7 framework clarification
  (Claniel = different initiative, not gamedev-pipeline substrate).
  v1 CLI substrate; UI substrate decision deferred. Original options
  table kept for historical context. (mg-5349 P0 #1 retro-fix)
- Added docs/DESIGNER_SAFETY.md. Designer agent allowlist (5 actions)
  + hard-reject list (8 forbidden classes) + 90-day audit trail format
  + per-class override mechanism. Designer-cli (mg-f8c2) already
  complies; P1 adds code enforcement + audit log. Closes mg-5349 P0 v1.
  (ds-8308 / mg-5349 P0 #5)
- P0 #4 SHIPPED via fork
  [gamedev-balance-demo](https://github.com/CloverRoss/gamedev-balance-demo)
  (PR [#1](https://github.com/CloverRoss/gamedev-balance-demo/pull/1)).
  v1 designer-cli for balance-sheet authoring on the CLI substrate.
  ROADMAP P0 #4 marked SHIPPED with link to fork. (ds-5cb7 / mg-5349 P0 #4)
- Added docs/DESIGNER_TASKS.md. 7 canonical designer tasks per Vision
  (data manipulators / pipeline entry): balance, spawn, loot, content
  config, item, encounter, quest-data. Each with input/output example.
  Provides candidate surface for P0 #4 conversational UX prototype.
  (ds-fc22 / mg-5349 P0 #3)
- Added docs/FORK_MODEL.md. v1 fork model: standard git
  fork-with-upstream-remote (`gh repo fork` + `git pull upstream`).
  Rationale: solo-dev simplicity, whole-repo inheritance, familiar
  git merge for conflicts. Pull updates via `git fetch upstream &&
  git merge upstream/main`. (ds-4501 / mg-5349 P0 #2)
- Added docs/FORM_FACTOR.md. v1 form-factor: Claniel-style standalone
  (Clover's existing chat app). Rationale: fastest-to-v1,
  owner-controlled, conversational-by-design, minimal infra. Rollback
  path documented; data layer decoupled from UI so swap costs
  ~2-3 weeks. (ds-a8c9 / mg-5349 P0 #1)
