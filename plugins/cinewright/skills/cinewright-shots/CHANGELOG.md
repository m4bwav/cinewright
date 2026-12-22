# Changelog: cinewright-shots

Every change to [SKILL.md](SKILL.md) and its companions, newest first, each with the reason. Reasons cite findings in [RESEARCH.md](RESEARCH.md) (`R-`), lessons in [LEARNINGS.md](LEARNINGS.md) (`L-`), and test runs in [TESTS.md](TESTS.md) (`T-`). State in `evergreen.json`. Protocol: [MAINTENANCE.md](MAINTENANCE.md).

Entry shape: `### C-YYYYMMDD-n · date · one-line summary`, then `because:`, `files:`, and a sentence on what changed.

### C-20261222-1 · 2026-12-22 · Shot list: longest generation per model brought up to date (0.6.42)
- because: R-20261222-1
- files: references/shot-list-order.md, RESEARCH.md (Current understanding)
- A generation may be 30 to 60 s long now, so a scene can fit into one. The entry adds when not to fill it.
- One source of the entry was a Wikipedia page that does not exist ("Shot list"). The scene number plus letter now cites the article Clapperboard, which describes it.

### C-20261128-1 · 2026-11-28 · held-stills: nothing mid-motion in held stills; chains change place by widening or a centred opening (0.6.32)
- because: harvest kevintngo-zoom1 (an endless painted zoom; ideas only, no licence)
- files: references/held-stills.md (new, from shared/vocab), needs.json
- Held, zoomed or looped stills show nothing mid-motion; a chain of stills widens or steps back through a centred opening about three fifths wide. Video prompts keep mid-action verbs. <!-- harvestwright: kevintngo-zoom1 https://github.com/kevintngo/zoom1 tier - 2026-11-28 -->

### C-20261121-1 · 2026-11-21 · Card field transition_in and TRANSITION check (0.6.30)
- because: book harvest round 7 (track 64)
- files: references/shot-list-order.md; shared/schemas/shot-card.schema.json; shared/lib/cine.py
- McCloud's six transitions as an optional card field; continuity diff TRANSITION warns when one type passes 80% of five or more cuts. Test: test_dread_build_and_transition_mix.

### C-20261114-1 · 2026-11-14 · No theme staging, odd practical action, caused look-backs (Sculpting in Time)
- because: book distillation (technique-harvest), R-20261114-1
- files: references/plain-action-staging.md (new; blocking.md was at its token budget)
- New entry; it also carries the script action-line rule, left out of performance-words for its token budget. Book rules, unverified.

### C-20261111-1 · 2026-11-11 · ref_type on shot cards and the still-to-previs ladder
- because: technique harvest 2026-11-11 (post 1ul9iei, one maker, untested)
- files: shared/schemas/shot-card.schema.json (`ref_type`: still, board, previs), references/coverage-plan.md (one rule)

### C-20261109-2 · 2026-11-09 · SETUP and GROUP-ORDER checks (books round 5, track 22)
- because: book distillation (round 5), pre-approved
- files: references/dialogue-triangle.md, references/group-order.md; shared/lib/cine.py, shared/schemas/shot-card.schema.json
- Card fields `setup`, `screen_order`, `pivot`. `continuity diff` SETUP warns on setups from different triangles cut together and on a scene with no master setup; GROUP-ORDER warns on an order change that keeps neither the centre nor an end person and names no pivot (Arijon ch. 4-6).

### C-20261109-1 · 2026-11-09 · Dialogue triangle, group order, attention staging, coverage plan, staging moves (books round 5)
- because: book distillation (round 5, books/plugin-learnings/round5), pre-approved
- files: references/dialogue-triangle.md, group-order.md, attention-staging.md, coverage-plan.md, staging-moves.md (new), frame-tension.md
- Five new entries from Arijon, Bordwell, Katz (*Cinematic Motion*) and Rabiger: triangle setups and size pairs, legal group order changes and zones, steering attention inside one held shot, planning coverage by weight with rests and fallbacks, and reasons for moves. frame-tension gets aperture, intermittent visibility, withheld reaction, recessional and planimetric staging. Book rules, unverified on video models; checks come in a later track.

