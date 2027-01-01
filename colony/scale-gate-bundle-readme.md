# #781 SCALE-GATE EVIDENCE BUNDLE

Assembled 2026-11-18 16:35 UTC (11:35 ET) from live sources on this machine.
Nothing in this bundle was edited, regenerated, or fabricated; every number
below is traceable to a file named beside it.

## Packaging (Lee's spec, Nov 18 ~11:39 ET)

This bundle ships as ONE deliverable archive:
**`scale-gate-evidence-2026-11-18.tgz`**, placed in this directory
alongside the unpacked components. The archive contains this whole
directory (as `scale_gate_evidence/`) including `SHA256SUMS`, which
covers every component file in the bundle; Lee can hash-check the
archive's contents against it. The archive's own SHA-256 cannot live
inside the archive; it is recorded in the sidecar file
`scale-gate-evidence-2026-11-18.tgz.sha256` beside the archive and in the
delivery report.

Lee's requested items → path inside the bundle:

| Lee's item | Path |
|---|---|
| Source bundle | `source/` (index: `source/SOURCE_INDEX.md`) |
| Season catalog | `season_catalog/season_catalog.csv` |
| 1K calibration packet | `calibration_1k/` (note: `calibration_1k/CALIBRATION_PACKET.md`) |
| Exact engine commit/tree identifiers | `source/SOURCE_INDEX.md` + "Engine identity" below — **gap: the tree is not under version control; identity is the code_version string + per-file SHA-256 hashes** |
| Raw run packet (one recent verified 1k season) | `raw_run_packet/season-1k-1138/` (note: `PACKET_NOTE.md` inside) |
| Current host reading | `HOST_READING.md` |
| Limit enforcer | `LIMIT_ENFORCER.md` — **verdict: NOT IMPLEMENTED in code; the file names what actually holds the cap** |
| Hash file | `SHA256SUMS` (bundle root, inside the archive) |
| State exception record | `state_exceptions.json` |

## Who this serves

- **Instinct** — #781 scale-gate evidence (requested in #politburo, interim
  clearance ts 1795019011.199559: source bundle, season catalog, 1K
  calibration packet).
- **Howard** — Colony Economy diagnosis (requested in his Colony Economy
  thread, ~11:26 ET Nov 18): exact engine identity, the named source files
  in context, and one raw run packet to trace settlement on real output.

## Snapshot facts

- Source of truth for counts: `~/workspace/goals/project-colony-civilization-build/hidden_files/training-loop-state.json`,
  read once at assembly time. **The training loop is live** — it has
  completed more seasons since this snapshot; treat counts as "as of
  2026-11-18 16:35 UTC", and the state file as the live record.
- Completed, verified seasons at snapshot: **2,280** — 1,141 at 300
  citizens, 1,139 at 1,000 citizens. Every one has `verify_ok: true` in the
  state record and an external manifest in
  `~/workspace/season-engine-build/training-manifests/` (2,280 manifest
  files, one per season).
- Engine identity: `code_version`
  `46121b32fbf09facb1e83b644c2735431f3c8923e544761c943f1a07e953b2f6` —
  the only code_version appearing in any of the 2,280 season reports.
- Spec: v1 LOCKED, 90 days, spec v1 defaults, SYNTHETIC + SIM-ORIGIN only,
  REAL rows 0. Scale limit in force: 1,000 citizens until #781 clears.

## Contents

| Path | What it is |
|---|---|
| `source/` | The engine source tree (code only) + `SOURCE_INDEX.md` with identity, entry points, and SHA-256 for every copied file. |
| `season_catalog/season_catalog.csv` | All 2,280 completed seasons: seed, size, verify status, grade where recorded, manifest path + SHA-256, and per-season report fields (input hashes, generator, alive/dead counts, provenance rows, chain heads). |
| `calibration_1k/` | The 1K evidence packet — see its `CALIBRATION_PACKET.md`. **Read the gap note at its top first.** |
| `raw_run_packet/season-1k-1138/` | One complete recent verified 1,000-citizen run: full 281-file inventory with hashes, the whole input bundle, summary/settlement outputs, first/last day files, logs, launch script, lineage extracts. See `PACKET_NOTE.md` inside. |
| `state_exceptions.json` | The state file's 45 exception records (interrupted first launches, mostly VM re-provisions; every affected season was rerun and completed verified). Included so the record's scars are visible, not hidden. |

## Engine identity (Howard's item 1)

**The engine source is not under version control.** Verified 2026-11-18:
no `.git` exists in `~/workspace/season-engine-build` or any parent
directory, and `git rev-parse HEAD` fails there. There is no commit hash
or tree hash to give. Identity is instead:

1. The `code_version` string above, which the engine stamps into every
   bundle manifest, every season report, and every checkpoint — so any
   run's outputs name the code that produced them.
2. Per-file SHA-256 hashes for the full source tree in
   `source/SOURCE_INDEX.md` (hashes of the copies in this bundle).
3. `source/BUILD-REPORT.md`, the original 2026-11-12 build report, which
   carries the same per-file hash inventory from build time.

