# Changelog: cinewright-continuity

Every change to [SKILL.md](SKILL.md) and its companions, newest first, each with the reason. Reasons cite findings in [RESEARCH.md](RESEARCH.md) (`R-`), lessons in [LEARNINGS.md](LEARNINGS.md) (`L-`), and test runs in [TESTS.md](TESTS.md) (`T-`). State in `evergreen.json`. Protocol: [MAINTENANCE.md](MAINTENANCE.md).

Entry shape: `### C-YYYYMMDD-n · date · one-line summary`, then `because:`, `files:`, and a sentence on what changed.

### C-20261222-3 · 2026-12-22 · Clothes in an identity string are named by a script; what carries state between shots (0.6.44)
- because: R-20261222-2
- files: scripts/bible_words.py (new), SKILL.md (step 1), references/identity-strings.md (Verify), references/ai-continuity.md (one rule), ../../../../CODEMAP.md, tests/test_cine.py, version fields
- An identity string goes into every prompt word for word, so a garment left in it stays after a costume change. `bible_words.py <project>` names it (exit 1 when it finds any, 2 when a file cannot be read). On eight stories it was not written on, it flagged none of 29 clean strings and found the garment in 23 of 25 outfits.

### C-20261222-2 · 2026-12-22 · Longest take in chain-models; two lessons no longer share an id (0.6.42)
- because: R-20261222-1
- files: references/chain-models.md (15 s on MiniMax H3, 30 to 60 s on some hosted models), LEARNINGS.md (`one-sun-per-exterior` is L-010; L-008 stays with the older lesson)

### C-20261222-1 · 2026-12-22 · Repairing a start frame: the editor's licence comes first (0.6.42)
- because: R-20261222-1
- files: references/start-frame-repair.md (new), references/ai-continuity.md (its two repair rules and their numbers moved there), references/INDEX.md
- Corrected: Qwen-Image-2.1 is not Apache-2.0. A frame that it repaired stays out of a film that is sold. The entry names two editors whose licence allows it.

### C-20261120-1 · 2026-11-20 · retrieved refs carry old looks across segments (0.6.27)
- because: technique-harvest papers 2026-11, arXiv 2610.35001 (reference-memory benchmark)
- files: references/identity-strings.md (one Pitfalls line)
- Prompt states the look every segment, 1-2 refs, swap refs at a look change.

### C-20261119-1 · 2026-11-19 · locked scene state, one sound bed across a chain, extension and multi-shot notes (0.6.22)
- because: technique-harvest sc40 chain-join study (S22, S25, S19, S8, S10, S49, S50, S9)
- files: SKILL.md (bibles: `locked`), shared/schemas/scene-axis-bible.schema.json (`locked`), shared/lib/cine.py (cards new copies it into start_state), references/ai-continuity.md (one Numbers line), references/chain-models.md (new)
- A scene's locked list is inherited by new cards and checked per entry by `qc rubric`. One ambience bed over a chained film, dialogue offset 4-8 frames across each join. Wan VACE extend vs H3 latent continuation; HoloCine, LCT, MultiShotMaster, StoryMem, StoryDiffusion noted with licences, none run.

### C-20261118-2 · 2026-11-18 · One-sided features: per-view renders, showing side, mirror wrong views
- because: user request (technique-harvest GPU test 2026-11-18, post 1xum86v: sheet 10/24 vs per-view 6/24 wrong views)
- files: references/shot-checklist.md (ASYMMETRY row)
- Extends the asymmetric-feature check with the measured route and the mirror fix.

### C-20261118-1 · 2026-11-18 · Asymmetric-feature check
- because: user request (technique harvest 2026-11-18, Reddit post 1xum86v)
- files: references/shot-checklist.md (ASYMMETRY row)
- Bible strings and prompts name each asymmetric feature with side and count; every view is checked for flips.

### C-20261117-1 · 2026-11-17 · Period anachronism check and moving car-interior light (The Godfather Journal)
- because: book distillation (technique-harvest round 20), R-20261117-1
- files: references/shot-checklist.md, references/vehicles.md (one rule each)
- shot-checklist: check takes for lamps, cars, signs, hair newer than the story; vehicles: light passing across faces sells motion. Book rules, unverified.

### C-20261112-2 · 2026-11-12 · ai-continuity: sun relight with the Klein 9B sun-direction LoRA
- because: technique harvest GPU test 2026-11-12b (post 1ulomm5; adopt-partly)
- files: references/ai-continuity.md (one rule, one number)

### C-20261112-1 · 2026-11-12 · ai-continuity: keyframe face fix by image edit
- because: technique harvest GPU test 2026-11-12 (post 1rcemhe; BFS LoRA not adopted on the turbo checkpoint)
- files: references/ai-continuity.md (one rule, one number)

### C-20261109-3 · 2026-11-09 · Diff codes for scene chain, beats, plants, intros and coverage (books round 5, track 26)
- because: book distillation (round 5), pre-approved
- files: shared/lib/cine.py, shared/schemas/scene-axis-bible.schema.json, tests/test_cine.py
- Warnings BEAT-REPEAT, PLANT-MISSING, INTRO, REESTABLISH, REVERSE-SCALE, SINGLES-ONLY, PAN-BETWEEN, EXIT-HOLD, TRIM, NO-HOOK, and RESULT on a CU or ECU whose action is only a result. Optional scene fields `ends_when` and `hook`. The example project's diff is unchanged.

