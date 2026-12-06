<!-- lp:generated:start -->
# Manufacturing (public packs): pack index

Space `manufacturing-public` · category engineering · visibility public-approved · owner waleed

## manufacturing

### bom-revision-diff 1.0.0

Show what changed between two BOM revisions (added, removed, quantity changed)

Goal: A change list between BOM rev A and rev B: added parts, removed parts, quantity deltas, for an ECO/change note. Verified by: Fixture revisions produce the exact expected add/remove/change lines.

- path: `bom-revision-diff/`
- keys: none
- tools: python3
- tested with: claude-opus-4
- checks: L2 test-verified · 1/1 via local-python · reliability 9/9

### bom-rollup 1.0.0

Generate a flattened bill of materials with total quantities and cost from an assembly tree

Goal: A flat BOM CSV (part, description, total qty, unit cost, extended cost) rolled up from a multi-level assembly CSV, plus a grand total. Verified by: Totals on a fixture tree match hand-computed values; cycles are rejected.

- path: `bom-rollup/`
- keys: none
- tools: python3
- tested with: claude-opus-4
- checks: L2 test-verified · 3/3 via local-python · reliability 8/9

### cnc-feeds-speeds 1.0.0

Calculate spindle RPM and feed rate for a milling cut from cutting speed, tool diameter, flutes and chip load

Goal: RPM and feed (mm/min) for a tool/material pair, capped by the machine's max RPM, with the formula shown. Verified by: Known textbook values: Vc 200 m/min, D 10 mm -> 6366 RPM; z 3, fz 0.05 -> 955 mm/min.

- path: `cnc-feeds-speeds/`
- keys: none
- tools: python3
- tested with: claude-opus-4
- checks: L2 test-verified · 2/2 via local-python · reliability 9/9

### gcode-preflight 1.0.0

Preflight a CNC G-code file: units, bounds, feed rates and spindle state before it runs on the machine

Goal: A pass/fail report for a G-code file: units set (G20/G21), absolute mode, XYZ travel within the machine envelope, no cutting moves with spindle off, feed within limits. Verified by: A good fixture passes; a fixture that cuts with spindle off and exceeds Y travel fails with those reasons.

- path: `gcode-preflight/`
- keys: none
- tools: python3
- tested with: claude-opus-4
- checks: L2 test-verified · 2/2 via local-python · reliability 9/9

### sheet-cut-nesting 1.0.0

Estimate how many stock sheets a cut list needs (shelf nesting) and the material yield

Goal: A sheet count and per-sheet placement list for rectangular parts on stock sheets (with kerf), plus yield %. Verified by: Fixture cut list needs exactly 3 sheets (area alone needs 2.25) of 1220x2440 with 3 mm kerf.

- path: `sheet-cut-nesting/`
- keys: none
- tools: python3
- tested with: claude-opus-4
- checks: L2 test-verified · 1/1 via local-python · reliability 8/9

### tolerance-stackup 1.0.0

Compute a 1D tolerance stack-up (worst case and RSS) and say whether an assembly gap stays in spec

Goal: Nominal gap, worst-case min/max and RSS (statistical) range for a chain of dimensions, with PASS/FAIL against the required gap. Verified by: Fixture chain gives the hand-computed nominal 0.5, WC +-0.35, RSS +-0.2062.

- path: `tolerance-stackup/`
- keys: none
- tools: python3
- tested with: claude-opus-4
- checks: L2 test-verified · 1/1 via local-python · reliability 9/9
<!-- lp:generated:end -->
