# Designer role-stream task taxonomy for gamedev-pipeline

mg-id: mg-5349 P0 #3
Design: ds-fc22 (auto-approved 2026-05-14)

7 canonical designer tasks per Vision (data manipulators / pipeline
entry). Provides the candidate-task surface for P0 #4 conversational
UX prototype.

## 1. The 7 tasks

### 1. Balance-sheet authoring (numerical tuning)

Adjusting damage / HP / cost / XP values. Typically lives as CSV or
spreadsheet rows.

- **Input**: "buff fire damage by 15% across all spells"
- **Output**: updated `balance.csv` with new numerics; diff showing
  affected rows.

### 2. Spawn-table editing

Defining which enemies appear at which frequencies in which zones /
encounter pools.

- **Input**: "in zone-3, swap 30% of goblin spawns to wolves"
- **Output**: updated `spawn-tables.json`; diff.

### 3. Loot-table tuning

Drop rates + item-per-encounter mappings.

- **Input**: "halve epic-rarity drops from boss-tier"
- **Output**: updated `loot.json`; diff.

### 4. Content config tuning (JSON / YAML)

Game-wide settings: XP curves, level thresholds, daily-quest quotas,
currency conversion rates.

- **Input**: "raise level cap from 50 to 60; recompute the XP curve"
- **Output**: updated `config/` files; diff + brief note on
  derived-value recomputations.

### 5. Item design (stats + properties)

Creating new items with stats, effects, visual-hook references.

- **Input**: "create a new sword: 'Shadowfang' — physical damage 45,
  life-leech 5%, drops from boss-12"
- **Output**: new entry in `items.json`; updated loot table if
  drop-source specified.

### 6. Encounter design (waves / AI behaviors)

Choreographing combat: enemy waves, ability cycles, AI decision-tree
edits.

- **Input**: "make the dragon-boss alternate between fire breath and
  tail sweep every 30s"
- **Output**: updated `encounters/dragon.yaml`; AI-decision tree diff.

### 7. Quest authoring (data layer only)

Quest steps, rewards, prerequisites. Data-shape only — story content
(dialogue, lore) is a separate role-stream concern.

- **Input**: "add quest 'Find the Lost Ring' — kill 3 wolves, return
  to Merchant Yara, reward 200gold + small-strength-potion"
- **Output**: new entry in `quests.json` with steps + rewards.

## 2. Why these 7

- All map cleanly to "data manipulators / pipeline entry" (Vision).
- All have well-defined input/output (suitable for an
  agent-assisted-edit conversational flow).
- Each is the kind of edit a designer makes daily / weekly.
- Together they cover the core data surfaces a typical gamedev
  pipeline exposes.

## 3. What's NOT in the taxonomy (and why)

- **Cinematic / dialogue authoring** — storytelling > data. Different
  role (writer / narrative designer).
- **Visual-asset selection** — artist role-stream.
- **Animation timing** — artist / animator.
- **Code-shipping** (gameplay logic) — engineer role-stream.
- **Schema design** (defining new data shapes) — engineer.
- **Live-ops events / A-B tests** — post-ship operations role; not v1.

## 4. Out of scope

- **Code.** This is a doc only.
- **Per-task tooling.** P0 #4 picks ONE task and prototypes.
- **Industry-survey validation** of the list. Clover knows her gamedev
  expectations + can revise.
- **Engine-specific shapes** (Unity asset import vs Unreal, etc.).
  Engine-agnostic descriptions only.

## 5. Next step

P0 #4 (conversational UX prototype) picks the smallest task from this
list and builds a minimum-viable input → agent-assisted-edit → output
→ human-review flow on top of the Claniel-style form-factor
([docs/FORM_FACTOR.md](FORM_FACTOR.md)).
