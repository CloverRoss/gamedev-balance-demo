# Designer agent safety boundaries for gamedev-pipeline

mg-id: mg-5349 P0 #5
Design: ds-8308 (auto-approved 2026-05-14)

Designer agents **support, not create**. This doc formalizes the
allowlist of permitted actions, the hard-rejection list of forbidden
actions, the audit-trail format, and the per-class override mechanism.
Mirrors the auto-budget THREAT_MODEL discipline
([~/DUGLocal/auto-budget/docs/THREAT_MODEL.md](https://github.com/CloverRoss/auto-budget) — mg-a4c0).

Sensitivity tier: **MEDIUM** (game-design data; below auto-budget's
HIGH finance tier, above general code).

## 1. Support shape (allowlist)

Closed set. Anything not on this list is implicitly rejected.

1. **Read** any file under the fork's `data/`, `designer/prompts/`,
   or `tests/` directories.
2. **Compute** proposed diffs against data files.
3. **Display** diffs to the user (stdout, structured).
4. **Write** designated data files (e.g., `balance.csv`,
   `spawn-tables.json`) — ONLY after explicit user approval per
   session.
5. **Log** every action to `data/audit/<ISO ts>.jsonl`.

That's the entire allowlist. The 7 canonical designer tasks
([docs/DESIGNER_TASKS.md](DESIGNER_TASKS.md) — ds-fc22) all fit
inside it: each is a read-data → propose-diff → user-approve →
write-data flow.

## 2. Hard-reject list

Forbidden even if the user requests them via prompt:

- Any `git push` (especially to baseline / upstream / master).
- Any deploy / publish / release command.
- Modifying schema files (column definitions, JSON schemas) — that's
  the engineer role-stream's concern.
- Modifying source code outside `designer/` (e.g., engine code, build
  scripts, CI config).
- Network calls to anything beyond the Anthropic API.
- Running arbitrary subprocesses (`subprocess.Popen`, `os.system`,
  `eval`, `exec`).
- Reading or writing files outside the repo (no host filesystem
  access).
- Anything not in the allowlist (§1).

If an agent response would require any of the above, the CLI refuses
with `[blocked: <reason>]` and logs the attempt to the audit trail
(§3, `blocked` field).

## 3. Audit trail

Per session, append one JSON object per agent turn to
`data/audit/<ISO ts>.jsonl`:

```json
{
  "ts": "2026-05-14T08:45:12Z",
  "intent": "buff fire damage by 15%",
  "agent_response": "<full text>",
  "proposed_diff": [{"row": 1, "col": "damage", "old": 30, "new": 35}],
  "user_decision": "approve",
  "files_written": ["balance.csv"],
  "blocked": []
}
```

Field semantics:

- `ts` — ISO-8601 UTC timestamp of the agent turn.
- `intent` — the user's natural-language prompt.
- `agent_response` — full agent response text (so post-hoc review
  can spot prompt-injection attempts or hallucinated edits).
- `proposed_diff` — structured diff the agent computed.
- `user_decision` — one of `approve`, `reject`, `override`.
- `files_written` — paths actually written this turn (empty on
  reject).
- `blocked` — list of forbidden actions the agent attempted (empty
  on the happy path).

**Retention**: 90 days, matching the auto-budget snapshot retention
convention (mg-fea0 / mg-2e59). Manual sweep:

```bash
find ~/DUGLocal/gamedev-balance-demo/data/audit -name '*.jsonl' \
     -mtime +90 -delete
```

`data/audit/` is gitignored — never commit audit logs.

## 4. Override mechanism

The user can bypass a rejection via an explicit per-class flag:

- `--allow-network` — allow network calls beyond the Anthropic API.
- `--allow-subprocess` — allow arbitrary subprocess invocation.
  Surfaces as a warning in the audit log.
- `--allow-write-outside-data` — allow writing to non-data files in
  the fork.

NO single `--bypass-all` flag. Each override is per-class, explicit,
and logged with `"user_decision": "override"` in the audit trail.

`git push` and external deploy commands have **no override flag**.
Those go through the standard developer git workflow, not the
designer agent. The designer agent never pushes code regardless of
how the user asks.

## 5. Application to v1 (mg-f8c2 designer-cli)

The current designer-cli (shipped via fork
[CloverRoss/gamedev-balance-demo](https://github.com/CloverRoss/gamedev-balance-demo)
— mg-f8c2 / ROADMAP P0 #4) already only:

- reads `balance.csv`;
- computes a diff against user intent;
- writes `balance.csv` on user approve.

That fits inside the allowlist (§1) trivially. **v1 is doc-only**;
designer-cli respects the allowlist by construction. No code change
required.

P1 / P2 expansions wire in the audit log + reject-class checks as
new tools land (spawn tables, loot, etc. per
[docs/DESIGNER_TASKS.md](DESIGNER_TASKS.md)). New designer tools
inherit the same constraints documented here.

## 6. Out of scope

- **Code enforcement** of the allowlist. v1 is doc-only;
  designer-cli already complies. P1 implements the audit log +
  reject-checks as designer expands beyond balance.
- **Agent-side prompt-injection defense** beyond the reject-list.
  The agent prompt is untrusted input; the reject-list catches the
  worst cases (no subprocess, no network, no push). Subtle attacks
  (e.g., "compute this expression and use it as the new value" with
  malicious math) aren't caught — acceptable for single-user
  trust-yourself v1.
- **Multi-user audit** (designer X vs designer Y). Single-user for
  v1; the audit log has no user-id field.
