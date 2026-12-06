# Evidence: bom-revision-diff

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check bom-revision-diff`.

## Checks

```yaml
checks:
  - name: diff-lines
    run: "python3 code/bomdiff.py outcome/fixtures/revA.csv outcome/fixtures/revB.csv | tr '\\n' ';'"
    expect_stdout: "CHANGED BOLT 4 -> 6;ADDED   NUT qty 6;REMOVED SPOKE qty 64;"
rubric:
  - "The output answers the goal for a real input, not just the fixture."
```

## Version 1.0.0: 9 of 9 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:11:25 | local-python | default | darwin-a8f040c2 | PASS | 0.07 |
| 2026-12-04T00:11:47 | local-python | default | darwin-a8f040c2 | PASS | 0.03 |
| 2026-12-04T00:20:55 | local-python | default | darwin-a8f040c2 | PASS | 0.05 |
| 2026-12-04T17:59:52 | local-python | default | darwin-a8f040c2 | PASS | 0.25 |
| 2026-12-04T17:59:52 | local-python | default | darwin-a8f040c2 | PASS | 0.27 |
| 2026-12-04T17:59:52 | local-python | default | darwin-a8f040c2 | PASS | 0.06 |
| 2026-12-04T18:12:35 | local-python | default | darwin-a8f040c2 | PASS | 0.21 |
| 2026-12-04T18:12:35 | local-python | default | darwin-a8f040c2 | PASS | 0.32 |
| 2026-12-04T18:12:35 | local-python | default | darwin-a8f040c2 | PASS | 0.24 |

## Inputs (fixtures)

- `outcome/fixtures/revA.csv`
- `outcome/fixtures/revB.csv`

