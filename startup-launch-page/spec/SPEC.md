# Startup launch page

## Goal
On launch day, one page that makes the launch obvious and the first action effortless: what shipped, a short real film, how to install or sign up in one step, what is new and what is still beta. It must also answer AI assistants correctly in one fetch (markdown twin + llms.txt), and every claim must be true of the shipped build.

## Steps
1. Copy `code/site/` and replace the demo product: headline (outcome, <= 8 words), sub line, status line (version, price or free tier), CTAs.
2. Film: export the launch film (see the `launch-film` pack) to WebM + MP4 + poster; it autoplays muted and loops, with a Play with sound button that restarts it unmuted. Under reduced motion only the poster shows.
3. Install/sign-up: one copyable line (or one button). For CLIs, the installer must verify a checksum; say so next to the command.
4. What's new: 3-6 items, each tagged New or Beta. Beta = shipped but not finished; never list unshipped work.
5. Agent-readable: keep `index.md` ("in brief" first: what, status, price, install, what does not work yet), `llms.txt`, `<link rel="alternate" type="text/markdown">`, and `functions/_middleware.js` (Cloudflare Pages) so `Accept: text/markdown` on / returns the twin. Use a neutral "Detail pages" list, not instructions to the assistant (assistants flag imperative lines as injection).
6. SEO: title, description, canonical, og:title/description/image (1200x630), JSON-LD SoftwareApplication, sitemap.xml, robots.txt.
7. Run the outcome checks locally, deploy (cloudflare space: Pages deploy), then run `_shared/tools/verify_launch.py https://<domain> --markdown-twin` against production and note the rollback commit.

## Edge cases
- Download not ready at go-live: show "on the way" instead of a dead link; never a 404 on the main CTA.
- Video autoplay blocked: the poster carries the frame; Play with sound still works on tap.
- SPA fallbacks answer 200 for unknown paths: verify media by Content-Type, not just status.
- Preview deployments must be noindex.

## Don'ts
- No fake numbers, waitlist counts, logos or testimonials.
- No claims about features that are not in the shipped build (mark them Beta or leave them out).
- Do not hide brand lists or claims in HTML or JSON-LD that are not visible on the page.
- Do not hotlink the film from a home server; serve it from the site or a CDN.
