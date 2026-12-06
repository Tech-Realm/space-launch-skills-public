# Evidence: launch-film

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check launch-film`.

## Checks

```yaml
# Run with the pack folder as the working directory. Needs Node 22+, ffmpeg and network for the first npx download.
checks:
  - name: subcomposition-wiring
    description: host slot id == template root id == timeline key; styles inside <template>
    run: python3 code/check_wiring.py code/film
    expect_exit: 0
    expect_regex: "RESULT OK"
  - name: hyperframes-check-clean
    description: lint, runtime, layout, contrast, craft and audio audits all pass (overall ok true)
    run: cd code/film && npx -y hyperframes@0.10.10 check --json 2>/dev/null
    expect_exit: 0
    expect_regex: '^\{\s*"ok":\s*true'
    timeout: 600
    network: true
rubric:
  - Frame 0 shows the product, not an empty background.
  - Every on-screen line is readable on a phone (>= 28 px at 1080p) and held long enough to read.
  - All UI in the final render comes from real recordings of the shipped product.
```

## Version 1.0.0: 6 of 6 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T17:59:45 | hyperframes-local | default | darwin-a8f040c2 | PASS | 17.57 |
| 2026-12-04T17:59:53 | hyperframes-local | default | darwin-a8f040c2 | PASS | 8.47 |
| 2026-12-04T18:00:04 | hyperframes-local | default | darwin-a8f040c2 | PASS | 10.78 |
| 2026-12-04T18:12:34 | hyperframes-local | default | darwin-a8f040c2 | PASS | 32.13 |
| 2026-12-04T18:12:56 | hyperframes-local | default | darwin-a8f040c2 | PASS | 21.72 |
| 2026-12-04T18:13:16 | hyperframes-local | default | darwin-a8f040c2 | PASS | 20.0 |

## Inputs (fixtures)


