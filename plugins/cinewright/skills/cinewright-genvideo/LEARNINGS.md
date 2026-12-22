# Learnings: cinewright-genvideo

Procedural lessons for [SKILL.md](SKILL.md). Research findings live in [RESEARCH.md](RESEARCH.md); every change is logged in [CHANGELOG.md](CHANGELOG.md); test runs in [TESTS.md](TESTS.md); state in `evergreen.json`. Format: [MAINTENANCE.md](MAINTENANCE.md) (LEARNINGS-FORMAT in the evergreen protocol). Retired entries go to LEARNINGS-ARCHIVE.md with a reason.

Write an entry the moment a real signal happens: a user correction, the same error twice, a workaround, an environment fact, a failed test. Check existing entries first: add, update, retire or none. Trigger and Hypothesis are required.

## Active

### L-001 · 2026-10-03 · Keep the verbatim identity guard in the compiler
- Trigger: 2026-10-03, first run of `compile --sequence` on the example: the header described only the first card's cast, and the guard stopped with 'identity of tomas not verbatim in 1C'
- Hypothesis: Multi-card output paths are easy to get wrong silently; the guard turns a silent drift into a stop
- Rule: Never weaken the guard; any new output mode must pass it on the example before it ships
- Evidence: C-20261003-1 (shared/lib/cine.py compile_cards, tests/test_cine.py), confirmed 2026-10-03
- Scope: skill
- Status: active · helpful 1 · harmful 0 · last_confirmed 2026-10-03

### L-002 · 2026-10-03 · Never present a cinewright default as a vendor number
- Trigger: 2026-10-03: the first Veo card carried a 150-word guide; the re-check found Google gives only a 1,024-token cap
- Hypothesis: A plausible number written next to vendor facts reads as a vendor fact
- Rule: Label every cinewright default in a model card as 'its own default, unverified'
- Evidence: C-20261003-1 (references/veo-3-1.md Numbers), confirmed 2026-10-03
- Scope: skill
- Status: active · helpful 1 · harmful 0 · last_confirmed 2026-10-03

### L-003 · 2026-10-03 · Take a model's syntax from the vendor's guide, not from notes or briefs
- Trigger: 2026-10-03 re-verification: three syntax claims in the research brief and local field notes differed from vendor guides (Seedance `@Image1` vs `@Image 1`; H3 bracket moves vs amplitude sentences; H3 Timeline beats vs labelled fields)
- Hypothesis: Second-hand prompt syntax drifts as vendors revise guides; local notes record what worked once, not the documented form
- Rule: Write a card's Compile block from the vendor's own example and test it with a regex that must match that example too
- Evidence: C-20261003-2 (tests/test_cine.py TestModelCards), confirmed 2026-10-03
- Scope: skill
- Status: active · helpful 1 · harmful 0 · last_confirmed 2026-10-03

### L-004 · 2026-10-03 · Shots in one generation must restate where each person stands
- Trigger: 2026-10-03, first local H3 compile of the three-shot example with `--sequence`: card 1A's frame positions and props in hand were missing, because people are described once in the shared header
- Hypothesis: The header carries who people are; where they stand changes per shot and has to travel with the shot
- Rule: Every sequence block includes the staging part (position and prop in hand); a new layout must keep it
- Evidence: C-20261003-2 (shared/lib/cine.py card_parts staging), confirmed 2026-10-03
- Scope: skill
- Status: active · helpful 1 · harmful 0 · last_confirmed 2026-10-03

### L-005 · 2026-10-03 · An eyeline needs a target, not only a frame direction
- Trigger: 2026-10-03, first local H3 render of the three-shot example (one 14 s generation, seed 101): card 1B said 'Maren is looking toward frame right' and she looked almost into the lens; take 2, same seed, with 'looking toward frame right, at Tomas' fixed it
- Hypothesis: A bare direction is weak conditioning next to a close-up's pull toward the lens; a named person or object gives the gaze somewhere to land
- Rule: The compiler writes every eyeline as direction plus the card's looks_at (a character by name, an object as written); cards should always fill looks_at
- Evidence: C-20261003-2 (shared/lib/cine.py card_parts, failures-picture eyeline-wrong row), confirmed 2026-10-03 by a same-seed re-render
- Scope: skill
- Status: active · helpful 1 · harmful 0 · last_confirmed 2026-10-03

