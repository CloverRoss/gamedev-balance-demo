# Artist role-stream task taxonomy for gamedev-pipeline

mg-id: mg-5349 P1 #6
Design: ds-7c43 (auto-approved 2026-05-14)

7 canonical artist tasks per Vision (data producers). Provides the
candidate-task surface for v1 tooling. Mirrors the
[DESIGNER_TASKS.md](DESIGNER_TASKS.md) shape (ds-fc22 / P0 #3).

Artists *produce* assets; agents *describe* them. The taxonomy
covers metadata work — the data ABOUT assets — not asset creation
itself. The PNG / WAV / FBX is human + tool work (Photoshop /
Blender / Aseprite / DAW). The agent helps with the JSON next to it.

## 1. The 7 tasks

### 1. Asset metadata authoring

Naming, tagging, categorizing produced assets (sprites, textures,
models, audio).

- **Input**: "tag this folder of sprites: forest-tileset, autumn,
  500-1000 tiles"
- **Output**: updated `assets-metadata.json` with consistent
  tagging; diff.

### 2. Asset variant generation (descriptors)

Declaring palette swaps, tier variants (bronze / silver / gold),
seasonal variants. The agent writes the descriptor; the pipeline's
image-edit tool produces the binary.

- **Input**: "make a winter variant of forest-tileset.png with
  blue/white palette swap"
- **Output**: variant descriptor entry (`forest-tileset-winter`
  with source + palette transform). Binary generation is downstream.

### 3. Asset bundle manifest authoring

Declaring which assets ship together; deps between bundles.

- **Input**: "add winter-tileset to the seasonal-events bundle;
  depends on base-forest-tileset"
- **Output**: updated `bundle-manifests.json`; diff.

### 4. Sprite atlas packing (descriptors)

Declaring which sprites pack together for engine texture atlases.

- **Input**: "pack all UI icons under /icons into atlas-ui.png
  with 2x scaling"
- **Output**: updated `atlas-ui.json` descriptor. Actual packing
  runs as a pipeline step downstream.

### 5. Audio cue manifest

Naming + categorizing sound effects + music with playback metadata.

- **Input**: "add boss-music-track-3 to combat-music category,
  loop point at 12.5s"
- **Output**: updated `audio-cues.json`; diff.

### 6. Animation timing data

Frame timings, loop boundaries, blend weights.

- **Input**: "set walk cycle to 8 frames at 12fps, idle cycle to
  4 frames at 6fps"
- **Output**: updated `animation-data.json`; diff.

### 7. Asset deprecation / retirement

Marking assets for removal from active build.

- **Input**: "mark all old-style icons as deprecated; replacement
  in /icons-v2"
- **Output**: `assets-metadata.json` with `deprecated` flags +
  replacement pointers; diff.

## 2. Why these 7

- All map cleanly to "data producers" (Vision).
- All have well-defined input/output (suitable for an
  agent-assisted-edit conversational flow).
- All are METADATA work (the data about assets), not asset
  CREATION (the artist creates the binary; the agent helps with
  the JSON next to it).
- Together they cover the canonical art-pipeline data surfaces a
  typical gamedev pipeline exposes.

## 3. What's NOT in the taxonomy (and why)

- **Actual visual asset creation** (drawing the sprite, modeling
  the 3D mesh, painting the texture) — human + creative-tool work
  (Photoshop / Aseprite / Blender / etc.). Out of scope for
  agent-assisted edit.
- **Generative asset AI** — explicitly out per Vision.
- **Asset import via engine plugin** — engine-specific; not v1.
- **Asset version control / LFS plumbing** — engineer concern.
- **Code-shipping** (asset-loading runtime) — engineer role-stream.
- **Live-ops asset rotations / A-B tests** — post-ship operations;
  not v1.

## 4. Out of scope

- **Per-task tooling.** v1 picks ONE task and prototypes (see §5).
- **Industry-survey validation** of the list. Clover knows her
  gamedev expectations + can revise.
- **Engine-specific shapes** (Unity AssetImporter vs Unreal
  AssetRegistry, etc.). Engine-agnostic descriptions only.

## 5. v1 task pick

**Asset metadata authoring (#1).** Smallest. Lowest risk (metadata
JSON only; no binary asset files touched). Same shape as designer's
balance task (structured-data edit flow), so the CLI substrate
(ds-5cb7) and safety boundaries
([DESIGNER_SAFETY.md](DESIGNER_SAFETY.md) — ds-8308) apply
verbatim.

Shipped via fork
[CloverRoss/gamedev-balance-demo](https://github.com/CloverRoss/gamedev-balance-demo)
alongside the designer CLI; see `artist/cli.py` + `artist/prompts/
metadata.md` + `docs/ARTIST_V1.md` in that repo.

## 6. Safety boundary

[DESIGNER_SAFETY.md](DESIGNER_SAFETY.md) (ds-8308 / P0 #5) applies
verbatim to artist agents. Same sensitivity tier (MEDIUM,
game-design data). Same allowlist shape (read / compute-diff /
display / write designated data files only, after explicit user
approval). Same hard-reject list (no push, no deploy, no schema
edits, no subprocess, no network beyond Anthropic, no out-of-repo
filesystem). Same per-class override flags. Same 90-day audit
retention. Artist tools inherit these constraints; nothing in the
artist taxonomy escapes them.

## 7. Next step

P1 #6 v1 ships the metadata task on top of the existing CLI
substrate. P2 expansions add variants / bundles / atlas / audio /
animation / deprecation as the metadata flow proves out.
