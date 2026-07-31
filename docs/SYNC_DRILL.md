# Baseline-fork sync drill — first real upgrade

mg-id: mg-5349 P1 #8
Design: ds-cac6 (auto-approved 2026-05-14)
Procedure: ../docs/FORK_MODEL.md (mg-ddb4)
Date run: 2026-05-14

Captured from REAL behavior of syncing this fork
(`CloverRoss/gamedev-balance-demo`) from baseline
(`CloverRoss/gamedev-pipeline`). Not a template — what
actually happened, the first time.

## 1. Pre-sync state

Fork branch: `main`. Pre-sync SHA:

```
15a318c8edd3e0c097a5650d26e009b357415f1d
docs: add DESIGNER_TASKS.md with 7 canonical designer tasks (mg-4aae)
```

Baseline (`upstream/main`) at the time of fetch:

```
02608c1 docs: add ENGINEER_PARITY.md (engineer=polecat full CREATE parity) (mg-88ab)
a4a8240 docs: add ARTIST_TASKS.md taxonomy + mark P1 #6 SHIPPED (mg-91a2)
199d49b docs: revise FORM_FACTOR.md per ds-5cb7 framework clarification (mg-0387)
fdd77bc docs: mg-5349 P0 v1 ALL SHIPPED (5/5)
9654aa8 docs: add DESIGNER_SAFETY.md (allowlist + reject + audit + override) (mg-8888)
677dedb docs: mark P0 #4 SHIPPED via gamedev-balance-demo fork (mg-f8c2)
15a318c docs: add DESIGNER_TASKS.md with 7 canonical designer tasks (mg-4aae)
```

So baseline was **6 commits ahead** of fork's `main`. Fork's
`main` was a direct ancestor of `upstream/main` — no
divergent commits on `main` itself. Note: the fork's own
designer-cli v1 work lives on the `designer-cli-v1` feature
branch (PR #1 still open at sync time), not on `main`.

## 2. Sync command run

Literal commands, in order, from the fork checkout:

```bash
cd ~/DUGLocal/gamedev-balance-demo
git checkout main
PRE_SHA=$(git rev-parse HEAD)    # 15a318c...
git fetch upstream
git merge upstream/main
MERGE_SHA=$(git rev-parse HEAD)  # 02608c1...
git push origin main
```

## 3. What changed

`git merge upstream/main` reported:

```
Updating 15a318c..02608c1
Fast-forward
 CHANGELOG.md            |  28 ++++++++++
 README.md               |  14 ++++-
 ROADMAP.md              |  37 +++++++++++--
 docs/ARTIST_TASKS.md    | 142 +++++++++++++++++++++++++++++++++++++++++++++++
 docs/DESIGNER_SAFETY.md | 143 ++++++++++++++++++++++++++++++++++++++++++++++++
 docs/ENGINEER_PARITY.md | 126 ++++++++++++++++++++++++++++++++++++++++++
 docs/FORM_FACTOR.md     |  30 ++++++++--
 7 files changed, 510 insertions(+), 10 deletions(-)
 create mode 100644 docs/ARTIST_TASKS.md
 create mode 100644 docs/DESIGNER_SAFETY.md
 create mode 100644 docs/ENGINEER_PARITY.md
```

Three new files brought in (`ARTIST_TASKS.md`,
`DESIGNER_SAFETY.md`, `ENGINEER_PARITY.md`). Four files
updated in place (`README.md`, `CHANGELOG.md`, `ROADMAP.md`,
`docs/FORM_FACTOR.md`).

## 4. Drift modes encountered

**None.** The merge was a **fast-forward** — fork's `main`
had not yet diverged from baseline. Why:

- The fork's customizations (`designer/cli.py`, `balance.csv`,
  `tests/`, fork-flavoured `README.md` + `CHANGELOG.md`,
  `docs/DESIGNER_V1.md`) all live on the `designer-cli-v1`
  feature branch, with PR #1 still open.
- `main` itself was the original baseline subset at fork-
  creation time. So baseline could fast-forward straight on
  top.

No conflicts. No "theirs/ours" decisions. No fork-only files
to preserve. This is the **simplest possible drift profile**:
fork has independent branches but hasn't merged them to its
own `main` yet.

## 5. Resolution approach

N/A — clean fast-forward, no resolution needed.

The interesting resolution case will surface on the **next**
sync, once `designer-cli-v1` (PR #1) lands on fork `main`.
At that point fork's `README.md` and `CHANGELOG.md` will be
the fork-customized versions, and a future baseline edit to
those files will produce real merge conflicts. The
recommended approach when that happens:

- For **fork-flavoured files** the fork has rewritten end-to-
  end (`README.md`, `CHANGELOG.md`): take `ours` on merge, then
  hand-pick any genuinely-new baseline content (e.g. new
  changelog entries describing baseline-side additions) into
  the fork's prose.
- For **shared docs the fork hasn't touched** (e.g.
  `docs/FORM_FACTOR.md`): take `theirs` — the fork is just a
  consumer of these.