### C-20261101-1 · 2026-11-01 · Scene setups for fights, chases, cars and arguments (MS1)
- because: book distillation (Kenworthy, *Master Shots* Vol. 1, 2009), pre-approved
- files: references/scene-setups.md (new), references/blocking.md, SKILL.md
- A new entry gives book card recipes for fights, chases, car scenes and arguments; blocking gets circling, half-circle crossings and the look back on the camera side. All marked book rule, unverified.

### C-20261031-1 · 2026-10-31 · Cut lines, glances, power by position, pushes on the secret holder (books round C)
- because: books round C (Kenworthy, *Master Shots* 1-3; Bowen, *Grammar of the Shot*; notes in Ai/books/plugin-learnings/cinema-c-kenworthy-grammar.md section 3)
- files: references/framing.md, references/blocking.md, references/coverage.md, shared/vocab/camera-angles.md, camera-moves.md
- Framing gets cut lines by size, eye height in reverse pairs, both eyes at MCU, OTS shape and power by position; blocking gets glances and tasks instead of stares, crossings when power changes and threshold talk; coverage gets the push on the secret holder, the late establishing wide and one camera support per scene. All marked book rule, unverified.

### C-20261022-3 · 2026-10-22 · Frame tension, three-quarter view, horizon and OTS rear view (books track 4)
- because: books track 4 (Mateu-Mestre, *Framed Ink* 1 and 2; Mascelli, *The Five C's*; Katz, *Shot by Shot*; Block, *The Visual Story*; Brown, *Cinematography*; Gurney), decision 2026-10-22-books-track4; L-001
- files: references/frame-tension.md (new), references/framing.md, references/coverage.md, references/shot-list-order.md, shared/vocab/camera-angles.md, camera-moves.md, thirty-degree-rule.md; schema `camera.horizon`, `camera.dutch`, `cast[].view`; evals/evals.json (outcome-3), evals/check_ots.py
- Cards can set how the camera sees each person (`view`, three-quarter by default in `cards new`), the horizon third and the dutch side; framing gets three-quarter, edge and joint rules, and a new entry covers compression, lines of tension, horizon mood, open and closed framing and crowd flow.

### C-20261022-2 · 2026-10-22 · Space types, line and attention cells (books track 3)
- because: books track 3 (Block, *The Visual Story*; Brown, *Cinematography*; *FilmCraft: Cinematography*; Phillips on Resolve), decision 2026-10-22-books-track3
- files: SKILL.md (Steps 1 and 3), references/space-types.md (new), evals/evals.json (outcome-2), evals/check_flat.py; shared/lib/cine.py (`SPACE_WORDS`, SPACE warnings, `line` and `attention` compile words)
- Each scene gets a type of space that compiles into every card and that the diff checks against moves and lenses; cards can carry their dominant line and where the eye is.

### C-20261022-1 · 2026-10-22 · Point of view and role per card, group staging, entries and end positions (books track 2)
- because: books track 2 (Katz, *Shot by Shot*; Mascelli, *The Five C's*; Murch, *In the Blink of an Eye*), decision 2026-10-22-books-track2
- files: SKILL.md (Step 3 item 5), references/point-of-view.md (new), references/group-staging.md (new), references/coverage.md, references/shot-list-order.md, references/blocking.md, shared schema shot-card (`pov`, `role`, `protects`, `cast[].position_end`, `enters`, `exits`), evals action-2
- Cards say whose scene they serve and what job they do in the edit; group scenes name an I, A or L shape and keep the middle person on one side; coverage adds size as emotional distance, varied patterns and a protection plan; shot-list-order adds question-and-answer beats and re-establish triggers; blocking records moves in the shot with `position_end` and exits and entrances.

### C-20261005-1 · 2026-10-05 · L-001 retired: the rerun did not move its case (S6)
- because: T-20261005-1, L-001
- files: LEARNINGS.md, LEARNINGS-ARCHIVE.md
- L-001 moved to the archive; the description is unchanged

### C-20261004-2 · 2026-10-04 · Description tuned (S6)
- because: T-20261004-2, L-001
- files: SKILL.md
- Description tuned for triggering: the Use clause says "asking what coverage a scene needs"

### C-20261004-1 · 2026-10-04 · Created as an evergreen unit (cinewright S3)
- because: user request, R-20261004-1
- files: SKILL.md, references/, needs.json, RESEARCH.md, LEARNINGS.md, TESTS.md, evals/evals.json, evergreen.json, MAINTENANCE.md
- Initial version. Tier `slow`, interval 120d. First test run is logged in TESTS.md.
