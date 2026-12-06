# Preflight a CNC G-code file: units, bounds, feed rates and spindle state before it runs on the machine

## Goal

A pass/fail report for a G-code file: units set (G20/G21), absolute mode, XYZ travel within the machine envelope, no cutting moves with spindle off, feed within limits.

Verified by: A good fixture passes; a fixture that cuts with spindle off and exceeds Y travel fails with those reasons.

## Steps

1. Run `python3 code/gcode_check.py part.nc --x 300 --y 300 --z 80 --max-feed 3000`.
2. Fix every FAIL line in CAM, re-export, re-check.
3. Air-cut first on the machine anyway.

## Edge cases

- Incremental mode (G91) sections: positions are accumulated.
- Arcs (G2/G3) are checked at endpoints only.

## Don'ts

- Don't treat a pass as permission to skip the air cut.
- Don't edit G-code by hand to silence a failure.
