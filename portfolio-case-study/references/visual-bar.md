# The visual bar (from studying all 36 Musemind case studies)

## What award-level case-study imagery does
1. **One hero device, staged as product photography.** A Studio Display, MacBook, iPad or phone in a lit physical scene (fabric, fluted panels, grass, concrete) tinted to the brand colour. Never a flat screenshot on grey.
2. **Each project owns one colour family.** Section panels are the brand colour (solid or soft radial), and devices bleed off the panel edge.
3. **Phones in staggered rows** on colour fields, with crisp screens, real bezels and a status bar.
4. **System boards**: colour tokens with *roles*, type specimen and scale, motion curve, components. Often dark, with a big title.
5. **Restraint**: almost no text inside images, no floating fake-UI stickers, no gradient soup.

## Scene recipes (all in assets/scene-kit.html)
| Slot | Scene | Why it works |
|---|---|---|
| Cover 4:3 | Same studio set as the hero, re-composed for 4:3 (laptop + larger phone, more floor) | Cards are seen small: one clear subject, brand colour field |
| Hero 16:9 | Brand-colour studio (cyc wall + floor + horizon line) with leaf/window light, laptop + phone with contact and cast shadows | Product-photo credibility plus human warmth |
| Challenge 16:9 | Before laptop small, desaturated and dimmed behind; after laptop larger in front; mono labels under each | Fair comparison of the *same* element; a split slider compares mismatched halves |
| Feature: copy/motion | Oversized laptop bleeding off right and bottom, screen frozen mid-animation (e.g. half-lit words) | Shows the motion in a still; editorial crop |
| Feature: stacking/layers | Real component captures pulled apart in 3D (rotateX ~52°, rotateZ ~-30°, translateZ steps of 140 with translateY offsets so every headline reads) | Shows structure that a flat screen can't |
| Feature: data chapter | 3 phones staggered on the chapter's own colour | Musemind standard |
| Feature: one action | 4 phones on the accent's complementary colour, each at a different section, so the CTA is the only accent on screen | The idea is visible without annotation |
| Full-width 16:9 | Full page as 3 tilted columns (perspective, rotateX 38°, rotateZ -22°), staggered, bleeding the edges | Shows the narrative arc at once |
| Landing page | Studio Display on a fluted wall (wide ribs ~56px with cylindrical shading) + desk plane | Physical context |
| Design system | Dark brand board: Aa specimen, tokens with roles, plotted easing curve, buttons | Reads as a system, not a palette |
| Icons/illustrations | Die-cut sticker sheet (white backing, thick white outline, 2-layer shadow), one sticker loose on the desk | Tactile, brand-true |
| Responsiveness | Monitor + tablet + phone family in the hero's studio, all showing the same screen | Shows the layout holding across sizes |

**Vary the screens.** The same hero screen may appear in the hero and the responsiveness image only. Give every other slot its own chapter.

## Device realism checklist
- MacBook: lid radius larger at top, thin aluminium rim, notch, 16:10 screen; base wider than lid (−6.5% each side) with hinge strip and centre lip; contact shadow under it.
- Studio Display: thin black bezel, aluminium rim, 16:9 screen; stand is a **flat blade** (flat gradient, not a cylinder) and a thin foot plate with a lighter top face. The foot must sit ON the floor plane, below the horizon line.
- iPhone: titanium rim gradient, black bezel, Dynamic Island, side buttons, and a **status bar (9:41, signal, wifi, battery) above the page**. Page screenshots have none, and without one the phone looks fake.
- Every object touching a surface gets a contact shadow. Things in light also get a soft cast shadow away from the light.
- Grain overlay (~9% overlay blend) on every scene. The light pattern sits behind devices at ~.2 and above them at ≤ .05.

## Critique loop: fail conditions seen in practice
Render, review every image at full size, fix ALL issues, re-render. Repeat until a round finds nothing.
- Light pattern reads as stamped/repeating, or darkens the UI on screens
- Device cut by the canvas edge where it wasn't intended (lid touching the top edge)
- Text sliced by a frame edge: capture with SETTLE, or crop in whitespace
- Slivers: a 2–10px strip of the next section at a screen's bottom edge. Recapture, or hide that element for the capture
- Overlap that hides key content (a phone covering a stat)
- Before/after comparing different content
- Inconsistent margins between images; frames not sharing top/bottom lines
- Labels with mixed separators, orphaned "·", arrows in a fallback font
- Same screen repeated across slots
- Swatch colour not matching its own hex label
- A mockup exposing a real responsive bug in the design. **Fix the design itself**, then recapture.

## Asset recovery
- No network to stock sites: crop photos out of the supplied screenshot, then 4× Real-ESRGAN (scripts/upscale.py). Check one result visually before using it.
- Cut-outs: flood-fill the background from the borders (keep enclosed whites like a shirt), keep the largest component, erode 1px, blur the alpha 5px, despill blue on the edges.
- Team photos that are placeholders (the same stock person repeated) stay flagged, never presented as the real team.
