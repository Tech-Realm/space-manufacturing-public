# Evidence: tolerance-stackup

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check tolerance-stackup`.

## Checks

```yaml
checks:
  - name: stack-values
    run: "python3 code/stack.py outcome/fixtures/chain.csv --min 0.2 --max 0.8 | tr '\\n' ' '"
    expect_stdout: "nominal=0.5000 worst_case=+-0.3500 (0.1500..0.8500) rss=+-0.1803 (0.3197..0.6803) worst_case: FAIL rss: PASS "
rubric:
  - "The output answers the goal for a real input, not just the fixture."
```

## Version 1.0.0: 9 of 9 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:11:27 | local-python | default | darwin-a8f040c2 | PASS | 0.09 |
| 2026-12-04T00:11:48 | local-python | default | darwin-a8f040c2 | PASS | 0.05 |
| 2026-12-04T00:20:57 | local-python | default | darwin-a8f040c2 | PASS | 0.06 |
| 2026-12-04T17:59:58 | local-python | default | darwin-a8f040c2 | PASS | 0.14 |
| 2026-12-04T17:59:58 | local-python | default | darwin-a8f040c2 | PASS | 0.16 |
| 2026-12-04T17:59:58 | local-python | default | darwin-a8f040c2 | PASS | 0.09 |
| 2026-12-04T18:12:43 | local-python | default | darwin-a8f040c2 | PASS | 0.77 |
| 2026-12-04T18:12:45 | local-python | default | darwin-a8f040c2 | PASS | 1.15 |
| 2026-12-04T18:12:45 | local-python | default | darwin-a8f040c2 | PASS | 0.64 |

## Inputs (fixtures)

- `outcome/fixtures/chain.csv`

