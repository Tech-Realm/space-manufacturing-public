# Evidence: bom-rollup

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check bom-rollup`.

## Checks

```yaml
checks:
  - name: rollup-total
    run: "python3 code/bom.py outcome/fixtures/assembly.csv outcome/fixtures/parts.csv BIKE --units 10 | tail -1"
    expect_stdout: "TOTAL,,,,1504.0"
  - name: spoke-qty
    run: "python3 code/bom.py outcome/fixtures/assembly.csv outcome/fixtures/parts.csv BIKE --units 10 | grep SPOKE"
    expect_stdout: "SPOKE,Spoke 2mm,640.0"
  - name: rejects-cycle
    run: "python3 code/bom.py outcome/fixtures/cycle.csv outcome/fixtures/parts.csv A; test $? -ne 0"
rubric:
  - "The output answers the goal for a real input, not just the fixture."
```

## Version 1.0.0: 8 of 9 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:11:26 | local-python | default | darwin-a8f040c2 | FAIL | 0.28 |
| 2026-12-04T00:11:47 | local-python | default | darwin-a8f040c2 | PASS | 0.14 |
| 2026-12-04T00:20:56 | local-python | default | darwin-a8f040c2 | PASS | 0.16 |
| 2026-12-04T17:59:54 | local-python | default | darwin-a8f040c2 | PASS | 0.49 |
| 2026-12-04T17:59:54 | local-python | default | darwin-a8f040c2 | PASS | 0.54 |
| 2026-12-04T17:59:55 | local-python | default | darwin-a8f040c2 | PASS | 0.59 |
| 2026-12-04T18:12:35 | local-python | default | darwin-a8f040c2 | PASS | 1.05 |
| 2026-12-04T18:12:37 | local-python | default | darwin-a8f040c2 | PASS | 1.06 |
| 2026-12-04T18:12:38 | local-python | default | darwin-a8f040c2 | PASS | 1.15 |

## Inputs (fixtures)

- `outcome/fixtures/assembly.csv`
- `outcome/fixtures/cycle.csv`
- `outcome/fixtures/parts.csv`

