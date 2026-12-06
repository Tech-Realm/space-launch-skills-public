# Evidence: startup-launch-page

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check startup-launch-page`.

## Checks

```yaml
# Run with the pack folder as the working directory.
checks:
  - name: launch-page-renders-and-works
    description: 390px and 1280px (+ reduced motion); film muted autoplay / poster, sound toggle, copy install, markdown twin link, no console errors, no horizontal scroll
    run: python3 _shared/tools/check_page.py code/site --expect "h1" --steps outcome/fixtures/steps.json --reduced-motion
    expect_exit: 0
    expect_regex: "RESULT OK"
    timeout: 180
  - name: launch-files-complete
    description: all launch paths 200 with the right content types; title/description/og/canonical; llms.txt, index.md, robots, sitemap
    run: python3 _shared/tools/verify_launch.py code/site --paths / /media/launch.mp4 /media/launch.webm --expect-type /llms.txt=text/plain /index.md=text/markdown
    expect_exit: 0
    expect_regex: "RESULT OK"
rubric:
  - Every statement on the page and in index.md is true of the shipped build.
  - An AI assistant fetching / with Accept text/markdown gets status, price, install and limits in the first screen.
```

## Version 1.0.0: 6 of 6 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T17:59:48 | static-local | default | darwin-a8f040c2 | PASS | 14.23 |
| 2026-12-04T18:00:05 | static-local | default | darwin-a8f040c2 | PASS | 16.59 |
| 2026-12-04T18:00:20 | static-local | default | darwin-a8f040c2 | PASS | 14.21 |
| 2026-12-04T18:12:55 | static-local | default | darwin-a8f040c2 | PASS | 42.86 |
| 2026-12-04T18:13:09 | static-local | default | darwin-a8f040c2 | PASS | 14.37 |
| 2026-12-04T18:13:30 | static-local | default | darwin-a8f040c2 | PASS | 20.72 |

## Inputs (fixtures)

- `outcome/fixtures/steps.json`

