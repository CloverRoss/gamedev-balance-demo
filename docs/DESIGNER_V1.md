# Designer v1 — balance-sheet authoring walkthrough

mg-id: mg-5349 P0 #4
Design: ds-5cb7 (approved 2026-05-14)

Single-pass agent-assisted edit on `balance.csv`. The designer states
an intent; the agent proposes a structured diff; the designer
approves; the CLI writes the file.

## 1. Setup (one time)

```bash
git clone git@github.com:CloverRoss/gamedev-balance-demo.git
cd gamedev-balance-demo

# Anthropic API key — the same env var the SDK reads natively.
export ANTHROPIC_API_KEY=sk-ant-...

# Install (any Python 3.11+ environment with pip):
pip install -r requirements.txt
```

## 2. Run the demo

```bash
python designer/cli.py balance "buff fire damage by 15%"
```

Expected interaction:

```
Proposed edits:
  Fireball.damage: 30 → 35
  Dragon's Breath.damage: 80 → 92
  Inferno.damage: 55 → 63
  Cinder.damage: 10 → 12

notes: Increased damage on all fire-type abilities by 15% (rounded).
Apply these edits? [y/N] y
Wrote 4 edit(s) to balance.csv.
```

After typing `y`, `balance.csv` is updated in place. `git diff` to
review.

## 3. Other intents to try

```bash
# Target a single row by name.
python designer/cli.py balance "Heal should cost 20 mana instead"

# Skip the prompt for scripted edits.
python designer/cli.py balance "halve all ice damage" --apply

# Point at a different sheet.
python designer/cli.py balance "raise mana_shield hp to 50" --csv path/to/other.csv
```

## 4. What's in this demo

- `balance.csv` — sample data (15 rows; columns: `name`, `type`,
  `damage`, `hp`, `mana_cost`).
- `designer/cli.py` — the CLI. Reads CSV → prompts Anthropic →
  parses structured diff → prompts y/n → writes.
- `designer/prompts/balance.md` — system prompt + few-shot examples
  teaching the agent the schema and output format.
- `tests/test_balance_cli.py` — unit tests with the Anthropic
  client mocked (no network during CI).

## 5. Output contract (so you can audit failures)

The model is instructed to return JSON of the shape:

```json
{
  "edits": [
    {"name": "Fireball", "column": "damage", "old_value": 30, "new_value": 33}
  ],
  "notes": "..."
}
```

`apply_edits` verifies each `old_value` matches what's currently in
the spreadsheet; if the model invents a stale value, the write
aborts before touching disk.

## 6. Limits of v1 (deferred to follow-ons)

- **No multi-turn refinement.** One intent → one diff → approve or
  abort. Refining means re-running with a new intent.
- **One task only** (balance). Spawn / loot / config etc. are
  separate substrate work; this is the proof of the flow.
- **Single user, single file.** No locking, no concurrent edits.
- **No richer UI.** CLI is the v1 substrate per ds-5cb7; web /
  native are P1/P2.

## 7. Repo relationship

This repo is a sibling of `CloverRoss/gamedev-pipeline` (the
baseline). The `upstream` remote points back at baseline so
improvements that belong upstream can flow back via cross-repo PR
per [FORK_MODEL.md](FORK_MODEL.md).

> Note: GitHub blocks single-account parent+fork pairs, so this
> repo was created directly (not via `gh repo fork`) but follows
> the same `origin`/`upstream` remote layout. Functionally
> equivalent for the demo's purpose.
