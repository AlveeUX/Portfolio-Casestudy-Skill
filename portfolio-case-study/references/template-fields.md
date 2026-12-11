# Admin CMS: "Edit Project" form (exact fields, exact output order)

Deliver in the chat (files are a pain to copy from). For each field: the exact label on its own plain line, with the image file name in parentheses on that line for image fields, then the value alone inside its own code block (one copy button per field). The value itself is plain text: no markdown, bullets, bold, quotes or JSON. Every field, including section headings and bodies, is its own plain-text box in the admin. The image file name goes on the label line, not inside the value. A plain-text fields.txt (label line, value line, blank line, with " File: name.jpg" appended to each image value) is kept as a working file only, for check_assets.py. Strip that suffix in the chat delivery.

## Basic info
- Name: short display name.
- Slug: lowercase letters, numbers and hyphens only (drop dots and symbols: "C.U.there" → "cu-there").
- Long title: reads naturally after "Name: ". Starts lowercase unless it begins with a proper noun. The page heading is "[Name]: [Long title]".
- One-line description: one sentence for listing cards and the home page.
- Country / location: optional, short.
- Industry: optional, short.
- Type of work: a FIXED dropdown. You can't see the list, so suggest the closest likely option and say the person must pick from their list. Never present it as free text.
- Services: a FIXED tag list. Same rule: suggest likely tags, and the person picks.

## Images (picked from the media library; the person uploads the files)
- Cover image (4:3): listing/card thumbnail
- Hero image (16:9): top of the detail page
- Full-width image 1 (16:9): between The challenge and Approach
- Full-width image 2 (16:9): between Solution and Beyond the product
For each, give a brief of what it shows, and show the produced file name on the label line so the person can find it in their media library.

## Content sections (each optional; an empty section is hidden)
- Overview heading / Overview body (one paragraph)
- Challenge heading / Challenge body (one paragraph)
- Approach heading + Approach step 1–4 name (1–2 words) / text (1–2 sentences). All 4 or none: the whole section hides if any step is missing.
- Solution heading + Solution feature 1–4 name / text (1–2 sentences) / image brief (16:10). Slots are independent.
- Beyond item 1–4 key / text (1–2 sentences) / image brief (16:10). Suggested keys: Landing page, Design system, Icons and illustrations, Responsiveness. Use only those that apply; another short key is allowed. Slots are independent.
- Conclusion heading / Conclusion body / Conclusion result 1–3 value + label. Results ONLY if real. Otherwise write "leave empty" guidance outside the field values, never a placeholder inside a value.

## SEO
- SEO title: ≤ 60 characters, includes the project name and the kind of work.
- SEO description: 1–2 sentences, ≤ 155 characters, plain and specific.

## Hand-off order (labels exactly)
Name, Slug, Long title, One-line description, Country / location, Industry, Type of work, Services, Cover image, Hero image, Full-width image 1, Full-width image 2, Overview heading, Overview body, Challenge heading, Challenge body, Approach heading, Approach step 1 name, Approach step 1 text … step 4, Solution heading, Solution feature 1 name / text / image brief … feature 4, Beyond item 1 key / text / image brief … item 4, Conclusion heading, Conclusion body, Conclusion result 1–3 value / label, SEO title, SEO description.
Lengths are hard limits: a "1–2 sentences" field never gets 3.

## The portfolio site's own system (copy and briefs must fit it)
- "Swiss product": editorial, confident, restrained. Grayscale, plus ONE warm yellow accent used only on the primary CTA.
- Geist for everything, Geist Mono for labels. Sharp corners, no drop shadows. Subtle, precise motion.
- Project images may carry the project's own brand colour and depth. The site's rules govern the page chrome, not the inside of a case-study image.

## Voice
Confident, specific, outcome-focused. Short declarative sentences. No buzzwords (synergy, leverage, seamless), no AI-isms, no fluff. Show craft through specifics. First person when the person was the solo designer.

## Truth rules (non-negotiable)
- Never invent client names, metrics, outcomes or claims about the person.
- A client's marketing claim ("world's first…") is written as theirs: "positioned as…".
- No numbers → results stay empty, and the impact goes in the conclusion body (paraphrased real feedback is strongest).
- Name only the tools the person says they used, and don't invent what a tool was used for.
- Flag placeholder content (stock team photos, dummy links) before publishing.

