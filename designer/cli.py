"""Designer CLI for balance-sheet authoring.

Single-pass agent-assisted edit: intent → diff → approve → write.

Usage:
    python designer/cli.py balance "buff fire damage by 15%"

Requires the ANTHROPIC_API_KEY environment variable.
"""

import argparse
import csv
import json
import os
import sys
from pathlib import Path

PROMPTS_DIR = Path(__file__).parent / "prompts"
DEFAULT_MODEL = "claude-opus-4-7"
INT_COLUMNS = {"damage", "hp", "mana_cost"}


def load_csv(path):
    with open(path, newline="") as f:
        reader = csv.DictReader(f)
        fieldnames = reader.fieldnames
        rows = list(reader)
    return fieldnames, rows


def write_csv(path, fieldnames, rows):
    with open(path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def rows_to_csv_str(fieldnames, rows):
    import io
    buf = io.StringIO()
    writer = csv.DictWriter(buf, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(rows)
    return buf.getvalue().rstrip("\n")


def load_prompt(task):
    return (PROMPTS_DIR / f"{task}.md").read_text()


def call_anthropic(system_prompt, user_prompt, client=None, model=DEFAULT_MODEL):
    if client is None:
        import anthropic
        client = anthropic.Anthropic()
    response = client.messages.create(
        model=model,
        max_tokens=2048,
        system=system_prompt,
        messages=[{"role": "user", "content": user_prompt}],
    )
    return "".join(
        block.text for block in response.content if getattr(block, "type", None) == "text"
    )


def parse_diff(raw):
    """Parse the model's JSON response into an edits list.

    Returns (edits, notes) or raises ValueError on bad shape.
    """
    text = raw.strip()
    if text.startswith("```"):
        # Strip a markdown fence if the model added one despite instructions.
        text = text.strip("`")
        if text.startswith("json"):
            text = text[4:]
        text = text.strip("`").strip()
    try:
        payload = json.loads(text)
    except json.JSONDecodeError as e:
        raise ValueError(f"model did not return JSON: {e}") from e
    if not isinstance(payload, dict) or "edits" not in payload:
        raise ValueError("model response missing 'edits' key")
    edits = payload["edits"]
    if not isinstance(edits, list):
        raise ValueError("'edits' must be a list")
    for e in edits:
        for k in ("name", "column", "old_value", "new_value"):
            if k not in e:
                raise ValueError(f"edit entry missing '{k}': {e}")
    return edits, payload.get("notes", "")


def apply_edits(rows, edits):
    """Apply edits in-place to rows. Returns list of (row_index, edit) applied.

    Raises ValueError if a target row is missing or old_value doesn't match.
    """
    by_name = {r["name"]: (i, r) for i, r in enumerate(rows)}
    applied = []
    for edit in edits:
        target = by_name.get(edit["name"])
        if target is None:
            raise ValueError(f"row not found: {edit['name']!r}")
        i, row = target
        column = edit["column"]
        if column not in row:
            raise ValueError(f"column not found: {column!r}")
        current = row[column]
        old = edit["old_value"]
        if column in INT_COLUMNS:
            if int(current) != int(old):
                raise ValueError(
                    f"stale edit on {edit['name']}.{column}: spreadsheet has "
                    f"{current}, edit expected {old}"
                )
            row[column] = str(int(edit["new_value"]))
        else:
            if str(current) != str(old):
                raise ValueError(
                    f"stale edit on {edit['name']}.{column}: spreadsheet has "
                    f"{current!r}, edit expected {old!r}"
                )
            row[column] = str(edit["new_value"])
        applied.append((i, edit))
    return applied


def format_diff(edits, notes):
    if not edits:
        return f"(no edits) {notes}".rstrip()
    lines = []
    for e in edits:
        lines.append(
            f"  {e['name']}.{e['column']}: {e['old_value']} → {e['new_value']}"
        )
    if notes:
        lines.append("")
        lines.append(f"notes: {notes}")
    return "\n".join(lines)


def confirm(prompt="Apply these edits? [y/N] ", stream=None):
    stream = stream or sys.stdin
    print(prompt, end="", flush=True)
    answer = stream.readline().strip().lower()
    return answer in {"y", "yes"}


def run_balance(intent, csv_path, apply_without_prompt=False, client=None,
                out=None, in_stream=None):
    out = out or sys.stdout
    fieldnames, rows = load_csv(csv_path)
    system_prompt = load_prompt("balance")
    user_prompt = (
        f"Designer intent: {intent}\n\n"
        f"Current spreadsheet (CSV):\n```\n{rows_to_csv_str(fieldnames, rows)}\n```"
    )
    raw = call_anthropic(system_prompt, user_prompt, client=client)
    edits, notes = parse_diff(raw)

    print("Proposed edits:", file=out)
    print(format_diff(edits, notes), file=out)

    if not edits:
        return 0

    apply_edits(rows, edits)

    if not apply_without_prompt:
        if not confirm(stream=in_stream):
            print("Aborted; no changes written.", file=out)
            return 0

    write_csv(csv_path, fieldnames, rows)
    print(f"Wrote {len(edits)} edit(s) to {csv_path}.", file=out)
    return 0


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Agent-assisted editor for gamedev balance sheets."
    )
    parser.add_argument("task", choices=["balance"], help="Designer task (only 'balance' in v1).")
    parser.add_argument("intent", help="Natural-language edit intent.")
    parser.add_argument("--csv", default="balance.csv", help="Path to the balance CSV.")
    parser.add_argument(
        "--apply", action="store_true",
        help="Skip the y/n approval prompt and write immediately.",
    )
    args = parser.parse_args(argv)

    if args.task != "balance":  # argparse already restricts; defensive
        parser.error(f"unsupported task: {args.task}")

    if not os.environ.get("ANTHROPIC_API_KEY"):
        print("error: ANTHROPIC_API_KEY is not set.", file=sys.stderr)
        return 2

    try:
        return run_balance(args.intent, args.csv, apply_without_prompt=args.apply)
    except ValueError as e:
        print(f"error: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
