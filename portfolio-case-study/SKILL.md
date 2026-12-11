---
name: "portfolio-case-study"
description: Write a portfolio case study as field-by-field CMS copy for the person's Edit Project form, plus award-level visual assets (cover, hero, mockups, boards), self-critiqued until they pass.
---

# Portfolio case study: copy + award-level visuals

Use this when the person wants a case study for their portfolio site, the images for it, or paste-ready CMS copy. It encodes their page template, voice, truth rules, and a proven pipeline for rendering device-mockup imagery without stock photos.

Overview for humans: README.md. Read before starting:
- `references/template-fields.md`: the admin Edit Project form (every field, its limits and the hand-off order), their Swiss site system, voice, truth rules
- `references/visual-bar.md`: what Musemind-level imagery does, scene recipes, device realism, the critique checklist

## 1. Interview first (never write before this)
Ask with AskUserQuestion in rounds of ≤4 questions, choices where possible:
- Round 1: which project + can the client be named; their role; the real problem (multi-select plus their words); tools.
- Round 2: timeline; shipped? real numbers?; which "Beyond the product" items apply; real feedback to paraphrase.
- Follow up on anything thin: what a named tool was actually used for, assets available (live site, before version, real photos).
If the project was built in this chat, pre-fill what you know and ask them to confirm or correct it.

## 2. Write the copy
Fill every admin field in the hand-off order (references/template-fields.md): Name, Slug, Long title (reads after a colon), One-line description, meta, dropdown suggestions, image briefs, sections, SEO. Approach = exactly 4 phases of what actually happened. Each Solution feature = one decision plus its effect. Conclusion: no invented metrics. Empty results beat fake ones.

## 3. Get clean screens of the real design
- Build or get a renderable page. For a Claude Design artboard: strip `<x-dc>`/`<helmet>` into plain HTML, replace `/_blob/<id>` with local files, self-host fonts via npm `@fontsource-variable/*` (Google Fonts is often unreachable).
- Write a shots.json and run `scripts/capture.py` (reduced motion, no smooth scroll, SETTLE so no text is cut). Typical set:
  desktop 1440×900 @2x (hero, each chapter, CTA, a 1440×810 for 16:9 monitors), phone 390×844 @3x per chapter, tablet 834×1194 @2x, element captures of repeating components, and one full-page @1x.
- Hide decorative bands (tickers) with `js` when only a sliver of them would show.
- Low-res photos in the source: crop, then `scripts/upscale.py` (4× Real-ESRGAN, tiled CPU).

## 4. Stage the scenes
Copy `assets/scene-kit.html` next to the screens (`scr/*.png`), run `scripts/gobo.py gobo.svg` (also writes grain.svg next to it), and swap fonts, brand colours and screen file names. The kit has MacBook, Studio Display, iPhone (with status bar), iPad, studio cyc, fluted wall, colour panels, 3D layer stack, page cascade, design-system board and sticker sheet. Pick the recipe per slot from references/visual-bar.md. 16:9 = 1440×810, 16:10 = 1440×900 (class `s10`).
Render with `scripts/render_scenes.py scenes.html out s1 s2 …`, then export JPG q92 at 2880px wide. Slots: `00-cover.jpg` (4:3, scene s0, 1440×1080: the hero set re-composed, never a crop of the 16:9), `01-hero.jpg`, `02-before-after.jpg` (full-width 1), `03`–`06` solution features, `07-full-scroll-cascade.jpg` (full-width 2), `08`–`11` beyond items.

## 5. Critique loop (mandatory)
Look at every image at full size, as an award-jury art director and a pixel inspector. Use the fail list in references/visual-bar.md. Write down every issue, fix all of them, re-render, look again. Stop only when a full round finds nothing. If a mockup exposes a real bug in the design (overlaps at tablet width, a squeezed mobile list, a wrapping nav), fix the design, republish it, then recapture.
When republishing a Claude Design artifact: list_files first. If the version moved, read the live file and diff it against your copy so none of the person's edits are overwritten.

## 6. Final alignment check (mandatory, before delivering)
Copy and visuals must describe the same thing. Do both halves:
1. Mechanical: `python3 scripts/check_assets.py fields.txt IMAGE_DIR`. It checks that every image field names a file that exists, that each aspect ratio matches its slot (cover 4:3, hero and full-width 16:9, solution and beyond 16:10), that no image is reused or left unused, that Approach has all 4 steps, that 1–2 sentence fields are within the limit, and the slug format. Fix until it prints ALL CHECKS PASSED.
2. Visual: open each image next to its brief and its section text, and confirm:
   - the brief names only what is actually visible (devices, colours, which screen, labels)
   - the feature/beyond text describes the decision this image shows (e.g. "stacking" text ↔ stacked-cards image)
   - numbers, names and labels visible in the image match the copy exactly (13M+ vs 13m+, product names)
   - the image order follows the page order: Cover, Hero, Full-width 1 (after The challenge), features 1–4, Full-width 2 (after Solution), beyond 1–4
   Change the copy or re-render the image until every pair matches. Report the result in one line.

## 7. Deliver (in this order, all in the chat)
1. **Previews**: SendUserFile every image (display render) so the person can see them.
2. **Fields**: the CMS copy IN THE CHAT, never only in a file. Per field: the exact field label on a plain line, with the image file name in parentheses on that same line for every image field (e.g. `Solution feature 2 image brief (04-feature-stacked-cards.jpg)`), then the value alone in its own code block so it has a copy button. Values are plain text: no markdown inside, no JSON, no quotes, no file names. Keep the hand-off order from template-fields.md. Notes (dropdown picks, empty results) go after the last field, outside any code block.
3. **Image zip, when asked to upload**: zip the final JPGs (`<project>-case-study-images.zip` holding a folder of `00-cover.jpg … 11-responsive.jpg`), send it, and give a table mapping each file to its admin field.
4. **Alt text**: one code block per file, headed by the file name. Each describes what is literally visible (devices, product name, key on-screen words, colours) in under 125 characters. No "image of", no claims or adjectives that aren't in the picture. Alt text is not the brief: the brief tells the person what to pick, and the alt text tells a screen-reader user what's there.
5. **Close**: the alignment-check result in one line, what changed, and honest flags (mockups are code-rendered, not photographs; placeholder photos still present; anything unverified).

Offer steps 3 and 4 proactively once the fields are accepted, since the person needs both to publish.
