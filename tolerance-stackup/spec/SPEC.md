# Compute a 1D tolerance stack-up (worst case and RSS) and say whether an assembly gap stays in spec

## Goal

Nominal gap, worst-case min/max and RSS (statistical) range for a chain of dimensions, with PASS/FAIL against the required gap.

Verified by: Fixture chain gives the hand-computed nominal 0.5, WC +-0.35, RSS +-0.2062.

## Steps

1. List each dimension in the loop with its sign (+ adds to the gap, - subtracts).
2. Run `python3 code/stack.py chain.csv --min 0.1 --max 1.0`.
3. If worst case fails but RSS passes, decide with the process capability data.

## Edge cases

- Asymmetric tolerances: convert to mean-shifted nominal with symmetric tol first.

## Don'ts

- Don't use RSS for small lots or non-normal processes without justification.
