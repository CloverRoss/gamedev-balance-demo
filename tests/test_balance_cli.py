"""Tests for designer/cli.py — mocks the Anthropic client.

Run: python -m pytest -q
"""

import csv
import io
import json
import sys
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from designer import cli  # noqa: E402


SAMPLE_ROWS = [
    {"name": "Fireball", "type": "fire", "damage": "30", "hp": "0", "mana_cost": "10"},
    {"name": "Ice Lance", "type": "ice", "damage": "25", "hp": "0", "mana_cost": "8"},
    {"name": "Inferno", "type": "fire", "damage": "55", "hp": "0", "mana_cost": "22"},
    {"name": "Heal", "type": "holy", "damage": "0", "hp": "40", "mana_cost": "15"},
]
FIELDNAMES = ["name", "type", "damage", "hp", "mana_cost"]


@pytest.fixture
def sample_csv(tmp_path):
    path = tmp_path / "balance.csv"
    with open(path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDNAMES)
        w.writeheader()
        w.writerows(SAMPLE_ROWS)
    return path


def make_client(response_text):
    """Build a mock Anthropic client whose messages.create returns response_text."""
    client = MagicMock()
    fake_block = SimpleNamespace(type="text", text=response_text)
    client.messages.create.return_value = SimpleNamespace(content=[fake_block])
    return client


def read_rows(path):
    with open(path, newline="") as f:
        return list(csv.DictReader(f))


def test_parse_diff_extracts_edits_and_notes():
    raw = json.dumps({
        "edits": [
            {"name": "Fireball", "column": "damage", "old_value": 30, "new_value": 33}
        ],
        "notes": "test",
    })
    edits, notes = cli.parse_diff(raw)
    assert len(edits) == 1
    assert edits[0]["new_value"] == 33
    assert notes == "test"


def test_parse_diff_tolerates_markdown_fence():
    raw = "```json\n" + json.dumps({"edits": [], "notes": "fenced"}) + "\n```"
    edits, notes = cli.parse_diff(raw)
    assert edits == []
    assert notes == "fenced"


def test_parse_diff_raises_on_non_json():
    with pytest.raises(ValueError):
        cli.parse_diff("sorry, I cannot help with that")


def test_parse_diff_raises_on_missing_edits_key():
    with pytest.raises(ValueError):
        cli.parse_diff(json.dumps({"notes": "missing edits"}))


def test_apply_edits_updates_rows_in_place():
    rows = [dict(r) for r in SAMPLE_ROWS]
    edits = [{"name": "Fireball", "column": "damage", "old_value": 30, "new_value": 33}]
    cli.apply_edits(rows, edits)
    assert rows[0]["damage"] == "33"


def test_apply_edits_detects_stale_old_value():
    rows = [dict(r) for r in SAMPLE_ROWS]
    edits = [{"name": "Fireball", "column": "damage", "old_value": 999, "new_value": 50}]
    with pytest.raises(ValueError, match="stale edit"):
        cli.apply_edits(rows, edits)


def test_apply_edits_rejects_unknown_row():
    rows = [dict(r) for r in SAMPLE_ROWS]
    edits = [{"name": "Nope", "column": "damage", "old_value": 10, "new_value": 20}]
    with pytest.raises(ValueError, match="row not found"):
        cli.apply_edits(rows, edits)


def test_run_balance_writes_on_approve(sample_csv):
    response = json.dumps({
        "edits": [
            {"name": "Fireball", "column": "damage", "old_value": 30, "new_value": 33},
            {"name": "Inferno", "column": "damage", "old_value": 55, "new_value": 61},
        ],
        "notes": "buff fire +10%",
    })
    client = make_client(response)
    out = io.StringIO()
    rc = cli.run_balance(
        "buff fire by 10%",
        str(sample_csv),
        client=client,
        out=out,
        in_stream=io.StringIO("y\n"),
    )
    assert rc == 0
    rows = read_rows(sample_csv)
    by_name = {r["name"]: r for r in rows}
    assert by_name["Fireball"]["damage"] == "33"
    assert by_name["Inferno"]["damage"] == "61"
    # Other rows untouched.
    assert by_name["Ice Lance"]["damage"] == "25"


def test_run_balance_aborts_on_reject(sample_csv):
    response = json.dumps({
        "edits": [{"name": "Fireball", "column": "damage", "old_value": 30, "new_value": 33}],
        "notes": "buff",
    })
    client = make_client(response)
    out = io.StringIO()
    rc = cli.run_balance(
        "buff fire",
        str(sample_csv),
        client=client,
        out=out,
        in_stream=io.StringIO("n\n"),
    )
    assert rc == 0
    assert "Aborted" in out.getvalue()
    rows = read_rows(sample_csv)
    assert rows[0]["damage"] == "30"  # unchanged


def test_run_balance_apply_flag_skips_prompt(sample_csv):
    response = json.dumps({
        "edits": [{"name": "Fireball", "column": "damage", "old_value": 30, "new_value": 33}],
        "notes": "buff",
    })
    client = make_client(response)
    out = io.StringIO()
    # No in_stream — confirms we never tried to read approval.
    rc = cli.run_balance(
        "buff fire",
        str(sample_csv),
        apply_without_prompt=True,
        client=client,
        out=out,
    )
    assert rc == 0
    rows = read_rows(sample_csv)
    assert rows[0]["damage"] == "33"


def test_run_balance_no_edits_returns_clean(sample_csv):
    response = json.dumps({"edits": [], "notes": "no matching rows"})
    client = make_client(response)
    out = io.StringIO()
    rc = cli.run_balance(
        "nerf necromancy",
        str(sample_csv),
        client=client,
        out=out,
    )
    assert rc == 0
    assert "no matching rows" in out.getvalue()
    rows = read_rows(sample_csv)
    assert [dict(r) for r in rows] == SAMPLE_ROWS  # untouched


def test_run_balance_raises_on_invalid_intent_response(sample_csv):
    client = make_client("sorry, I cannot help with that request")
    out = io.StringIO()
    with pytest.raises(ValueError):
        cli.run_balance(
            "buff fire",
            str(sample_csv),
            client=client,
            out=out,
        )
