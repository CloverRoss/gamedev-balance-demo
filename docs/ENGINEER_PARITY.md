# Engineer agent CREATE parity for gamedev-pipeline

mg-id: mg-5349 P1 #7
Design: ds-e7e0 (auto-approved 2026-05-14)

Engineer agents have **full CREATE parity with polecat authors** — the
inverse of the designer SUPPORT model
([docs/DESIGNER_SAFETY.md](DESIGNER_SAFETY.md) — ds-8308). Per Vision
(see [README.md](../README.md#vision)): humans primary; agents support
every stream EXCEPT engineering, where agents can also create.

This is a pin-the-boundary doc. The polecat infrastructure already
provides this surface — engineer agents ARE polecats dispatched for
engineering tasks. No new infra; just confirms the existing pogo flow
applies to gamedev-pipeline forks the same way it applies to bridget /
director / etc.

## 1. CREATE parity definition

Engineer agents (= polecats) can:

1. **Create / edit / delete** any source file in the fork (Python,
   Swift, Go, JSON config, CI YAML — anything the fork uses).
2. **Run tests** (`./test.sh`, `pytest`, `swift test`, `go test ./...`,
   `npm test`, etc.).
3. **Commit + push** to fork branches.
4. **Open PRs** against the fork's main branch.
5. **Update CHANGELOG.md** + docs as part of the change.

That's the polecat author surface. Engineer parity = same surface.

Contrast with the designer allowlist (DESIGNER_SAFETY.md §1), which is
read-data + propose-diff + write-data-on-approve — no commits, no
pushes, no source code. Engineer agents have all of that AND general
code authorship.

## 2. Still NOT allowed

Even with CREATE parity, engineer agents do not:

- **Direct-merge to baseline (gamedev-pipeline) main** — requires PR +
  Clover's approval. Engineer agents don't auto-merge to baseline.
- **Deploy / publish to production** — out of scope for the
  gamedev-pipeline pattern entirely. Game shipping is a separate
  workflow.
- **Modify schema files in BASELINE without explicit cross-fork
  architect review** — schemas are cross-fork-affecting; changes there
  ripple. Engineer agents in a FORK can change the fork's schema;
  baseline schema PRs go through architect design-then-polecat (the
  existing flow).
- **Touch files outside their assigned task scope** — per polecat
  discipline (already in `~/.pogo/agents/templates/polecat.md`).

## 3. Prompt location

`~/.pogo/agents/templates/polecat.md` — the existing polecat template.

Engineer agents reuse this template + the per-task body filed by
architect via `mg new --type=task`. No gamedev-pipeline-specific
engineer prompt is needed in the baseline. Per-task body provides the
gamedev context.

## 4. Audit

Same as polecat audit — existing pogo infra:

- **pogod's events.log** captures spawn / progress / completion.
- **Commit history in the fork** shows what was changed.
- **PR descriptions** reference the mg task id.
- **mg item itself** tracks status (`claimed` → `done`).

No new audit surface for engineer agents specifically. Contrast with
designer audit (DESIGNER_SAFETY.md §3), which writes per-turn JSONL to
`data/audit/` because the designer SUPPORT surface is the only record
of what the agent proposed vs. what got written. Engineer agents leave
their record in normal git commits + PRs.

## 5. Override / sandbox

**None.** There is no designer-style safety-class system for engineer
agents (per Vision: engineer = full CREATE parity). The polecat
template already encodes its own discipline:

- Don't touch what wasn't asked.
- Test before commit.
- Push to feature branch only.
- Submit via refinery; never direct-push to main.

Engineer-as-polecat inherits that. No `--allow-network` /
`--allow-subprocess` / `--allow-write-outside-data` flags, because
there's no corresponding reject list to override against — the polecat
surface is already permissive.

If a per-fork engineer-agent constraint is needed later (e.g.,
"don't touch the asset bundle code in this fork"), file a separate
idea. Adds a fork-specific prompt addendum; doesn't change the
baseline.

## 6. Verification

**v1 is doc-only.** No synthetic verification task. The first real
engineering task on a gamedev fork is the natural smoke.

When that task hits (e.g., "add new column `mana_regen` to balance.csv
schema + update parser" on gamedev-balance-demo), verify the standard
architect-design + polecat-execute flow works end-to-end:

1. Architect designs (ds-XXXX with task body).
2. Architect files `mg new --type=task --repo=<fork>`.
3. Mayor dispatches polecat.
4. Polecat creates files / runs tests / commits / pushes / opens PR.
5. Clover reviews + merges.

This is the existing pogo flow; no new infra. ENGINEER_PARITY.md just
confirms it applies to gamedev-pipeline forks the same way it applies
to other repos in the pogo ecosystem.

## 7. Out of scope

- **Building a synthetic verification smoke task** — first real
  engineering task on a gamedev fork is the natural verification.
- **Per-fork engineer-agent prompt additions** — defer; baseline
  polecat.md is sufficient.
- **Multi-engineer-agent coordination** (multiple polecats parallel on
  the same fork) — defer; pogo handles serialization via mg item
  assignment.
