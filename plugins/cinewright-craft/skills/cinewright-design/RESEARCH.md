# Research: cinewright-design

Findings that back [SKILL.md](SKILL.md). Changes they caused are logged in [CHANGELOG.md](CHANGELOG.md); procedural lessons live in [LEARNINGS.md](LEARNINGS.md); test runs and their evidence in [TESTS.md](TESTS.md); schedule and state in `evergreen.json`. Protocol: [MAINTENANCE.md](MAINTENANCE.md).

Topic: Production and costume design for AI video: turnaround sheets, clean references, prop constants, costume arc and color script. Tier `slow`. Last refresh 2026-10-04; next due 2027-02-01.

## Current understanding

- Settled (craft): color scripts, costume arcs, breakdown stages, silhouette readability and period props (LoBrutto 2002; Landis 2012; Block 2008).
- Settled (AI-specific, field lessons 017 and 019): one turnaround sheet holds identity across views; a reference image outranks the text, so every mark on it is copied.
- Settled (first local render, 2026-10-03): a prop named by one word was drawn differently (cardboard, not tin); a fixed description fixes the look across shots.
- Unverified: the 1%-of-width figure for copied marks is a rule of thumb from local renders.

## Open questions

- Do hosted models (Veo ingredients, Kling elements) copy reference marks as strongly as the local model did?
- Should props.json carry per-scene state (new, burnt, broken) like wardrobe does?

## Search plan

Four tracks; every refresh runs at least one query on each, scoped to the time since the last refresh.

Subject:

- `production design color script film <year>`
- `costume design breakdown continuity <year>`

Tooling:

- `path:SKILL.md "turnaround"` on GitHub code search; skills.sh weekly installs for `character design`
- `https://registry.modelcontextprotocol.io/v0/servers?search=character%20sheet`

Practice:

- `character turnaround sheet consistent AI video reference <month> <year>`
- `reference image logo copied video model <year>`

Testing:

- `subject consistency reference image video benchmark <year>`
- `path:SKILL.md character design evals`

Best sources (primary first): LoBrutto, The Filmmaker's Guide to Production Design; Landis, Costume Design; Block, The Visual Story; vendor reference-image docs. Noisy: prompt packs for character sheets.

## Findings log

Newest first. `Track` is subject, tooling, practice, or testing.

### R-20270101-1 · 2027-01-01 · A turn of mood needs no padding; more cues do not make a feeling clearer
- Summary: Measured on studyforrest: one feature film, 12 viewers rating without pause, 9 observers of every shown emotion. Viewers who had just felt something bad were as happy at the next glad moment as those who had not (-1.3 of 26 points, range -6.6 to 2.5). How many kinds of cue show an emotion did not change how many observers name it, once its strength is equal. One film, ratings by keys.
- Track: subject
- Sources: https://github.com/psychoinformatics-de/studyforrest-data; question from Greg M. Smith, Film Structure and the Emotion System, 2003
- Magnitude: 0.1
- Applied: none; nothing here said the opposite

### R-20261222-1 · 2026-12-22 · The image model's licence covers the sheet, and the film made from it
- Summary: read on the models' own pages. Apache-2.0: Qwen-Image-2512, Qwen-Image-Edit-2511, FLUX.2 klein 4B. Research or non-commercial only: Qwen-Image-2.1, FLUX.2 klein 9B. MiniMax H3 Image (November 2026) takes up to 16 pictures in one call; its licence bars the USA, the EU, the UK and South Korea without a permit, results included. A LoRA trained on MiniMax H3 is a derivative under H3's licence and carries the same limits.
- Track: subject
- Sources: https://huggingface.co/Qwen/Qwen-Image-2.1/raw/main/LICENSE, https://huggingface.co/Qwen/Qwen-Image-2512, https://huggingface.co/Qwen/Qwen-Image-Edit-2511, https://huggingface.co/black-forest-labs/FLUX.2-klein-4B, https://huggingface.co/black-forest-labs/FLUX.2-klein-9B (licence field), https://huggingface.co/MiniMaxAI/MiniMax-H3-Image, https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- Magnitude: 0.3
- Applied: C-20261222-1

### R-20261214-1 · 2026-12-14 · Ageing one character across a series (r/aifilmmaking thread)
- Summary: makers keep one person across ages by designing one anchor age (usually the adult) and making the others from it, by fixed features and one permanent mark in every prompt, by approving all ages side by side in the same view and light, and by a habit matched across the time cut. The poster's chained route (each age from the nearest one) drifted until the teenager read as a sister; one reply named the chain as the cause. New entry age-stages. Practitioners' reports, unmeasured; no render run.
- Track: practice
- Sources: https://www.reddit.com/r/aifilmmaking/comments/1ygqe83/how_do_you_age_a_recurring_character_for_a_series/
- Magnitude: minor
- Applied: C-20261214-1

### R-20261114-1 · 2026-11-14 · Felleman, Art in the Cinematic Imagination (2006)
- Summary: artwork props carry medium, colour, size, period, maker, and a portrait must match its sitter's identity string; an ageing artwork changes by stated stages; a one-time palette break marks a reveal. Noted, no change: show a fragment of a great in-story artwork and reactions, not the whole. Book rules, unverified.
- Track: subject
- Sources: Susan Felleman, Art in the Cinematic Imagination, University of Texas Press 2006 (paraphrased; no text copied)
- Magnitude: minor
- Applied: C-20261114-1

### R-20261113-2 · 2026-11-13 · Dated source per period prop; visual concept and cliche check (Art Direction Handbook)
- Summary: prop-constants: each period prop names a dated source and year, no guessed details; visual-structure: one-line visual concept and a cliche check. Book rules, unverified.
- Track: subject
- Sources: The Art Direction Handbook for Film (paraphrased; no text copied)
- Magnitude: 0.2
- Applied: C-20261113-2

### R-20261113-1 · 2026-11-13 · Bellantoni, If It's Purple, Someone's Gonna Die (2005)
- Summary: Default readings per hue variant and motif devices (character arc, faction colour, held-back colour, entering colour, show before remove). Every reading is the author's classroom observation and hindsight on Western films: book rule, unverified, culture-bound, no measurement or controls. It disagrees with Block's taught-meaning rule; reconciled as Block's rule stands and the table marks where a taught meaning starts uphill. The held-back check (cards graph RESERVED) was measured on one local film's bibles with five trial reserved hues: 12 hits, 12 right by eye (one an off-white). The gendered and pseudoscientific claims were left out.
- Track: subject
- Sources: Patti Bellantoni, If It's Purple, Someone's Gonna Die, Focal Press 2005
- Magnitude: minor
- Applied: C-20261113-1

### R-20261004-1 · 2026-10-04 · Initial research
- Summary: Built from the research brief §3 production design and costume rows (subject), field lessons 017 and 019 and the first local render's prop drift (practice), the competitor study (tooling: no competitor keeps prop descriptions as data), and TESTING.md (testing: the prompt-verbatim guard and the PROP warning are checkable).
- Track: subject
- Sources: https://en.wikipedia.org/wiki/Production_designer, https://en.wikipedia.org/wiki/Model_sheet
- Magnitude: n/a (initial)
- Applied: C-20261004-1
