# Game Dev Pipeline Roadmap

mg-id: mg-5349
Status: Ready for Kickoff 2026-05-14

Each item has an explicit **Filing:** line for mayor's `mg new` use.
v1 scopes around the **designer role-stream** first per director's
recommendation. Artist + engineer streams follow in P1/P2.

## P0 — must ship for v1 (designer role-stream MVP)

### 1. Form-factor decision + design-by-options brief — SHIPPED
Architect surveys options (Claniel-style standalone / Slack tool /
in-engine plugin / web app). Picks one for v1 with documented rationale,
rollback path, and cost-of-migration estimate. No code — decision doc.

**Decision:** Claniel-style standalone — see [docs/FORM_FACTOR.md](docs/FORM_FACTOR.md) (ds-a8c9).

**Filing:** `idea: form-factor decision for gamedev-pipeline (mg-5349 P0 #1)`

### 2. Baseline-fork dependency-management model — SHIPPED
How do per-game forks of gamedev-pipeline consume baseline updates?
Options: git subtree, git submodule, package-manager registry, vendoring.
Architect picks one + documents the upgrade procedure. No fork yet —
just the model + procedure.

**Decision:** fork-with-upstream-remote — see [docs/FORK_MODEL.md](docs/FORK_MODEL.md) (ds-4501).

**Filing:** `idea: baseline-fork dependency model for gamedev-pipeline (mg-5349 P0 #2)`

### 3. Designer role-stream task taxonomy — SHIPPED
What does the designer DO day-to-day? Director's vision says
"data manipulators / pipeline entry". Architect enumerates 5-10
canonical designer tasks (e.g., spawn-table editing, balance-sheet
authoring, content-config tuning) with input/output examples.

**Decision:** 7 canonical designer tasks — see [docs/DESIGNER_TASKS.md](docs/DESIGNER_TASKS.md) (ds-fc22).

**Filing:** `idea: designer role-stream task taxonomy (mg-5349 P0 #3)`

### 4. Conversational UX prototype for one designer task — SHIPPED
Pick the smallest taxonomy item from P0 #3. Build a minimum-viable
conversational flow (input → agent-assisted-edit → output → human
review). Use the form-factor from P0 #1. Ship to a private fork that
Clover can exercise.

**Decision:** CLI substrate; balance-sheet authoring as v1 task — see
ds-5cb7. Shipped via fork
[CloverRoss/gamedev-balance-demo](https://github.com/CloverRoss/gamedev-balance-demo)
(PR [#1](https://github.com/CloverRoss/gamedev-balance-demo/pull/1)).
Single-pass agent-assisted edit on `balance.csv` (intent → diff →
approve → write).

**Filing:** `idea: conversational designer UX v1 (mg-5349 P0 #4)`

### 5. Designer-stream agent role-fit + safety boundaries — SHIPPED
Designer agents SUPPORT, not CREATE. Document the support shape
(suggest edits, validate inputs, surface conflicts) + the
hard-rejection list (anything that touches deploy / publish / write
to gamedev master). Mirror auto-budget threat-brief discipline.

**Decision:** allowlist (5 actions) + hard-reject list (8 forbidden
classes) + 90-day audit trail + per-class override flags — see
[docs/DESIGNER_SAFETY.md](docs/DESIGNER_SAFETY.md) (ds-8308).
designer-cli (mg-f8c2) already complies by construction.

**P0 v1 of mg-5349 COMPLETE.** All 5 P0 items shipped.

**Filing:** `idea: designer agent role-fit + safety (mg-5349 P0 #5)`

## P1 — operational + next role-stream

### 6. Artist role-stream task taxonomy + v1 tooling — SHIPPED
Mirror of P0 #3 + #4 for the artist stream. Director's vision says
"data producers". Architect picks one artist task; ships conversational
flow.

**Decision:** 7 canonical artist tasks — see [docs/ARTIST_TASKS.md](docs/ARTIST_TASKS.md) (ds-7c43).
v1 task: asset-metadata authoring. Shipped via fork
[CloverRoss/gamedev-balance-demo](https://github.com/CloverRoss/gamedev-balance-demo)
alongside the designer CLI (`artist/cli.py` + `data/assets-metadata.json` +
`docs/ARTIST_V1.md`). Same CLI substrate + safety boundary as designer
(ds-5cb7 + ds-8308).

**Filing:** `idea: artist role-stream task taxonomy + v1 (mg-5349 P1 #6)`

### 7. Engineer role-stream agent CREATE parity — SHIPPED
Engineering agents have full create-parity with polecat authors.
Document the create boundary + verify polecat-style flow works on
gamedev-pipeline forks (architect-design + polecat-execute path).

**Decision:** Engineer agents = polecats; CREATE parity for fork code
(create / edit / delete / test / commit / push / PR / changelog). No
designer-style safety-class system (per Vision). Polecat template +
discipline applies. Baseline merges still go via PR + Clover review.
First real engineering task on a gamedev fork is the natural
verification — see [docs/ENGINEER_PARITY.md](docs/ENGINEER_PARITY.md)
(ds-e7e0).

**Filing:** `idea: engineer role-stream CREATE parity (mg-5349 P1 #7)`

### 8. Baseline-fork sync drill
Run a real upgrade of baseline → fork using the procedure from P0 #2.
Document drift modes, conflict resolution, rollback. Required before
P2 multi-fork work.

**Filing:** `idea: baseline-fork sync drill (mg-5349 P1 #8)`

## P2 — multi-stream operation

### 9. Cross-stream pipeline handoffs
Artist output → designer input; designer output → engineer input.
Document the contract per handoff. Test with one example chain.

**Filing:** `idea: cross-stream pipeline handoffs (mg-5349 P2 #9)`

### 10. mg-4075 Multiplayer World unblock checklist
Concrete list of what mg-4075 needs from this pipeline. Verify each
item is in place. Mark this Project complete when checklist clears.

**Filing:** `idea: mg-4075 unblock checklist (mg-5349 P2 #10)`
