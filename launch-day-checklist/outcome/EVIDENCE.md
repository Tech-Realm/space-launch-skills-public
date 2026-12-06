# Evidence: launch-day-checklist

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check launch-day-checklist`.

## Checks

```yaml
# Run with the pack folder as the working directory.
checks:
  - name: verifier-green-on-sample-launch-site
    description: runs the launch-day gate against the startup-launch-page sample site served locally
    run: sh code/launch_day.sh ../startup-launch-page/code/site /media/launch.mp4 /index.md
    expect_exit: 0
    expect_regex: "RESULT OK"
  - name: verifier-catches-broken-site
    description: the gate fails (exit 1) on a folder with missing launch files
    run: mkdir -p /tmp/lp-broken-site && printf '<html><head><title>x</title></head><body>hi</body></html>' > /tmp/lp-broken-site/index.html && sh code/launch_day.sh /tmp/lp-broken-site /launch.mp4
    expect_exit: 1
    expect_regex: "RESULT FAIL"
rubric:
  - The launch note records deploy commit, rollback commit and the verified URL list.
  - No announcement went out before the verification run was green.
```

## Version 1.0.0: 6 of 6 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T17:59:29 | manual | default | darwin-a8f040c2 | PASS | 2.29 |
| 2026-12-04T17:59:32 | manual | default | darwin-a8f040c2 | PASS | 2.55 |
| 2026-12-04T17:59:33 | manual | default | darwin-a8f040c2 | PASS | 1.57 |
| 2026-12-04T18:11:55 | manual | default | darwin-a8f040c2 | PASS | 3.55 |
| 2026-12-04T18:11:59 | manual | default | darwin-a8f040c2 | PASS | 3.31 |
| 2026-12-04T18:12:02 | manual | default | darwin-a8f040c2 | PASS | 2.94 |

## Inputs (fixtures)