## The five lineage items, by name

Instinct's continuation HOLD names five: generator/roster hashes, seeds,
ID sets, dead sets, transitions. Where each lives:

### 1. Generator / roster hashes — IN THE BUNDLE
`season_catalog.csv` columns `generator_name`, `generator_version`,
`roster_hash`, `prior_stream_hash`, `tape_hash` for all 2,280 seasons
(same data per season in its `training/<season>/bundle/manifest.json` and
`run/season_report.json` at the original paths).
**Finding the reviewers should see:** the generator is one constant
identity — `mix-and-mingle-fixture` version `1.0.0` — and the roster and
prior-stream hashes take exactly **one value per citizen count** across
all 2,280 seasons (300: roster `05bdbe6b9b45f…`, prior stream
`f48e897a48fd…`; 1,000: roster `b1a94a677879…`, prior stream
`e95740a27b352…`). The fixture generator's roster and prior stream do not
vary with the season seed; only the tape hash is unique per season. That
is a property of the evidence, stated here rather than smoothed over.

### 2. Seeds — IN THE BUNDLE
`season_catalog.csv` column `seed`: 2,280 seasons, 2,280 distinct seeds
(20261116 upward). The same seed is in each season's bundle manifest
(`season_seed`) and every checkpoint.

### 3. ID sets — IN THE BUNDLE (per-season; no global registry exists)
Citizen IDs are `cit-0001` … `cit-N` inside each season's own namespace,
defined by that season's `bundle/roster.json`. For the packet season the
full set is extracted at
`raw_run_packet/season-1k-1138/lineage_extracts/citizen_id_set_day0000.txt`
(1,000 IDs); any other season's set is its roster file at the original
path. **Gap, named:** IDs are reused across seasons (every season has a
`cit-0001`) and **no global citizen ID registry or cross-season identity
artifact exists** — the engine does not produce one.

### 4. Dead sets — COUNTS IN THE BUNDLE; PER-SEASON LISTS DERIVABLE, NOT STORED
`season_catalog.csv` columns `citizens_dead_end` and `deaths` give the
dead-set size for every season. The packet season's explicit dead ID list
(44 IDs) is at
`raw_run_packet/season-1k-1138/lineage_extracts/dead_set_day0090.txt`,
derived mechanically from its final checkpoint. **Gap, named:** no
standalone dead-set artifact is stored per season; each season's dead set
is the `alive: false` citizens in its final checkpoint
(`training/<season>/run/checkpoints/day-0090.json`) — derivable in one
pass, as demonstrated in the packet, but not a file the engine writes.

### 5. Transitions — THE CHECKPOINT CHAIN IS THE RECORD; NO SEPARATE ARTIFACT
There is no transitions file. What exists, per season, is the transition
record itself: 91 checkpoints (days 0–90), each carrying the full citizen
state plus a `state_delta_hash` and the `ledger_chain_head`, chained by
`run/checkpoints/index.txt`; `runner verify` recomputes the ledger chain
against the final checkpoint. The packet demonstrates it:
`raw_run_packet/season-1k-1138/lineage_extracts/transitions_by_day.csv`
(91 rows: day, checkpoint hash, alive/dead counts, state_delta_hash,
ledger_chain_head), with the first and final checkpoints copied in full.
**Gap, named (cross-season):** seasons are independent runs, each from a
freshly generated fixture bundle. **No citizen state carries across
seasons and no cross-season transition/lineage artifact exists.**

## Gaps and non-inclusions, all named

- **No version control** on the engine tree (see Engine identity above).
- **No calibration packet/study exists** as a document — see the gap note
  at the top of `calibration_1k/CALIBRATION_PACKET.md` for what was
  assembled instead.
- **Grades:** only the first 5 seasons carry formal grades in the state
  record (season-001 `41/41`; seasons 002, 003, 004 and 1k-001
  `0 failed of 48 kinds`). The other 2,275 seasons are recorded
  verify-ok at close-out with grade null and the note "Not yet graded;
  verify-ok only". The catalog's `grade` column is empty for them —
  that absence is the record, not a bundle omission.
- **No global citizen ID registry; no cross-season lineage** (items 3, 5).
- **No per-season dead-set or transitions artifacts** beyond the
  checkpoint chain (items 4, 5).
- **Raw packet is a subset by design:** 16 files copied whole plus derived
  extracts, of the run's 281 files (~150 MB). The other ~145 MB (bulk
  checkpoint/ledger/sim_origin day files) are inventoried with SHA-256 in
  `FILE_INVENTORY.tsv` and remain at the original path. Nothing copied was
  edited.
- **Source bundle exclusions:** `__pycache__`, the `pilot/` run trees
  (reports only, in the calibration packet), 4,500+ generated per-season
  launch scripts (one representative script is in the raw packet), and
  website `payloads*/` outputs (gate sets are in the calibration packet).
- **Snapshot, not a freeze:** the training loop kept running while this
  bundle was assembled. Counts here are exact for the state snapshot read
  at 2026-11-18 16:35 UTC and will drift from the live record thereafter.
