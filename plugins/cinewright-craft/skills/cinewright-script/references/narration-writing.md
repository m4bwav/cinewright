---
title: Narration writing
slug: narration-writing
summary: Write voice-over against the cut shot list, not before it: each block adds what the picture cannot show, fits the gap before the next sync moment, and reads cleanly aloud.
tags: [script, narration, voice-over, explainer, documentary]
last_checked: 2026-11-13
sources: ["Sheila Curran Bernard, Documentary Storytelling, 5th ed., ch. 14 (book rule, unverified)", "Robert McKee, Story, 1997"]
---

<!-- harvestwright: ms-explain-video https://github.com/limin112/min-skill/tree/main/skills/explain-video tier - 2026-12-04 -->
<!-- harvestwright: ms-digital-human https://github.com/limin112/min-skill/tree/main/skills/digital-human-koubo tier - 2026-12-04 -->

# Narration writing

## Rules

- Write narration after the shot list exists, against the pictures in order. Written first, it describes what the viewer already sees.
- Each block adds what the picture lacks: a name, a date, a cause, a number. Never say what is on screen; never say what the picture contradicts.
- A name lands on the shot where that person or place first shows, not a block earlier or later.
- One idea per block. Size each block to the gap before the next line of sync speech or the next moment that must play clean; at 2.5 words a second, a 6 s gap holds about 15 words.
- Write for the ear: short sentences, subject before verb, no two numbers in one sentence, no words a voice trips on, no "the former and the latter".
- Do the sums. Ages, spans and totals said aloud must agree with each other and with on-screen text.
- No hype words ("incredible", "shocking"). Let the picture carry the weight.
- Fiction: strip the voice-over; if the story no longer reads, the narration is telling and the shots must carry it. A pan over photos is telling too (McKee ch. 20).
- Leave strong moments without narration; silence over a reaction tells more than a line.
- Hold one point of view and one tense through the film.
- Plant what a later block will need, then remind the viewer briefly when it pays off.
- Explainer decks (slides or a recorded page under a voice): the measured narration audio is the master clock. Scale the slide timeline, captions and any recording to the voice file's ffprobe length, never the voice to the picture. Trim a headless-browser recording's lead-in from the head (video length minus audio length) before timing captions, or every caption lands late. A short explainer runs about 8 pages of one point each (hook, context, why, overview, method x3, close), about 90-110 s. Lay out for the record size, not a preview: type in vw, no max-width caps, about 16 % of the height kept free at the bottom for captions.
- Per-segment visual menu (talking explainers, one presenter or several): each segment row carries its line, its language, a short acting note for the delivery, and one visual picked from a fixed menu: big text, image, highlight circle, data card, terminal, flow, tags, bar chart, quote, end roster. One visual per segment, declared, never improvised in the edit. The acting note is the column that pays most. Check each rendered line with the qc words check (`scripts/words.py` in cinewright-qc). A code-made score sounds thin; use a real music bed.

## Numbers

- 2.5 spoken words a second at most (same rate as entry dialogue-for-generated-voices).

## Pitfalls

- A block that runs past its gap and steps on sync speech: trim the words, never speed the voice.
- Narration that explains a joke or a shock the picture has already landed.

## Verify

- Read every block aloud over its shots once. Any stumble or overrun gets rewritten.

Related: see also [nonfiction-honesty](nonfiction-honesty.md), [dialogue-for-generated-voices](dialogue-for-generated-voices.md).
