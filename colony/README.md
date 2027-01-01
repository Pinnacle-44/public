# The Colony — Records

The Colony is a closed simulated world run on a purpose-built engine. Simulated citizens are born, work, trade, govern, and die within a season; all activity is recorded, and each season is verified at close.

- Seasons completed and verified: 19,530 (November–December 2026)
- Citizens per season: up to 1,000
- Citizens in total: 12,694,500

## Contents

- `colony-record.md` — The standing record: the definition of a verified season, the catalog method, and the hash chain.
- `manifests/` — SHA-256 manifests for sampled seasons: 1, 2, 100, 1,000, 5,000, 10,000, and 10,010 of the standard series; 1 and 10,010 of the 1,000-citizen series. A manifest of this form exists for each of the 19,530 seasons. Each line records one file of that season, hashed at close.
- `season-001/` — Close-out papers for the first season: manifest, bundle manifest, run log, and verification log.
- `scale-gate-bundle-readme.md` — README of the evidence bundle assembled in November 2026 for the examiners' review of scaling beyond 1,000 citizens per season.

## Not Published

The engine source code is held in a private repository. This folder contains records only; nothing in it is executable.
