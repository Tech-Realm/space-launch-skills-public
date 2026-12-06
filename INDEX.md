<!-- lp:generated:start -->
# Launch skills (public packs): pack index

Space `launch-skills-public` · category build · visibility public-approved · owner waleed

## build

### launch-day-checklist 1.0.0

Go-live runbook for a site or app launch: pre-flight, deploy with a recorded rollback commit, automated verification of every launch URL, content types, SEO/OG and agent-readable files, then announce. Includes a verifier script that runs against a local folder or production.

Goal: Launch without surprises: every link on the launch page works in production, the rollback is one command away, assistants and search engines read the right facts, and the announcement goes out only after the site is verified.

- path: `launch-day-checklist/`
- keys: none
- tools: python3, git, sh
- tested with: claude-opus-5-5
- checks: L2 test-verified · 2/2 via manual · reliability 6/6

### launch-film 1.0.0

Plan and build a 45-75 s product launch film in HyperFrames (HTML to video) with the structure proven by Cursor/Raycast/Cowork launches: hook, thesis card, real-UI feature beats with slow push-ins, payoff card, mono end cards. Starter passes hyperframes check with zero findings.

Goal: A 45-75 s launch film that shows the real product doing real work, in a calm monochrome look, built as editable HTML (HyperFrames) so it can be re-cut for 16:9 and 9:16 and re-rendered whenever the UI changes. Organic engagement comes from restraint and real footage, not ad spend (Raycast 3.8% likes

- path: `launch-film/`
- keys: none
- tools: node>=22, ffmpeg, npx hyperframes@0.10.10, chromium (installed by hyperframes)
- tested with: claude-opus-5-5
- checks: L2 test-verified · 2/2 via hyperframes-local · reliability 6/6

### startup-launch-page 1.0.0

Launch-day page - launch banner, outcome headline, muted autoplay launch film with Play with sound, one-line install with copy, What's new with New/Beta tags, agent-readable twins (index.md, llms.txt, Accept text/markdown middleware), SEO/OG and a verifier.

Goal: On launch day, one page that makes the launch obvious and the first action effortless: what shipped, a short real film, how to install or sign up in one step, what is new and what is still beta. It must also answer AI assistants correctly in one fetch (markdown twin + llms.txt), and every claim must

- path: `startup-launch-page/`
- keys: none
- tools: python3, playwright-python, chromium, ffmpeg (optional)
- tested with: claude-opus-5-5
- checks: L2 test-verified · 2/2 via static-local · reliability 6/6
<!-- lp:generated:end -->
