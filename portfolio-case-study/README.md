# Portfolio Case Study skill

Turns one of your real projects into a publish-ready portfolio case study:
paste-ready copy for every field of your admin "Edit Project" form, plus a set of
award-level images (cover, hero, device mockups, boards), checked against each other
before you get them.

It was built from the C.U.there case study and encodes everything that made that one work.

---

## What you get at the end

| Deliverable | Where | Format |
|---|---|---|
| Every CMS field (Name → SEO description) | In the chat | Label line (with image file name for image fields), then a copy-button block holding only the value |
| 12 images | Previews in the chat, then a zip | `00-cover.jpg` (4:3), `01-hero.jpg` and two full-width images (16:9), 8 section images (16:10), all 2880px wide |
| File → admin field map | In the chat | Table |
| Alt text per image | In the chat | One copy-button block per file, under 125 characters |

Image slots:

| File | Admin field |
|---|---|
| 00-cover.jpg | Cover image (4:3) |
| 01-hero.jpg | Hero image (16:9) |
| 02-before-after.jpg | Full-width image 1, between The challenge and Approach |
| 03–06 | Solution features 1–4 |
| 07-full-scroll-cascade.jpg | Full-width image 2, between Solution and Beyond the product |
| 08–11 | Beyond items: Landing page, Design system, Icons and illustrations, Responsiveness |

---

## How to use it

Say something like:
- "Create a case study for my project X"
- "Make the case study images for X"
- "Give me the CMS fields for X"

Then answer the questions. Have ready, if you can: the live site or design file,
a screenshot of the old version, any real numbers, and any real feedback.

---

## How it works (the 7 steps)

1. **Interview.** Two short rounds of tap-to-answer questions: project and client naming, your role, the real problem, tools, timeline, shipped or not, real results, real feedback, which "Beyond" items apply. Nothing is written before this.
2. **Copy.** Fills every admin field in order, in your voice: confident, specific, short sentences, no buzzwords. Truth rules are strict: no invented metrics or claims, client claims written as theirs, Results left empty if there are no real numbers.
3. **Clean screens.** Renders the real design on desktop, tablet and phone with `scripts/capture.py`, which never cuts a line of text at a frame edge. Low-res photos are upscaled 4× with `scripts/upscale.py`.
4. **Scenes.** Stages the screens as product photography with `assets/scene-kit.html`: MacBook, Studio Display, iPhone (with status bar), iPad, brand-colour studio with leaf-shadow light (`scripts/gobo.py`), colour panels, 3D layer stacks, a page cascade, a design-system board and a sticker sheet. Rendered with `scripts/render_scenes.py`.
5. **Critique loop.** Every image is reviewed at full size against a fail list: repeated or fake-looking light, text cut by an edge, slivers of the next section, hidden content, mismatched before/after, the same screen repeated, label typos, a swatch that doesn't match its hex. Everything gets fixed and re-rendered until a round finds nothing. If a mockup exposes a real bug in your design, the design is fixed first.
6. **Alignment check.** `scripts/check_assets.py` confirms every image field points to an existing file of the right shape, with no duplicates and none unused, all 4 Approach steps filled, sentence limits respected, and a valid slug. Then each image is compared with its brief and section text, so the words describe exactly what the picture shows.
7. **Delivery.** Fields in the chat, then on request the image zip, the field map and the alt text.

---

## What's inside

```
portfolio-case-study/
├── SKILL.md                     the workflow Claude follows
├── README.md                    this file
├── references/
│   ├── template-fields.md       your admin form: every field, limits, order, voice, truth rules
│   └── visual-bar.md            the visual standard (from 36 Musemind case studies), scene recipes,
│                                device realism checklist, critique fail list
├── assets/
│   └── scene-kit.html           all scene templates (worked example: C.U.there)
└── scripts/
    ├── capture.py               text-safe screen captures from a shots.json
    ├── upscale.py               4× Real-ESRGAN, tiled, CPU
    ├── gobo.py                  organic leaf/window light shadow + grain texture
    ├── render_scenes.py         renders each scene to a 2x PNG
    └── check_assets.py          final copy ↔ image alignment check
```

---

## Needs

A workspace with Chrome, Python (Playwright and Pillow) and npm. The upscaler installs
`torch` from PyPI and downloads its model weights from GitHub the first time it runs.
Fonts are self-hosted via `@fontsource-variable/*` from npm.

## To adapt it

- **Your form changes:** edit `references/template-fields.md` (field names, order, limits).
- **Your visual taste changes:** edit `references/visual-bar.md` (recipes and fail list).
- **A new project's look:** swap the fonts, brand colours and screen file names in a copy of `assets/scene-kit.html`. The device components and lighting stay the same.

## Honest limits

- The mockups are code-rendered, not photographs. No stock photos or AI image generators are used.
- Images can only show what exists: placeholder content in your design (like stock team photos) is flagged, never passed off as real.
- Dropdown fields (Type of work, Services) are suggestions. You pick from your own lists.
