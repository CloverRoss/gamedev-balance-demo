# gamedev-balance-demo

v1 prototype for the **balance-sheet authoring** designer task.
First substantive code shipped from gamedev-pipeline (mg-5349 P0 #4).

See [docs/DESIGNER_V1.md](docs/DESIGNER_V1.md) for the walkthrough.

mg-id: mg-5349 P0 #4
Design: ds-5cb7 (approved 2026-05-14)
Upstream: [CloverRoss/gamedev-pipeline](https://github.com/CloverRoss/gamedev-pipeline)

## Quick start

```bash
export ANTHROPIC_API_KEY=sk-ant-...
pip install -r requirements.txt
python designer/cli.py balance "buff fire damage by 15%"
```

The CLI shows a structured diff. Type `y` to write `balance.csv`.

## What this demo proves

The shape of the agent-assisted-edit flow per ds-5cb7:

1. Designer states a natural-language intent.
2. Agent (Anthropic API) returns a structured diff: per-cell
   `{name, column, old_value, new_value}` edits.
3. CLI prints the diff for review.
4. Designer approves (y / n).
5. On approve, CLI writes the CSV. On reject, nothing changes.

## Repo layout

- `balance.csv` — sample data.
- `designer/cli.py` — the CLI entrypoint.
- `designer/prompts/balance.md` — system prompt + few-shot examples.
- `tests/test_balance_cli.py` — unit tests (Anthropic client mocked).
- `docs/DESIGNER_V1.md` — walkthrough + design notes.

## Relationship to baseline

Sibling of `CloverRoss/gamedev-pipeline` via the
`upstream`-remote pattern from
[docs/FORK_MODEL.md](docs/FORK_MODEL.md). Improvements that belong
upstream flow back via cross-repo PR.
