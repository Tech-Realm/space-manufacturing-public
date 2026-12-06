# Evidence: sheet-cut-nesting

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check sheet-cut-nesting`.

## Checks

```yaml
checks:
  - name: sheet-count
    run: "python3 code/nest.py outcome/fixtures/cutlist.csv --sheet 1220x2440 --kerf 3"
    expect_regex: "^sheets=3 yield=75.1%"
rubric:
  - "The output answers the goal for a real input, not just the fixture."
```

## Version 1.0.0: 8 of 9 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:11:26 | local-python | default | darwin-a8f040c2 | FAIL | 0.11 |
| 2026-12-04T00:11:48 | local-python | default | darwin-a8f040c2 | PASS | 0.06 |
| 2026-12-04T00:20:56 | local-python | default | darwin-a8f040c2 | PASS | 0.05 |
| 2026-12-04T17:59:58 | local-python | default | darwin-a8f040c2 | PASS | 0.23 |
| 2026-12-04T17:59:58 | local-python | default | darwin-a8f040c2 | PASS | 0.11 |
| 2026-12-04T17:59:58 | local-python | default | darwin-a8f040c2 | PASS | 0.11 |
| 2026-12-04T18:12:40 | local-python | default | darwin-a8f040c2 | PASS | 0.95 |
| 2026-12-04T18:12:41 | local-python | default | darwin-a8f040c2 | PASS | 0.57 |
| 2026-12-04T18:12:42 | local-python | default | darwin-a8f040c2 | PASS | 0.6 |

## Inputs (fixtures)

- `outcome/fixtures/cutlist.csv`

