# Generate a flattened bill of materials with total quantities and cost from an assembly tree

## Goal

A flat BOM CSV (part, description, total qty, unit cost, extended cost) rolled up from a multi-level assembly CSV, plus a grand total.

Verified by: Totals on a fixture tree match hand-computed values; cycles are rejected.

## Steps

1. Export the assembly structure as parent,child,qty and the parts master as part,description,unit_cost.
2. Run `python3 code/bom.py assembly.csv parts.csv TOP-LEVEL-PART --units 10 > bom.csv`.
3. Review parts with missing cost (flagged) and the grand total line.

## Edge cases

- Cycles in the tree (A contains B contains A) must stop with an error.
- Phantom/sub-assemblies have no cost of their own: only leaves are costed.
- Units of measure must match between assembly and parts master.

## Don'ts

- Don't hand-edit totals; fix the source CSVs and re-run.
- Don't mix revisions of the assembly in one run.