### C-20261109-2 · 2026-11-09 · Diff codes SETUP, GROUP-ORDER, RESULT (books round 5, track 22)
- because: book distillation (round 5), pre-approved
- files: shared/lib/cine.py, shared/schemas/shot-card.schema.json, tests/test_cine.py
- Three warnings. Their fields are optional, and cards without them give the same output as before.

### C-20261109-1 · 2026-11-09 · Crossing the line: legal methods (Arijon)
- because: book distillation (round 5, books/plugin-learnings/round5), pre-approved
- files: references/crossing-the-line.md (new)
- Polar shift, onlooker, diversion, vertical, same-half, vehicle close-up, split turns, converging parties. Book rules, unverified.

### C-20261025-1 · 2026-10-25 · CAST-COUNT warning: more than 5 acting people in one card
- because: user request (spot a take with too many people for one pass); test in ai-docs/research/2026-10-25-layered-character-passes.md
- files: shared/lib/cine.py (PEOPLE_PER_TAKE, counted_people, continuity_diff CAST-COUNT), tests/test_cine.py (test_cast_count), references/shot-checklist.md (CAST-COUNT row)
- The cast plus the numbers written before a people noun in the action or subject ("ten pale creatures", "a dozen archers") above 5 warns, and points to the blockout-plus-refs route and the ask-or-run rule in genvideo crowd-prompting.

### C-20261022-3 · 2026-10-22 · STRAIGHT-IN, HORIZON and DUTCH in the diff; camera angle meanings (books track 4)
- because: books track 4 (Mateu-Mestre, *Framed Ink* 1 and 2; Mascelli, *The Five C's*; Katz, *Shot by Shot*; Block, *The Visual Story*; Brown, *Cinematography*; Gurney), decision 2026-10-22-books-track4; L-008
- files: shared/lib/cine.py (continuity_diff), shared/vocab/camera-angles.md, shared/vocab/thirty-degree-rule.md, references/shot-checklist.md (HARD-SUBJECT fix), evals/evals.json (outcome-2), evals/check_cutin.py
- A cut-in straight down the axis on people off centre warns (4 of 163 real cards); a low angle with a high horizon or the reverse warns, and so do two opposing dutch tilts the same way. The angle vocab says what each angle reads as and where its horizon sits.

### C-20261022-2 · 2026-10-22 · SPACE, KEY-SIDE and ATTENTION in the diff (books track 3)
- because: books track 3 (Block, *The Visual Story*; Brown, *Cinematography*; *FilmCraft: Cinematography*; Phillips on Resolve), decision 2026-10-22-books-track3
- files: shared/lib/cine.py `continuity_diff`
- Warnings for a depth move or wide lens in a flat scene, a deep scene of static frames, a broad key on a single face, and an eye jump across the frame at a calm cut. On 163 real cards KEY-SIDE fired 13 times (8 %); the other two read fields no real card has yet.

### C-20261022-1 · 2026-10-22 · Diff checks end positions, exits and entrances, head turns, the middle person, cut-ins and POV (books track 2)
- because: books track 2 (Katz, *Shot by Shot*; Mascelli, *The Five C's*; Murch, *In the Blink of an Eye*), decision 2026-10-22-books-track2
- files: SKILL.md (Step 2 pointer to vehicles), references/vehicles.md (new), references/ai-continuity.md, references/axis-and-screen-direction.md (cross_reason tokens), references/eyelines.md, references/shot-checklist.md, shared/lib/cine.py (continuity_diff), tests/test_cine.py, evals action-2
- The diff checks each card against the block as it stands after the card before (moved by `position_end`), and adds EXIT-ENTRY, LOOK-TRACK, MIDDLE-SWAP, ESTABLISH, POV and ROLE, plus an AXIS warning for a cross_reason that names no legal method. A `role: protection` card is checked but never becomes the next card's starting state.

### C-20261005-1 · 2026-10-05 · Output ranks the diff's errors above by-eye doubts (S6)
- because: T-20261004-1, L-005
- files: SKILL.md
- The Output section reports as errors only what the diff or a named rule finds, and puts one by-eye doubt last as a question

### C-20261004-1 · 2026-10-04 · Thirty-degree rule shared with cinewright-shots; prop bible and two new diff codes
- because: user request (cinewright S3); first local render's prop drift (cinewright-design L-003)
- files: references/thirty-degree-rule.md (now a copy of shared/vocab), references/shot-checklist.md, SKILL.md, needs.json
- The thirty-degree entry moved to shared vocab so shots and continuity read one source. Step 1 lists `bibles/props.json`. The checklist adds DIALOGUE and HARD-SUBJECT warnings and the PROP warning for a held prop with no description.

### C-20261003-1 · 2026-10-03 · Created as an evergreen unit (cinewright S1)
- because: user request, R-20261003-1
- files: SKILL.md, references/, needs.json, RESEARCH.md, LEARNINGS.md, TESTS.md, evals/evals.json, evergreen.json, MAINTENANCE.md
- Initial version. Tier `slow`, interval 120d. Lessons L-001 to L-004 recorded at creation. First test run is logged in TESTS.md.
