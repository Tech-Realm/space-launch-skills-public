# Launch film (motion-graphics, HyperFrames)

## Goal
A 45-75 s launch film that shows the real product doing real work, in a calm monochrome look, built as editable HTML (HyperFrames) so it can be re-cut for 16:9 and 9:16 and re-rendered whenever the UI changes. Organic engagement comes from restraint and real footage, not ad spend (Raycast 3.8% likes/view with no ads vs ad-boosted films at 0.04%).

## Steps
1. Write the beat sheet first (copy the table in this pack's source.md): hook 0-3 s, thesis card, one beat per feature (text card -> real UI, 3-6 s each), payoff card, end cards. 16-23 shots per minute for motion-graphics style.
2. Record real footage: scripted browser recordings at 2x DPI (Playwright/CDP screencast), one clip per beat, 4-8 s each, plus one "busy" wide shot. No recreated UI.
3. Copy `code/film/` and keep one sub-composition per scene (`compositions/<scene>.html`, `<template>` wrapper, styles and script inside it, host id == template id == timeline key).
4. Put each clip in its feature scene as `<video id=... src="assets/<clip>.mp4" muted playsinline>` (never `crossorigin`), windowed on the black canvas with a soft shadow, slow 3-6% push-in (`scale` tween over the whole beat).
5. Type: plain sans headline >= 64 px, mono small caps labels >= 28 px (phone-readable type floor), every line on screen >= 0.5 s + 0.3 s per word. Frame 0 must already show the product (it is the social thumbnail).
6. Music: one licensed instrumental, 100-110 bpm; `npx hyperframes beats assets/music.mp3` and cut beats on downbeats. Replace `assets/pad.mp3` (placeholder). Real UI click sounds optional; no VO in this style.
7. Run `npx hyperframes check --json` until `ok: true` with zero warnings, `npx hyperframes snapshot --at <midpoints>` and look at every frame, then `render --quality looks` and verify duration with ffprobe.
8. 9:16 cut: duplicate the project, set 1080x1920, crop each UI clip to the active panel and stack the type above.

## Edge cases
- UI that changes before launch: keep footage recorder scripts in the product repo; re-record and re-render, the composition stays.
- Split-screen beats become unreadable in 9:16: drop them from the vertical cut rather than shrink.
- Captions burned into footage can collide with crops: crop windows so text never sits under a caption.
- Long feature names: shorten to <= 6 words per card; the craft check flags lines held too briefly.

## Don'ts
- No AI-glow gradients, no recreated or mocked UI in the final film, no stock footage of people typing.
- No benchmark charts unless the numbers are real and sourced.
- No hype words (revolutionary, magic, game-changing) and no em-dashes in on-screen copy.
- Never name the founder on screen or in captions unless they asked to be named.
- Never cut footage from the reference launch films; they are for analysis only.
