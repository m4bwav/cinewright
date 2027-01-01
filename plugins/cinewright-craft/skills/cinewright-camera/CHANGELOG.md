# Changelog: cinewright-camera

Every change to [SKILL.md](SKILL.md) and its companions, newest first, each with the reason. Reasons cite findings in [RESEARCH.md](RESEARCH.md) (`R-`), lessons in [LEARNINGS.md](LEARNINGS.md) (`L-`), and test runs in [TESTS.md](TESTS.md) (`T-`). State in `evergreen.json`. Protocol: [MAINTENANCE.md](MAINTENANCE.md).

Entry shape: `### C-YYYYMMDD-n · date · one-line summary`, then `because:`, `files:`, and a sentence on what changed.

### C-20270101-1 · 2027-01-01 · A second meant straight-in cut (0.6.46)
- because: R-20270101-1
- files: references/move-grammar.md
- The punch-in rule names the one style that steps along the axis in runs.

### C-20261222-1 · 2026-12-22 · camera-moves: one source replaced (0.6.42)
- because: a check of every web address in the repository; Wikipedia has no page "Camera movement"
- files: references/camera-moves.md (from shared/vocab; also in analyze, genvideo, qc and shots)
- The article Cinematic techniques describes the same moves. The rules did not change.

### C-20261128-1 · 2026-11-28 · held-stills: nothing mid-motion in held stills; chains change place by widening or a centred opening (0.6.32)
- because: harvest kevintngo-zoom1 (an endless painted zoom; ideas only, no licence)
- files: references/held-stills.md (new, from shared/vocab), needs.json
- Held, zoomed or looped stills show nothing mid-motion; a chain of stills widens or steps back through a centred opening about three fifths wide. Video prompts keep mid-action verbs. <!-- harvestwright: kevintngo-zoom1 https://github.com/kevintngo/zoom1 tier - 2026-11-28 -->

### C-20261117-1 · 2026-11-17 · Low-key practical recipe (In Praise of Shadows)
- because: book distillation (technique-harvest round 20), R-20261117-1
- files: references/light-sources.md (one rule)
- One or two weak warm practicals with flicker, paper diffusion, gold or lacquer catching light in places. Book rule, unverified.

### C-20261114-2 · 2026-11-14 · Filtration looks (American Cinematographer Manual)
- because: book distillation (technique-harvest round 13), R-20261114-2
- files: references/filtration.md (new), SKILL.md (Step 3 pointer)
- Filter looks as visible traits, mist vs fog vs double fog, one grade per scene with neighbours matched, eyes sharp, no cancelling stacks, partial polarizing. Book rules, unverified.

### C-20261114-1 · 2026-11-14 · Barely noticeable slow motion (Sculpting in Time)
- because: book distillation (technique-harvest), R-20261114-1
- files: references/frame-rate-and-shutter.md
- Slow motion kept slight; obvious peak slow motion is qc readable-device. Book rule, unverified.

### C-20261113-2 · 2026-11-13 · Full-size read cues for huge things (Filming the Fantastic)
- because: book distillation (Filming the Fantastic: A Guide to Visual Effects Cinematography (Mark Sawicki, 2nd ed.)), R-20261113-1
- files: references/frame-rate-and-shutter.md
- One line: slow motion by the square root of scale, deep focus, wear at the right grain size; else it reads as a toy. Book rule, unverified on our models.

### C-20261113-1 · 2026-11-13 · Test plate under each source colour
- because: Bellantoni 2005, a cinematographer's practice quoted in the book; book rule, unverified here
- files: references/color-temperature.md (Pitfalls)
- A colour word is the colour under white light; test a two-light location once per source before locking colours.

### C-20261109-1 · 2026-11-09 · Move purposes (Katz, Cinematic Motion)
- because: book distillation (round 5, books/plugin-learnings/round5), pre-approved
- files: references/move-purposes.md (new)
- Every camera move names its job (emphasise, pick one, transfer, connect); countering, retracking, the pan, hiding a reframe. Book rules, unverified.