### L-009 · 2026-10-07 · A simile in the source becomes a literal object; rewrite it as what is seen
- Trigger: library film test 2026-10-06: the novel's sorcerers hang in the sky "as though from wires"; pasted into the prompt, the image model drew wires from their backs
- Hypothesis: Models render every concrete noun in the prompt; "as though" does not mark it as a comparison
- Rule: Before a source line goes into a card, rewrite similes and metaphors as the visible fact ("floating free, held up by nothing"), and never keep the compared object's noun
- Evidence: s8 ruin still (rejected) vs the rewritten still and v2-v5 renders, no wires; ai-docs/notes/2026-10-07-library-film-test.md
- Scope: skill
- Status: active · helpful 1 · harmful 0 · last_confirmed 2026-10-07

### L-010 · 2026-10-07 · A count in an identity string is drawn literally
- Trigger: library film test: "a beard streaked with five distinct white strands" rendered as five rigid white prongs in every text-only take
- Hypothesis: A number plus a noun reads as countable separate objects, so the model makes them distinct and stiff
- Rule: Describe texture, not counts, in identity strings ("shot through with thin streaks of white"), and let a face reference carry the detail
- Evidence: v1 sections 2, 3, 5 (prongs) vs v2-v5 with the new wording and the face reference (none)
- Scope: skill
- Status: active · helpful 1 · harmful 0 · last_confirmed 2026-10-07

### L-011 · 2026-10-07 · A location reference still carries its composition and its mistakes into the shot
- Trigger: library film test: an H3 reference of a ruin with a coiled fire-dragon and two brown-robed figures put coiled necks and brown robes into both renders that used it; a dream still with a half-dome Ward kept the half-dome
- Hypothesis: Reference-to-video copies objects and layout from every picture, not only the identity it was meant for
- Rule: Pass identity references (faces, costume sheets) freely; pass a location or moment still only when everything in it is right, otherwise describe the place in text
- Evidence: v2 and v3 section 8 (drift) vs v4 section 8 without the still (none); v2/v3 dream vs v4 dream
- Scope: skill
- Status: active · helpful 1 · harmful 0 · last_confirmed 2026-10-07

### L-012 · 2026-10-07 · A line from a speaker who is not in the shot comes out of a face that is
- Trigger: library film test, owner's review on 2026-10-07: card 6D had only the hero in shot and a rival sorcerer's shout from the dark as dialogue; the compiled H3 prompt wrote it as a plain "says" line and the hero said it. The owner has seen the same swap in other generated videos
- Hypothesis: Joint audio-video models lip-sync speech to a visible mouth; a name in the prompt does not tell them the speaker is absent. The H3 guide has an exact phrase for this ("says in an off-screen voiceover", then the on-screen lips stay closed) that the compiler did not use
- Rule: Keep every speaker in the card's cast. When the line must stay off screen, compile with the model's voiceover template (H3 `dialogue_offscreen`) and the silent clause for everyone in shot; on a model with none, leave the line out of the prompt and lay it in the mix. `continuity diff` OFFSCREEN and `compile` warn
- Evidence: library_120s_best_c section 6 (wrong mouth); compile of 6D after the fix writes the voiceover form; tests TestSpeakers (7). No re-render yet: the fix is unverified on H3 output
- Scope: skill
- Status: active · helpful 1 · harmful 0 · last_confirmed 2026-10-07

### L-013 · 2026-10-10 · Cast order sets reference order, so a prop reference can lose its place to a fourth face
- Trigger: a ten-section disaster-parody film on MiniMax H3 (four references per generation). A section whose first card cast four people listed four face references first, so the card's prop reference (a giant candy on its cart) came fifth and was dropped; the render shrank the candy to person height and put it on a two-wheeled hand truck. Casting only the leader in that first card put the prop reference second, and the next render drew it at the right scale.
- Hypothesis: `compile` adds references in order of first appearance, cast before card refs within a card; the render keeps the first N the model accepts.
- Rule: when a prop's look or scale matters in a section, read the compiled params' `refs` before rendering; if the prop is past the model's limit, cast fewer people in the earliest card (name the others in the action; their identity text still compiles in from later cards) so the prop's reference lands inside the limit.
- Evidence: owner's film test, section 3, takes v1a (four faces, candy shrank) and v2 (leader only in the first card, candy at scale)
- Scope: skill
- Status: active · helpful 1 · harmful 0 · last_confirmed 2026-10-10