- For **fork-only files** (`docs/DESIGNER_V1.md`, `designer/`,
  `balance.csv`, `tests/`): baseline never touches them, so no
  merge interaction.

## 6. Test outcome

No tests on fork `main` at sync time — the test suite
(`tests/test_balance_cli.py`, 12 pytest tests) lives on
`designer-cli-v1` and will land on `main` when PR #1 merges.
`pytest tests/` post-merge would have errored with "no tests
collected".

The merge brought in only docs and Markdown files; no Python
under sync. So even if there had been tests, this particular
sync would not have been able to break them.

For future syncs (post-PR-#1): the test step becomes
meaningful and should run before pushing the merge.

## 7. Rollback drill

After pushing the merged `main`, the rollback drill was run
in full against the live `origin/main`. Commands and
verification:

```bash
# Step 1: reset locally to pre-sync.
git reset --hard 15a318c8edd3e0c097a5650d26e009b357415f1d

# Step 2: force-push (with lease) to publish the rollback.
git push origin main --force-with-lease
# remote: + 02608c1...15a318c main -> main (forced update)

# Step 3: verify origin/main is back at pre-sync state.
git log --oneline -3
# 15a318c docs: add DESIGNER_TASKS.md ...
# 69d2dbe docs: add FORK_MODEL.md ...
# 8fa5f43 docs: add FORM_FACTOR.md ...
ls docs/
# DESIGNER_TASKS.md  FORK_MODEL.md  FORM_FACTOR.md
# (ARTIST_TASKS / DESIGNER_SAFETY / ENGINEER_PARITY all gone — confirmed)

# Step 4: re-apply the merge to leave fork in synced state.
git reset --hard 02608c1fc74b22624092ac9c37e276ee1cc70056
git push origin main --force-with-lease
ls docs/
# ARTIST_TASKS.md  DESIGNER_SAFETY.md  DESIGNER_TASKS.md
# ENGINEER_PARITY.md  FORK_MODEL.md  FORM_FACTOR.md
# (synced state restored)
```

Both transitions succeeded:

- pre-sync → synced (via `git merge`),
- synced → pre-sync (via `git reset --hard` + force-push),
- pre-sync → synced again (via `git reset --hard` + force-push).

`--force-with-lease` is safe here because this fork is
solo-controlled (only `cloverross` pushes to it). On a fork
with multiple committers, **prefer `git revert <merge-
commit>` instead** — it adds a new commit that undoes the
merge without rewriting history, so concurrent pushers don't
get stomped.

## 8. Lessons + recommendations

**What worked**
- The `git fetch upstream && git merge upstream/main` recipe
  from `FORK_MODEL.md` worked verbatim. No tooling needed.
- The rollback procedure is mechanical and reversible — pre-
  sync SHA captured before the merge gave a one-line escape
  hatch.

**What to do differently next time**
- **Run the merge in a worktree, not a checkout.** When the
  fork has uncommitted local work (e.g. mid-task on
  `designer-cli-v1`), syncing `main` from the same working
  copy means stashing or switching branches first. A
  throwaway worktree (`git worktree add ../sync-tmp main`)
  would let the sync run without disturbing anything.
- **Use `--no-ff` once the fork has its own commits on
  `main`.** Fast-forward was correct here (fork `main` had no
  divergence), but once `designer-cli-v1` lands, a future
  baseline merge into `main` should produce an explicit merge
  commit so the sync point is visible in `git log --graph`.
- **Capture pre-sync SHA before fetching.** `PRE_SHA=$(git
  rev-parse HEAD)` is a one-second prerequisite that makes
  rollback trivial. Add it to the procedure in `FORK_MODEL.md`.
- **Run tests before pushing the merge.** The fork's `main`
  had none today, but the next sync (post-PR-#1) will. Don't
  push a sync that broke tests.

**Recommended sync cadence**
- **Weekly** while baseline is shipping daily (current state).
  Smaller diffs = smaller chance of real conflicts.
- **On-demand** when the fork is about to touch a file the
  fork sees as "shared with baseline" — sync first, then
  edit, so the fork is editing the latest version.
- **Before any major fork feature work** — sync to a clean
  baseline so the fork branch is a focused diff against
  current upstream.

**For future shared-fork work** (P2 #9 cross-stream
handoffs): the force-push rollback procedure does not
generalize. Replace it with `git revert <merge-commit>` for
forks with multiple committers. Document this when the first
multi-committer fork ships.

**Open follow-ups**
- After PR #1 (`designer-cli-v1`) merges, repeat this drill
  to exercise the real "fork additions preserved" path with
  fork-only files in the tree. The current drill captured
  the trivial-merge case only.
