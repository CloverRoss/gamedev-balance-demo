# Changelog

## v1 — designer-cli for balance-sheet authoring

- Added `designer/cli.py` + `designer/prompts/balance.md` +
  `balance.csv` + `tests/test_balance_cli.py` + `docs/DESIGNER_V1.md`.
- Single-pass agent-assisted-edit flow (intent → diff → approve →
  write) on the CLI substrate per ds-5cb7. First substantive code
  task for gamedev-pipeline. (ds-5cb7 / mg-5349 P0 #4)

## Inherited from baseline (gamedev-pipeline)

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