### C-20261101-2 · 2026-11-01 · Exposure as a colour choice (Color & Light)
- because: book distillation (Pickard, *Artists' Master Series: Color & Light*, 3dtotal, 2021), pre-approved
- files: references/exposure.md
- Clipped lights bleach hues, crushed darks merge them; keep hue separation and pick which end carries the shot. Marked book rule, unverified.

### C-20261101-1 · 2026-11-01 · Camera changes on stops, dominance picks the move, faked contact by lens (MS1)
- because: book distillation (Kenworthy, *Master Shots* Vol. 1, 2009), pre-approved
- files: shared/vocab/camera-moves.md (copied to references/camera-moves.md), references/move-grammar.md, references/lens-choice.md
- Camera changes height only when movers stop and can take a blow; confrontation moves follow dominance; long lens fakes contact and gain without gain. All marked book rule, unverified.

### C-20261031-1 · 2026-10-31 · Who drives the camera, lens in motion, split heights, eye light (books round C)
- because: books round C (Kenworthy, *Master Shots* 1-3; Bowen, *Grammar of the Shot*; notes in Ai/books/plugin-learnings/cinema-c-kenworthy-grammar.md section 3)
- files: shared/vocab/camera-moves.md, shared/vocab/camera-angles.md, references/lens-choice.md, references/lighting-setups.md
- The actor's start and stop set the camera's, a pinned eye during moves, hidden fast moves; long and short lenses in motion, chases and rack focus in place of a cut; split camera heights for imbalance; catch light and light height. All marked book rule, unverified.

### C-20261022-2 · 2026-10-22 · Move grammar, arc, push-in and dolly-zoom; lens and focus rules (books track 4)
- because: books track 4 (Mateu-Mestre, *Framed Ink* 1 and 2; Mascelli, *The Five C's*; Katz, *Shot by Shot*; Block, *The Visual Story*; Brown, *Cinematography*; Gurney), decision 2026-10-22-books-track4
- files: references/move-grammar.md (new), references/lens-choice.md, references/depth-of-field.md, shared/vocab/camera-moves.md, needs.json (camera-angles); shared/lib/cine.py (MOVE_WORDS, MOVE_SENTENCES, SPACE_3D); evals/evals.json (outcome-3), evals/check_arc.py
- Three move tokens (`push-in`, `arc-left`/`arc-right`, `dolly-zoom`), 2D against 3D moves, dolly against zoom and the punch-in at the turn; wide-and-close, running toward a long or wide lens, long lenses through doorways; who gets focus in a two-shot and when a rack lands.

### C-20261022-1 · 2026-10-22 · Upstage key, back-cross, light sources, atmosphere (books track 3)
- because: books track 3 (Block, *The Visual Story*; Brown, *Cinematography*; *FilmCraft: Cinematography*; Phillips on Resolve), decision 2026-10-22-books-track3; L-005
- files: SKILL.md (Step 3), references/lighting-setups.md, references/light-sources.md (new), evals/evals.json (outcome-2), evals/check_lamp.py; shared schema shot card (`light.tone`, `light.atmosphere`); shared/lib/cine.py (KEY-SIDE warning, far-side, backlit and firelight words)
- The key comes from the side the face turns to and the diff warns on a broad key; practicals are carried onto the face; airborne matter is a field compiled as backlit.

### C-20261016-2 · 2026-10-16 · Lesson: an overhead on a fighter pinned under another sees only the top one's back; shoot the pinned face from the floor in profile
- because: L-004
- files: LEARNINGS.md (Active: L-004)
- From the cards for a duel's last phrases.

### C-20261016-1 · 2026-10-16 · Lesson: lay a lying figure across an overhead frame
- because: L-003
- files: LEARNINGS.md (Active: L-003)
- From a duel's overhead close-up: point an overhead's frame top square to a lying body and keep the pair's screen order, instead of along the body, which turns the face upside down.

### C-20261005-1 · 2026-10-05 · "lighting a shot", not "a scene" (S6)
- because: T-20261004-2, L-002
- files: SKILL.md
- After C-20261004-2, "lighting a scene" drew the three.js lights decoy (decoy-3, Sonnet 1 of 3); "a shot" keeps the film sense

### C-20261004-2 · 2026-10-04 · Description tuned (S6)
- because: T-20261004-2, L-002
- files: SKILL.md
- Description tuned for triggering: the Use clause says "when lighting a scene" and ends "period looks: cinewright-history"

### C-20261004-1 · 2026-10-04 · Created as an evergreen unit (cinewright S4)
- because: user request, R-20261004-1, L-001
- files: SKILL.md, references/, needs.json, shared/vocab (aspect-ratios, lens-terms, lighting-terms), RESEARCH.md, LEARNINGS.md, TESTS.md, evals/evals.json, evergreen.json, MAINTENANCE.md
- Initial version. Tier `slow`, interval 120d. Lesson L-001 recorded at creation. First test run is logged in TESTS.md.