### L-014 · 2026-10-10 · Nouns and glows in the style bible's look line are drawn in every shot
- Trigger: the same film's look line said "sweeping helicopter shots"; small stray helicopters appeared in the city skies of three sections, even after a card said "a clear, empty blue sky". The liquid's description ("glowing amber where the sun shines through it") drew glowing orange, lava-like patches in a flood wave.
- Hypothesis: `compile` puts the look line at the head of every generation, and the model cannot tell a phrase about the camera from a phrase about the scene.
- Rule: keep object nouns out of the style bible's `look` and `lighting` lines ("sweeping aerial camera moves", not "helicopter shots"), and keep glow words off any substance that must read as wet. When an unwanted object recurs across sections, search the look line first.
- Evidence: owner's film test, sections 6 and 8 (helicopters), section 7 (lava-like wave)
- Scope: skill
- Status: active · helpful 1 · harmful 0 · last_confirmed 2026-10-10

### L-015 · 2026-10-10 · A style rule line about speaking can be spoken aloud by the video model
- Trigger: the same film's style `lighting` line said "every line is spoken to another person in the scene" to stop lens-talking. In a section whose only line was one word, MiniMax H3 voiced that sentence over the next shot; the word-recall score still read 1.0.
- Hypothesis: `compile` puts the line in every generation's head; a sentence about speech is the nearest speech-shaped text when a section runs out of dialogue.
- Rule: write the anti-lens-talking rule about looks only ("only ever look at each other or at the danger in front of them"); keep sentences about speaking or lines out of the style bible. Check every speaking section's full transcript, not only recall.
- Evidence: owner's film test, section 7 (extra speech at 4.8-8.6 s; repaired by splicing sound from another take)
- Scope: skill
- Status: active · helpful 1 · harmful 0 · last_confirmed 2026-10-10

### L-016 · 2026-10-16 · A fight card's hits land when each hit has its own timecode; prose lets the model invent the fight
- Trigger: open test 2 of the fight-planning research note, on a rapier duel's card of three quick touches to one arm (a 3 s card, 107 frames): the card's prose against the same card with a `Timeline:` giving each hit and its reaction its own 0.8 s range, at 40 steps with no speed LoRA and at the 8-step turbo; same seed, refs, set tag and Canny control.
- Hypothesis: a forum maker landed punches with every hit on its own timecode; in one prose sentence the model chooses its own fight.
- Rule: write a fight card's action as a timeline, one hit and its reaction to a range, in the order they happen, and keep the 8-step turbo. Both timeline takes kept the card's over-the-shoulder staging and aimed each lunge at the named arm; both prose takes lost the staging (one opponent ran past into the background, the other became a body-to-body melee) with no clear touch. Forty steps gave cleaner motion but no better hits, at 3.5 times the time (14.8 against 4.2 min). Expect each stamped hit 0.3-0.9 s off its range and blood on the wrong part of the limb; treat the stamps as order and rhythm. Check hits on a frame strip every 0.4 s: a 2x2 judge sheet holds four frames of a 4.5 s clip and cannot count three touches.
- Evidence: a duel project's test folder (four takes of one card, frame grids, `qc judge --twice` reports); the research note's open test 2.
- Scope: skill (fight cards, timed beats on H3); a card field for timed beats is proposed in cinewright-movement L-009's change list
- Status: active · helpful 1 · harmful 0 · last_confirmed 2026-10-16

