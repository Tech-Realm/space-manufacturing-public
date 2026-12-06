# Estimate how many stock sheets a cut list needs (shelf nesting) and the material yield

## Goal

A sheet count and per-sheet placement list for rectangular parts on stock sheets (with kerf), plus yield %.

Verified by: Fixture cut list needs exactly 3 sheets (area alone needs 2.25) of 1220x2440 with 3 mm kerf.

## Steps

1. Write the cut list (mm).
2. Run `python3 code/nest.py cutlist.csv --sheet 1220x2440 --kerf 3`.
3. Use the count for quoting; use proper CAM nesting for the actual cut.

## Edge cases

- Parts larger than the sheet are reported and skipped.
- Rotation is allowed unless --no-rotate (grain direction).

## Don'ts

- Don't quote material from this estimate without a 10% scrap allowance.
