<!-- lp:generated:start -->
# Manufacturing (public packs): pack index

Space `manufacturing-public` · category engineering · visibility public-approved · owner waleed

## engineering

### manufacturing-toolkit 1.0.0

5 small manufacturing tools in one pack, each with its own spec, fixture and check: bom-revision-diff, bom-rollup, cnc-feeds-speeds, sheet-cut-nesting, tolerance-stackup.

Goal: Pick the tool for the job, read its own spec, run it from its folder.

- path: `manufacturing-toolkit/`
- keys: none
- tools: python3
- tested with: claude-fable-5-2
- checks: L1 executed · 8/8 via local · reliability 1/1

## manufacturing

### gcode-preflight 1.0.0

Preflight a CNC G-code file: units, bounds, feed rates and spindle state before it runs on the machine

Goal: A pass/fail report for a G-code file: units set (G20/G21), absolute mode, XYZ travel within the machine envelope, no cutting moves with spindle off, feed within limits. Verified by: A good fixture passes; a fixture that cuts with spindle off and exceeds Y travel fails with those reasons.

- path: `gcode-preflight/`
- keys: none
- tools: python3
- tested with: claude-opus-4
- checks: L2 test-verified · 2/2 via local-python · reliability 9/9
<!-- lp:generated:end -->
