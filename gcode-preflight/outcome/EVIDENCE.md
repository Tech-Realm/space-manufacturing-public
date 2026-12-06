# Evidence: gcode-preflight

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check gcode-preflight`.

## Checks

```yaml
checks:
  - name: good-passes
    run: "python3 code/gcode_check.py outcome/fixtures/good.nc"
    expect_stdout: "PASS"
  - name: bad-fails-with-reasons
    run: "python3 code/gcode_check.py outcome/fixtures/bad.nc; test $? -eq 1"
    expect_regex: "spindle off[\\s\\S]*outside envelope"
rubric:
  - "The output answers the goal for a real input, not just the fixture."
```

## Version 1.0.0: 9 of 9 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:11:26 | local-python | default | darwin-a8f040c2 | PASS | 0.14 |
| 2026-12-04T00:11:48 | local-python | default | darwin-a8f040c2 | PASS | 0.09 |
| 2026-12-04T00:20:56 | local-python | default | darwin-a8f040c2 | PASS | 0.12 |
| 2026-12-04T17:59:56 | local-python | default | darwin-a8f040c2 | PASS | 0.37 |
| 2026-12-04T17:59:56 | local-python | default | darwin-a8f040c2 | PASS | 0.39 |
| 2026-12-04T17:59:56 | local-python | default | darwin-a8f040c2 | PASS | 0.33 |
| 2026-12-04T18:12:39 | local-python | default | darwin-a8f040c2 | PASS | 0.55 |
| 2026-12-04T18:12:40 | local-python | default | darwin-a8f040c2 | PASS | 1.3 |
| 2026-12-04T18:12:42 | local-python | default | darwin-a8f040c2 | PASS | 1.33 |

## Inputs (fixtures)

- `outcome/fixtures/bad.nc`
- `outcome/fixtures/good.nc`

