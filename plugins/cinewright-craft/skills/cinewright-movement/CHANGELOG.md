# Changelog: cinewright-movement

Every change to [SKILL.md](SKILL.md) and its companions, newest first, each with the reason. Reasons cite findings in [RESEARCH.md](RESEARCH.md) (`R-`), lessons in [LEARNINGS.md](LEARNINGS.md) (`L-`), and test runs in [TESTS.md](TESTS.md) (`T-`). State in `evergreen.json`. Protocol: [MAINTENANCE.md](MAINTENANCE.md).

Entry shape: `### C-YYYYMMDD-n · date · one-line summary`, then `because:`, `files:`, and a sentence on what changed.

### C-20261222-1 · 2026-12-22 · Previs points to the clay adapter; H3's country limits in fight previs (0.6.42)
- because: R-20261222-1; cinewright-genvideo's reading of the MiniMax H3 licence
- files: references/previs-animation.md, references/fight-previs.md, RESEARCH.md (the unverified note of 2026-11-09 is settled)

### C-20261121-1 · 2026-11-21 · Walk weight, timing ladder, hide contact in the cut (0.6.30)
- because: book harvest round 7 (track 64)
- files: references/weight-and-contact.md
- Blair's back-foot speed read and heavy versus light cues; Thomas and Johnston's inbetween ladder mapped to speed words; cut over a melting contact (McCloud); face changes off the big move.

### C-20261120-1 · 2026-11-20 · cine_fight.py lives in this skill's scripts, no longer in shared/lib
- because: the runtime budget (shared/lib 200 KB red, measured with CRLF on Windows) had 132 bytes left; this skill was the only one shipping the file, as with cine_seam and cine_analyze
- files: scripts/cine_fight.py (edit here now), needs.json; the command is unchanged

### C-20261109-2 · 2026-11-09 · RESEARCH note: blockout as H3 reference video
- because: technique harvest 2026-11 batch 2 (community posts reviewed in a separate harvest workspace), each item single-source and untested here unless stated
- files: RESEARCH R-20261109-1 (untested)

### C-20261109-1 · 2026-11-09 · Walk and talk, action coverage (Katz, Arijon)
- because: book distillation (round 5, books/plugin-learnings/round5), pre-approved
- files: references/walk-and-talk.md, action-coverage.md (new), fight-plan.md (link)
- Walking dialogue and car scenes from Katz *Cinematic Motion*; split blows, depth-stacked action, expand and contract, pauses before the end from Arijon ch. 24. Kept out of fight-plan, which is at its token limit. Book rules, unverified.

### C-20261022-2 · 2026-10-22 · Entry previs-animation
- because: books track 7 (Hess, *Tradigital Blender*); T-20261022-1
- files: references/previs-animation.md (new), references/fight-previs.md (Related), SKILL.md (the battle paragraph), evals/evals.json (action-previs-anim)
- Checks for keyed 3D previs before it becomes a control video: wind-ups, offset limbs, drifting holds, arcs, trailing parts, timing by weight, a rigged body for falls. Written as book craft, untested on video models.

