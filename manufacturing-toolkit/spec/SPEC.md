# manufacturing-toolkit

**Saves:** Looking for and vetting 5 separate small packs: one install, one set of checks.
**Insight:** Each tool is small on its own; together, with fixtures and checks, they cover the routine manufacturing jobs an agent otherwise rewrites each time.

This pack merges 5 earlier single-purpose packs. Nothing was rewritten: each tool keeps its own folder, spec, code, fixture and check.

## Goal

Pick the tool for the job, read its own spec, run it from its folder.

## Tools

| Tool | What it does | Spec |
|---|---|---|
| `bom-revision-diff` | Show what changed between two BOM revisions (added, removed, quantity changed) | `tools/bom-revision-diff/spec/SPEC.md` |
| `bom-rollup` | Generate a flattened bill of materials with total quantities and cost from an assembly tree | `tools/bom-rollup/spec/SPEC.md` |
| `cnc-feeds-speeds` | Calculate spindle RPM and feed rate for a milling cut from cutting speed, tool diameter, flutes and chip load | `tools/cnc-feeds-speeds/spec/SPEC.md` |
| `sheet-cut-nesting` | Estimate how many stock sheets a cut list needs (shelf nesting) and the material yield | `tools/sheet-cut-nesting/spec/SPEC.md` |
| `tolerance-stackup` | Compute a 1D tolerance stack-up (worst case and RSS) and say whether an assembly gap stays in spec | `tools/tolerance-stackup/spec/SPEC.md` |

## Routes (free first)

1. `local` (free): `cd tools/<tool>` and run the command in that tool's spec.

## Steps

1. Find the tool in the table.
2. `cd tools/<tool>` and follow `spec/SPEC.md` there (commands are written relative to that folder).
3. `lp pack check` on this pack runs every tool's check.

## Edge cases

- Each tool states its own limits in its spec.
- The old pack ids are archived, not deleted: `archive-2026-12/<tool>` holds the original pack.

## Don'ts

- Don't treat a tool's output as professional advice (legal, medical, engineering sign-off); they are calculators and checkers.

## Evidence

Every tool's original check runs unchanged from its folder; see `outcome/checks.yaml`.
