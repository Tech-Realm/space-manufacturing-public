# Evidence: cnc-feeds-speeds

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check cnc-feeds-speeds`.

## Checks

```yaml
checks:
  - name: textbook-values
    run: "python3 code/feeds.py --vc 200 --d 10 --z 3 --fz 0.05"
    expect_stdout: "rpm=6366 feed_mm_min=955"
  - name: rpm-cap
    run: "python3 code/feeds.py --vc 300 --d 3 --z 2 --fz 0.02 --max-rpm 24000"
    expect_stdout: "rpm=24000 feed_mm_min=960 (rpm capped by machine)"
rubric:
  - "The output answers the goal for a real input, not just the fixture."
```

## Version 1.0.0: 9 of 9 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:11:26 | local-python | default | darwin-a8f040c2 | PASS | 0.15 |
| 2026-12-04T00:11:47 | local-python | default | darwin-a8f040c2 | PASS | 0.12 |
| 2026-12-04T00:20:56 | local-python | default | darwin-a8f040c2 | PASS | 0.12 |
| 2026-12-04T17:59:56 | local-python | default | darwin-a8f040c2 | PASS | 0.29 |
| 2026-12-04T17:59:56 | local-python | default | darwin-a8f040c2 | PASS | 0.44 |
| 2026-12-04T17:59:56 | local-python | default | darwin-a8f040c2 | PASS | 0.3 |
| 2026-12-04T18:12:37 | local-python | default | darwin-a8f040c2 | PASS | 0.3 |
| 2026-12-04T18:12:38 | local-python | default | darwin-a8f040c2 | PASS | 0.98 |
| 2026-12-04T18:12:38 | local-python | default | darwin-a8f040c2 | PASS | 0.84 |

