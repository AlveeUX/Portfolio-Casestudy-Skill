# Portfolio Case Study — a Claude Skill

A Claude skill that turns one of your real design projects into a **publish-ready portfolio case study**:

- paste-ready copy for every field of a portfolio CMS "Edit Project" form, and
- a set of **award-level images** (cover, hero, device mockups, design-system boards) rendered from your real design — no stock photos, no AI image generators,

with the copy and the images checked against each other before you get them.

---

## How it works

You ask Claude something like *"Create a case study for my project X"*. Claude then runs a fixed 7-step pipeline:

| Step | What happens | Tooling |
|---|---|---|
| 1. Interview | Two short rounds of tap-to-answer questions: project, client naming, your role, the real problem, tools, timeline, shipped or not, real numbers, real feedback. **Nothing is written before this.** | — |
| 2. Copy | Fills every CMS field in order, in your voice. Strict truth rules: no invented metrics, client claims written as theirs, Results left empty if there are no real numbers. | `references/template-fields.md` |
| 3. Clean screens | Captures the real design at desktop, tablet and phone sizes without cutting any line of text at a frame edge. Low-res photos are upscaled 4×. | `scripts/capture.py`, `scripts/upscale.py` |
| 4. Scenes | Stages the screens as product photography: MacBook, Studio Display, iPhone, iPad, brand-colour studio with leaf-shadow light, 3D layer stacks, page cascade, design-system board, sticker sheet. | `assets/scene-kit.html`, `scripts/gobo.py`, `scripts/render_scenes.py` |
| 5. Critique loop | Every image is reviewed at full size against a fail list (fake light, cut text, repeated screens, typos, wrong swatches…), fixed and re-rendered until a full round finds nothing. | `references/visual-bar.md` |
| 6. Alignment check | Verifies every image field points to an existing file of the right aspect ratio, no duplicates or unused images, all 4 Approach steps, sentence limits, valid slug — then compares each image with its brief and section text. | `scripts/check_assets.py` |
| 7. Delivery | Image previews, every CMS field in its own copy-button block, then (on request) an image zip, a file→field map and alt text for every image. | — |

### What you get

| Deliverable | Format |
|---|---|
| Every CMS field (Name → SEO description) | Label line + copy-button block with only the value |
| 12 images, 2880 px wide | `00-cover.jpg` (4:3), `01-hero.jpg` + 2 full-width images (16:9), 8 section images (16:10) |
| File → admin field map | Table |
| Alt text per image | One block per file, under 125 characters |

More detail on each step and the image slots: [`portfolio-case-study/README.md`](portfolio-case-study/README.md). The exact instructions Claude follows: [`portfolio-case-study/SKILL.md`](portfolio-case-study/SKILL.md).

---

## Repository layout

```
.
├── README.md                          ← you are here
├── dist/
│   └── portfolio-case-study.skill     ready-to-upload package (a ZIP)
└── portfolio-case-study/              the skill source
    ├── SKILL.md                       workflow Claude follows
    ├── README.md                      detailed overview
    ├── references/
    │   ├── template-fields.md         CMS form fields, limits, order, voice, truth rules
    │   └── visual-bar.md              visual standard, scene recipes, critique fail list
    ├── assets/
    │   └── scene-kit.html             device + scene templates
    └── scripts/
        ├── capture.py                 text-safe screen captures (Playwright)
        ├── upscale.py                 4× Real-ESRGAN upscaler (CPU, tiled)
        ├── gobo.py                    organic light-shadow + grain textures
        ├── render_scenes.py           renders each scene to a 2× PNG
        └── check_assets.py            final copy ↔ image alignment check
```

---

## Installation

### Option A — Claude app (web, desktop, mobile)

1. **Turn on code execution.** Go to **Settings → Capabilities** and enable **Code execution and file creation** (called **Create and edit files** in newer layouts). On Team/Enterprise plans an owner enables it, along with Skills, in Organization settings.
2. **Download the package.** Grab [`dist/portfolio-case-study.skill`](dist/portfolio-case-study.skill) from this repo (click the file → *Download raw file*).
   - Prefer to build it yourself? Clone the repo and zip the folder so the folder is the ZIP's root:
     ```bash
     git clone https://github.com/AlveeUX/Portfolio-Casestudy-Skill.git
     cd Portfolio-Casestudy-Skill
     zip -r portfolio-case-study.zip portfolio-case-study
     ```
3. **Upload it.** Open **Customize → Skills** (claude.ai/customize/skills), choose to upload a skill, and select the `.skill` (or `.zip`) file.
4. **Make sure it's toggled on**, then start a new chat and ask: *"Create a case study for my project X."*

> The `.skill` file is just a ZIP with a different extension. If an uploader insists on `.zip`, rename it.

### Option B — Claude Code (terminal)

Claude Code reads skills from folders — no ZIP needed.

```bash
git clone https://github.com/AlveeUX/Portfolio-Casestudy-Skill.git

# Personal skill, available in every project:
mkdir -p ~/.claude/skills
cp -r Portfolio-Casestudy-Skill/portfolio-case-study ~/.claude/skills/

# …or a project-only skill:
mkdir -p .claude/skills
cp -r Portfolio-Casestudy-Skill/portfolio-case-study .claude/skills/
```

Start a Claude Code session and ask for a case study. Skills you've enabled in your Claude account also load in Claude Code when you sign in with the same account.

### Requirements (installed by Claude when the skill runs)

- Python 3 with **Playwright** and **Pillow**, plus a Chromium/Chrome browser
- **npm** (fonts are self-hosted via `@fontsource-variable/*`)
- For upscaling only: `torch` from PyPI and the Real-ESRGAN weights downloaded from GitHub on first run

---

## Using it

Example prompts:

- "Create a case study for my project X"
- "Make the case study images for X"
- "Give me the CMS fields for X"

Have ready if you can: the live site or design file, a screenshot of the old version, any real numbers, and any real feedback.

## Adapting it to your own portfolio

- **Different CMS form?** Edit `references/template-fields.md` (field names, order, limits).
- **Different visual taste?** Edit `references/visual-bar.md` (recipes and fail list).
- **New project look?** Swap fonts, brand colours and screen file names in a copy of `assets/scene-kit.html`; device components and lighting stay the same.

After editing, re-zip the folder (step 2 above) and re-upload it, or re-copy it into `~/.claude/skills/`.

## Honest limits

- Mockups are code-rendered, not photographs.
- Images only show what exists: placeholder content in your design is flagged, never passed off as real.
- Dropdown fields (Type of work, Services) are suggestions — you pick from your own lists.
- Only install skills from sources you trust: this one runs Python scripts and installs packages from PyPI/npm.