### L-017 · 2026-10-24 · `prop-where-spoken-line-late`: a timed beat's words are spoken, and a line after the timeline is said after it
- Trigger: field lesson, a news-parody film, generation 2F+2G (a question, then a knight's half-line cut off by an arrow at 6.0 s, guide frame at 6.3 s), five takes: the card's prop `where` read "only once it strikes, then stuck in the right side of Rainald's neck"; Whisper heard "Once it strikes" spoken before the line in two takes, and in all five the line (written after the `Timeline:`, as compile places it) was said at about 5.3-6.7 s, so the knight talks on with the arrow in his neck.
- Hypothesis: a clause with a verb of action next to the speaker reads as speech to the voice (like L-015's style line), and the model speaks a sequence block's line after the timeline's ranges, not inside the range that says he starts his answer.
- Rule: give a prop's `where` a place only ("in the right side of his neck"), never an event or a time; when a line must end before a timed beat, put the speech sentence inside the timeline range where it belongs (`[3.0s-6.0s] ... says: <d>...</d>`) and leave the beat's range without speech. Check the speech band against the beat's time on every take.
- Evidence: the film's d1-d3 G08 takes (speech level per 0.25 s, transcripts in scores.json); repair pass r1 G08 t6-t8 (the line moved into its slot, but the arrow was in from the cut once the clause went, because the prop sentence opened the shot); repair pass r2 with the prop sentence moved to the strike: the arrow held until 6.0 s in 2 of 3 takes, and every r2 transcript is clean (project README, Session 5).
- Scope: skill (compile of timed beats in sequences; a compile change would put dialogue inside its timeline range)
- Status: active · helpful 1 · harmful 0 · last_confirmed 2026-10-24

### L-018 · 2026-10-24 · `guide-prop-shape-copied`: a pinned guide still sets how the prop looks, so fix its shape there
- Trigger: field lesson, a news-parody film, generation 2F+2G, Mark (2026-10-24): "the arrow looks weird in both shots". The guide pinned at 6.3 s showed a big plume of goose feathers standing up behind the knight's helmet, and every take drew the arrow that way. Redrawing the guide from scratch with the arrow "in plain view" (Klein, three refs) put arrows through his mouth and cheek and lost the nose guard in all four takes.
- Hypothesis: a pinned frame is copied far more strongly than the prop's text or its ref, so an odd shape in the guide comes back in every take. A from-scratch redraw puts a thin object into the face because the prompt places it next to the face.
- Rule: check a guide still's props at full size before pinning it, as a viewer will see them. To fix one, edit the kept guide with a single change ("the arrow becomes a short thin shaft ... nothing rises above his shoulder") instead of redrawing it.
- Evidence: the film's `guides/_arrow/` (the failed redraw, seed 1099561, and the edit, seed 1099571, t2 kept); repair pass r5 G08 t12-t14: no plume in any take, the arrow arrives at about 6.4 s in t12 and t14 (README Session 6).
- Scope: skill (guide stills for timed beats; cinewright-movement's contact chain)
- Status: active · helpful 1 · harmful 0 · last_confirmed 2026-10-24

### L-019 · 2026-10-24 · `cut-before-the-fall`: a prop stuck in a figure stays in the air when the figure falls
- Trigger: field lesson, a news-parody film, generation 2F+2G (an arrow strikes a knight in the neck, then he drops out of frame), repair pass r5 t12 and t14. Mark (2026-10-24): "Both looked great until the soldier fell because it left the arrow hanging in mid air." In both takes the arrow sits right in the neck from about 6.3 s; from about 7.1 s the knight falls and the arrow stays where it was.
- Hypothesis: the model tracks the stuck prop as part of the scene, not of the body, once the body moves fast; the pinned guide frames (all before the fall) fix the arrow's place in the frame.
- Rule: when a prop sticks into a figure who then falls or moves fast, end the shot on the hit and its first reaction, and play the fall off screen or in the next shot's sound. Write the card that way from the start; if a take already has the fall, cut it in the edit before the figure moves.
- Evidence: the film's r5 G08 t12 and t14 sheets from 5.8 s at 6 fps; kept t12 cut at about 7.05 s (project README, Session 7).
- Scope: skill (cards with a stuck prop; cinewright-edit's cut points)
- Status: active · helpful 1 · harmful 0 · last_confirmed 2026-10-24

### L-020 · 2026-12-22 · `find-each-number-on-its-page-again`: a card's numbers are searched again on the page before it ships
- Trigger: four new model cards were written from notes on the vendors' pages. A second pass looked up every number on its page and found four that did not hold: a prompt limit that belonged to another field of the same API, a release date that only a reseller gave, a silent default that no page states, and a price that was never read again.
- Hypothesis: notes keep the number and lose the field, the page and who said it. Two endpoints of one vendor also use the same words for different limits.
- Rule: after writing a card, search each price, length, size, limit and id on the page it came from. Name in brackets behind the source what it holds, `URL (prices)`. When a page is silent, or two pages disagree, write that on the card and do not leave the number bare.
- Evidence: C-20261222-1; PixVerse's 2,048 characters (the sound-effect field), Muse Video 2's date (Runway's change log), both now marked on the cards.
- Scope: skill (model cards); cinewright-curate L-002 is the same rule for licences
- Status: active · helpful 1 · harmful 0 · last_confirmed 2026-12-22
