# Changelog: cinewright-script

Every change to [SKILL.md](SKILL.md) and its companions, newest first, each with the reason. Reasons cite findings in [RESEARCH.md](RESEARCH.md) (`R-`), lessons in [LEARNINGS.md](LEARNINGS.md) (`L-`), and test runs in [TESTS.md](TESTS.md) (`T-`). State in `evergreen.json`. Protocol: [MAINTENANCE.md](MAINTENANCE.md).

Entry shape: `### C-20261121-1 · 2026-11-21 · Suspense test, setup-payoff list, five-point finale, horror brief (0.6.30)
- because: book harvest round 7 (track 64)
- files: SKILL.md; references/beat-positions-and-tests.md, horror-brief.md (new)
- Suspense needs care, likely and open (Iglesias 2005 p. 95); climax-solving elements listed with their plant cards; Snyder 2009's five-point finale for 3 min and up with FINALE-NO-NEED, midpoint includes the B character. horror-brief (Nash 2025): monster, house, sin, catalyst has the hero, shrinking house, dread score on cards checked by continuity diff DREAD. By-eye warnings except DREAD.

### C-20261204-1 · 2026-12-04 · narration-writing: explainer-deck rules and per-segment visual menu
- because: technique harvest 2026-12-04, ms-explain-video (no licence: ideas only) and ms-digital-human (MIT), limin112/min-skill
- files: references/narration-writing.md (Rules, two lines)

### C-YYYYMMDD-n · date · one-line summary`, then `because:`, `files:`, and a sentence on what changed.

### C-20261121-2 · 2026-11-21 · emotion-words: six primaries, rung words, blends, muscle clauses, attitude before sync (0.6.31)
- because: book harvest round 7 track 74 (McCloud, Making Comics pp. 82-93; Thomas and Johnston PDF pp. 466-470)
- files: references/emotion-words.md (new)
- Rung word not primary, step one rung to push, muscle clause per primary, named blends, symmetric faces, attitude named before lip sync, eyes change first. Knowledge only.

### C-20261120-1 · 2026-11-20 · Bookend, want and need, beat tests, revise step (Snyder, Iglesias, Brody) (0.6.29)
- because: book harvest 2026-11-20, R-20261120-1, R-20261120-2, R-20261120-3
- files: SKILL.md; references/logline-and-beats.md, scene-turns.md, dialogue-for-generated-voices.md, beat-positions-and-tests.md (new), revision-and-feedback.md (new); examples/three-shot/brief.md
- Brief gains `want:`/`need:` and the bookend pair; Snyder misattributions fixed (logline cap and template are a house rule, midpoint is a false high or low mirrored by all is lost); new step 4 revises before hand-off. beat-positions-and-tests holds runtime fractions (Snyder default, Brody alternative), beat tests, named failures, scene jobs with a seconds budget and a scaled finale. scene-turns: conflict line, Snyder's caution on alternation, leave early. Dialogue: split read, hidden speaker, cut what cannot be said. BOOKEND, WANT-NEED, WANT-CONCRETE are by-eye warnings: no script reads briefs, so no lint was added. Book rules, unverified.

### C-20261119-1 · 2026-11-19 · McKee and Truby scene and line rules (0.6.23)
- because: book distillation round 6 (McKee, Story ch. 12-23; Truby, Anatomy of Story ch. 10)
- files: references/screenplay-format.md, scene-turns.md, logline-and-beats.md, dialogue-for-generated-voices.md, narration-writing.md; shared/lib cine.py
- Short rules merged into existing lines: name the thing and photographable action, mood never replaces a turn, three same-charge scenes, transition hinge, enter late and key line last, crisis held on screen with no cutaway, no late coincidence, inciting incident on screen, silent first, key word last and read aloud, break long speeches with a silent reaction, no "as you know", strip-the-voice-over test. `continuity diff` warns UNPHOTOGRAPHABLE on card action ("as if", "we see", "there is", "seems", "for a long time").