### C-20261022-1 · 2026-10-22 · Mobile staging as the one ONE-ACTION exception (books track 4)
- because: books track 4 (Mateu-Mestre, *Framed Ink* 1 and 2; Mascelli, *The Five C's*; Katz, *Shot by Shot*; Block, *The Visual Story*; Brown, *Cinematography*; Gurney), decision 2026-10-22-books-track4
- files: references/one-phrase-per-shot.md
- On a long-take model a turn to camera or a countermove can replace an OTS-to-close-up cut, with a motive and the exception in `notes` (after Katz).

### C-20261016-5 · 2026-10-16 · Fight cards take timed beats; marks may sit in a beat
- because: L-009 (its proposed change, in part), cinewright-genvideo:L-016
- files: references/fight-plan.md; shared/lib/cine_fight.py (check reads beats)
- The card's new `beats` field carries each hit on its own range; on a card with beats, `cine_fight.py check` reads the beats in place of the action, since a timecoded prompt sends the beats and drops the action.

### C-20261016-4 · 2026-10-16 · Lesson: late in a fight the standing marks overflow a card's 240-character fields; split them, or shorten a plan mark to a substring of itself
- because: L-009
- files: LEARNINGS.md (Active: L-009)
- From the cards for a duel's last phrases.

### C-20261016-3 · 2026-10-16 · Lesson: a prop's mark on the far side of the dropping hand can stand when the source moves the prop after the drop
- because: L-008
- files: LEARNINGS.md (Active: L-008)
- From the cards for a duel's last phrases.

### C-20261016-2 · 2026-10-16 · Lesson: a dropped prop lands where the fighter stood at the drop
- because: L-007
- files: LEARNINGS.md (Active: L-007)
- From the cards for a duel's fourth phrase: read a dropped prop's pause mark against a mid-exchange blocking, and show a dropped blade as a featured prop.

### C-20261016-1 · 2026-10-16 · A lasting wound gets its own ref stage
- because: cinewright-design L-005, field lesson 124
- files: references/wounds-and-healing.md
- The rule that kept every wound in text with the clean sheet now covers one-card marks only; a wound that lasts gets a local-edit sheet listed as a ref stage, which the compiler now sends per card.

### C-20261015-4 · 2026-10-15 · Lessons: a prop's mark picks the throwing hand; singles on a close pair
- because: L-005, L-006; L-004 confirmed again
- files: LEARNINGS.md (Active: L-004 status, L-005, L-006)
- Two lessons from cards for a duel's third phrase: read a thrown prop's mark from the fighter's own side, and keep singles on a close pair near enough to turn 30 degrees.

### C-20261015-3 · 2026-10-15 · Lesson: two blades in hand and two shots per exchange
- because: L-004
- files: LEARNINGS.md (Active: L-004)
- Cards for a duel's second phrase needed a blade per hand and several cards per exchange; the workaround and the proposed schema change are recorded.

### C-20261015-2 · 2026-10-15 · Fight plans: schema, cine_fight.py, entries fight-plan, fight-from-a-book, fight-previs
- because: user request (deeper choreography documents; combat notation, reversal graphs and timeline moments checked; adapt fights from books; 3D for fights), R-20261015-1, L-003
- files: SKILL.md (step 4), references/fight-plan.md, fight-from-a-book.md, fight-previs.md (new), references/fights-and-stunts.md (plan pointer, the double hit, Related), needs.json (cine_fight.py, fight-plan schema), evals/evals.json (action-2)
- A fight longer than one exchange is planned in `fights/<id>.json` before its cards and checked with `cine_fight.py check`, which also holds the cards to it; `sheet` writes the grid and a CSV for a chart of who is ahead. Codes, per-second spreadsheets and coloured graphs were left out (research note).

### C-20261015-1 · 2026-10-15 · Flight mode per character
- because: reviewer note 2026-10-15 (flying characters stepped on the air as if on ground)
- files: references/flying-and-levitation.md, shared vocab failures-motion (`air-steps`)
- Each card names flying or air-walking per character; a flyer's walking steps are a fault with its own code.

### C-20261014-1 · 2026-10-14 · wounds-and-healing and flying-and-levitation entries; fights-and-stunts on contact and blood
- because: user request (impalement, a wound that heals, real fights, flying people), R-20261014-1
- files: references/wounds-and-healing.md (new), references/flying-and-levitation.md (new), references/fights-and-stunts.md (Rules, Pitfalls, sources, Related)
- Contact can be rendered on local models with a pinned still; one fight LoRA at its trained steps; long weapons morph; healing is a two-frame change with the forced-end-frame warning; floating figures are held up by nothing, never by a simile about wires.

### C-20261013-1 · 2026-10-13 · crowd-blockout entry; battle-scenes ranks the ways to make an army wide
- because: user request (battle and crowd scenes from separate generations, Blender offloading), R-20261013-1
- files: references/crowd-blockout.md (new), references/battle-scenes.md (scale rule, core plus extension, takes budget), SKILL.md step on battles
- New entry stages crowds in 3D with polywright's `pw.py crowd`; battle-scenes now lists sound and cutting, a 3D blockout and tiling, cheapest first.

### C-20261004-3 · 2026-10-04 · battle-scenes links the post half
- because: user request (S5)
- files: references/battle-scenes.md
- The scale rule now names cinewright-finish crowd-multiplication, cinewright-sound battle-sound and cinewright-edit cutting-a-battle instead of 'planned in S5'.

### C-20261004-2 · 2026-10-04 · Added battle-scenes (map, sides, phases, scale without a rendered crowd)
- because: user request (Mark, S4 session: a component for designing and shooting large battle scenes and fight scenes)
- files: references/battle-scenes.md, SKILL.md (step 4 and description)
- New entry built on hard-subjects and fights-and-stunts; the compositing half (tiling crowds) is planned for cinewright-finish in S5.

### C-20261004-1 · 2026-10-04 · Created as an evergreen unit (cinewright S3)
- because: user request, R-20261004-1, L-001, L-002
- files: SKILL.md, references/, needs.json, RESEARCH.md, LEARNINGS.md, TESTS.md, evals/evals.json, evergreen.json, MAINTENANCE.md
- Initial version. Tier `slow`, interval 120d. Lessons L-001 to L-002 recorded at creation. First test run is logged in TESTS.md.
