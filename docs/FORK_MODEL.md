# Baseline-fork dependency model for gamedev-pipeline

mg-id: mg-5349 P0 #2
Design: ds-4501 (auto-approved 2026-05-14)

## 1. Decision

**fork-with-upstream-remote** (standard git fork pattern).

Each game project is a downstream repo that branched from the
`gamedev-pipeline` baseline. Updates flow via `git pull upstream`.
No new tooling; the standard git workflow that every developer
already knows.

## 2. Options surveyed

### Option A — fork-with-upstream-remote (PICKED)

Standard git fork pattern. Each game fork is a full clone of
baseline; tracks baseline as the `upstream` remote.

- Fork creation: `gh repo fork CloverRoss/gamedev-pipeline --clone --remote=upstream`
  (or manual equivalent).
- Updates: `git fetch upstream && git merge upstream/main` (or
  rebase — fork's choice).
- Conflict resolution: standard git merge.
- No new tooling.

**Pros:** standard git pattern; whole-repo inheritance matches
how gamedev-pipeline is consumed; `gh` makes fork creation a
one-liner; PRs back to baseline are trivial.
**Cons:** divergent forks can accumulate painful merges if
fork-vs-baseline discipline slips (see §5 Risks).

### Option B — git subtree

Subtree allows PARTIAL-repo inheritance — baseline lives in a
`baseline/` subdir, custom code lives alongside.

**Pros:** good when a fork wants to mix baseline with lots of
unrelated custom code.
**Cons:** gamedev-pipeline IS the whole fork (not a piece of it),
so subtree adds friction without benefit. Subtree commands are
less familiar than plain remotes.

### Option C — git submodule

Fork has a submodule pointing at baseline.

**Pros:** explicit pinning of baseline version.
**Cons:** forces every cloner to know `git submodule update
--init`. Fragile (detached HEADs, submodule pointer drift).
Overkill for a solo-dev context.

### Option D — Private PyPI / package registry

Baseline as a versioned package; forks pip-install it.

**Pros:** cleanest version pinning in theory.
**Cons:** weakest fit for the "fork inherits everything +
customizes on top" pattern. Requires hosting a private package
registry — heavyweight infra for a solo developer.

## 3. Why fork-with-upstream wins

1. **Solo-dev simplicity** — standard git pattern; no new tooling
   to learn or maintain.
2. **Whole-repo inheritance match** — gamedev-pipeline IS the
   fork's baseline (not a piece of it). Fork pattern matches that
   shape; subtree/submodule don't.
3. **Familiar conflict resolution** — `git merge` is what every
   developer already knows; no bespoke conflict workflow.
4. **`gh` CLI integration** — `gh repo fork` makes setup one
   command end-to-end.
5. **Upstream contributions easy** — forks can `gh pr create
   --repo CloverRoss/gamedev-pipeline` to push improvements back
   to baseline. Bidirectional flow with zero extra plumbing.

## 4. Procedures

### Fork creation

```bash
gh repo fork CloverRoss/gamedev-pipeline \
    --clone --remote-name=upstream \
    --fork-name=gamedev-<projectname>
cd gamedev-<projectname>
# Customize for the game project.
```

The forked repo lives at `CloverRoss/gamedev-<projectname>`.
Baseline is the `upstream` remote; `origin` points at the fork.

### Pulling baseline updates

```bash
cd gamedev-<projectname>
git fetch upstream
git merge upstream/main
# Resolve conflicts if any (see below).
git push origin main
```

Or, if the fork prefers a linear history:

```bash
git fetch upstream
git rebase upstream/main
git push origin main  # may need --force-with-lease after rebase
```

Fork chooses merge vs. rebase. Solo forks tend to prefer rebase;
forks with collaborators prefer merge.

### Conflict resolution

Standard git merge conflict workflow:

1. `git status` to see conflicting files.
2. Resolve in editor.
3. `git add <resolved-files>`.
4. `git commit` (merge commit) or `git rebase --continue`.

If conflicts are dense + the fork has diverged hard:

- `git diff upstream/main -- <path>` to see what baseline changed
  for a specific file.
- Cherry-pick specific commits instead of merging the full upstream:
  `git cherry-pick <commit>`.

### Pushing fork improvements upstream

If a fork develops something reusable (a tool fix, a doc
clarification, a generic helper), PR it back to baseline:

```bash
# In the fork repo, with the change on a topic branch.
git push origin <topic-branch>
gh pr create --repo CloverRoss/gamedev-pipeline \
    --base main --head CloverRoss:<topic-branch>
```

Standard cross-repo PR. Baseline reviews and merges as usual.

## 5. Risks + discipline

- **Fork divergence** — if a fork accumulates many
  baseline-conflicting changes, merges get painful.
  Mitigation: keep baseline-relevant changes IN baseline (PR
  them back); keep game-specific changes IN the fork. Document
  this discipline in the fork's own README.
- **Stale upstream tracking** — if a fork forgets to `git fetch
  upstream` for months, the diff becomes huge.
  Mitigation: P1 #8 (baseline-fork sync drill) will exercise a
  real upgrade and surface friction modes.

## 6. Out of scope

- **Code** — this is a decision doc only; no fork-setup script.
- **First fork creation** — happens when Clover starts mg-4075
  (Multiplayer World) or another concrete game project.
- **CI for cross-fork sync** — deferred; if friction surfaces in
  practice (P1 #8 drill), revisit as a follow-on.
- **Auto-detect baseline updates** (notification when upstream
  ships) — deferred; manual `git fetch upstream` is fine for v1.
