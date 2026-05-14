# Changelog

## Unreleased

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
