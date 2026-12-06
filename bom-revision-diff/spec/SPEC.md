# Show what changed between two BOM revisions (added, removed, quantity changed)

## Goal

A change list between BOM rev A and rev B: added parts, removed parts, quantity deltas, for an ECO/change note.

Verified by: Fixture revisions produce the exact expected add/remove/change lines.

## Steps

1. Export both revisions as flat BOMs (see bom-rollup).
2. Run `python3 code/bomdiff.py revA.csv revB.csv`.
3. Paste the output into the ECO.

## Edge cases

- Same part listed twice in one revision: quantities are summed with a warning.

## Don'ts

- Don't compare a multi-level BOM with a flat one.
