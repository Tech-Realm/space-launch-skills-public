# Launch-day checklist

## Goal
Launch without surprises: every link on the launch page works in production, the rollback is one command away, assistants and search engines read the right facts, and the announcement goes out only after the site is verified.

## Steps
1. Pre-flight (day before): copy is true of the shipped build (no unshipped features, no fake numbers); download/install artifacts uploaded with versioned names and checksums; preview deploy reviewed at 390 px and desktop; preview builds are noindex.
2. Approval: launch, DNS changes on client domains, spending and messages to third parties need the owner's explicit OK (file the approval request; do not self-approve).
3. Deploy: merge to the production branch (e.g. Cloudflare Pages git-connected deploy). Record deploy commit and rollback commit (`LAUNCH_REPO=. code/launch_day.sh ...` prints both).
4. Verify production: `code/launch_day.sh https://<domain> /download /install.sh /launch.mp4` -> every path 200 with the right Content-Type, title/description/OG/canonical, llms.txt, index.md, robots, sitemap, markdown twin.
5. Post-deploy: ping IndexNow (or Search Console) for changed URLs; run the agent-read check (ask an assistant the launch questions with fetch only and compare to the brief).
6. Announce: only after step 4 is green. Post from the owner's accounts with their approval; link the page, not the raw media.
7. Write the launch note: what shipped, URLs verified, deploy + rollback commits, known issues.

## Edge cases
- Rebase onto the latest production branch right before pushing; other sessions may have pushed.
- SPA fallback returns 200 for missing files; the verifier checks Content-Type to catch it.
- Media served from a home server or tunnel: verify from outside the LAN (mobile data) before announcing.
- Search engines may need days to index; do not judge the launch by search results on day one.

## Don'ts
- Do not announce before verification is green.
- Do not deploy without a recorded rollback commit.
- Do not send messages or posts in someone's name without their OK.
- Do not change DNS on client domains as part of a launch without explicit approval.