### C-20261113-2 · 2026-11-13 · Clip start and tail, cheat-out (Acting for Film)
- because: book distillation (technique-harvest), R-20261113-2
- files: references/performance-words.md
- Two rules: frame one mid-moment and a live, not frozen, last second; cheat-out with the eyeline held on the partner. Book rules, unverified.

### C-20261113-1 · 2026-11-13 · Narration writing, nonfiction honesty, the train (Documentary Storytelling)
- because: book distillation (technique-harvest), R-20261113-1
- files: references/narration-writing.md (new), nonfiction-honesty.md (new), logline-and-beats.md; SKILL.md
- New entries narration-writing and nonfiction-honesty (the disclosure rule is ours, marked so); logline-and-beats names the train and the point of attack; SKILL.md step 3 points to both. Book rules, unverified.

### C-20261109-3 · 2026-11-09 · Structure and performance rules from Mamet, Proferes, DeKoven and Bordwell (books round 5, track 23)
- because: book distillation (round 5), pre-approved
- files: references/logline-and-beats.md, scene-turns.md, performance-words.md; shared/vocab/performance-verbs.md
- Short rules merged into existing entries: capped objective and `ends_when`, beats below the objective, Thompson's parts, midpoint knowledge flip, rule of three and plants, why-now opening, unfilmable lines; scene chain and dialogue hook, fulcrum and blocks, knowledge range and deadline; need chain, no be/look verbs, playable in silence, activity vs action, restraint card, facts not attitudes; intensity ladders, gaze and blink, eyes-only push-in. Knowledge only, no new checks; prose trimmed to stay under the entry token cap.

### C-20261109-2 · 2026-11-09 · RESULT check for performance text (books round 5, track 22)
- because: book distillation (round 5), pre-approved
- files: references/performance-words.md; shared/lib/cine.py
- `continuity diff` RESULT warns when a `perform` verb or body holds only result words and no task (Weston ch. 1). A warning, never an error.

### C-20261109-1 · 2026-11-09 · Performance words, beats and voice lines from Weston and Rabiger
- because: book notes round5 (books/plugin-learnings, track 21)
- files: references/performance-words.md (new), scene-turns.md, logline-and-beats.md, dialogue-for-generated-voices.md; vocab performance-verbs; card cast[].perform, dialogue[].intent
- New entry: objective, playable verb, task, posture, masks, enters_from; turns as a change of awareness with question and stakes; need paired with a visible task; line intent and subtext.

### C-20261016-1 · 2026-10-16 · Lesson: a card holds 8 s, so a long line is cut at a comma across two shots
- because: L-004
- files: LEARNINGS.md (Active: L-004)
- From a duel's words before a stab: the card schema caps a card at 8 s, so a line past about 17 words is split across two setups instead of sped up or trimmed.

### C-20261007-2 · 2026-10-07 · Point locked voices to cinewright-voice
- because: user request (cinewright-voice created, its C-20261007-1)
- files: references/dialogue-for-generated-voices.md
- The voice-string rule now says a voice that must match across shots gets a locked reference in cinewright-voice.

### C-20261007-1 · 2026-10-07 · Speaker in the shot, pronounce respellings, tone as an adverb
- because: L-003 (owner's review of the library film), the cinewright-genvideo lesson on off-screen speakers
- files: SKILL.md, references/dialogue-for-generated-voices.md, LEARNINGS.md
- Step 2 asks for each speaker in the shot and a `pronounce` respelling for spoken rare names; the reference names the new SPEAKERS, OFFSCREEN, TONE and PRONOUNCE warnings and was tightened to stay in its token budget

### C-20261004-2 · 2026-10-04 · Step 4 runs the diff whenever a line changes (S6)
- because: T-20261004-2, L-002
- files: SKILL.md
- Step 4.2 now runs `continuity diff` whenever a line changes and forbids counting words by hand instead

### C-20261004-1 · 2026-10-04 · Created as an evergreen unit (cinewright S3)
- because: user request, R-20261004-1
- files: SKILL.md, references/, needs.json, RESEARCH.md, LEARNINGS.md, TESTS.md, evals/evals.json, evergreen.json, MAINTENANCE.md
- Initial version. Tier `slow`, interval 120d. First test run is logged in TESTS.md.
