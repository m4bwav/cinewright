# Changelog: cinewright-qc

Every change to [SKILL.md](SKILL.md) and its companions, newest first, each with the reason. Reasons cite findings in [RESEARCH.md](RESEARCH.md) (`R-`), lessons in [LEARNINGS.md](LEARNINGS.md) (`L-`), and test runs in [TESTS.md](TESTS.md) (`T-`). State in `evergreen.json`. Protocol: [MAINTENANCE.md](MAINTENANCE.md).

Entry shape: `### C-YYYYMMDD-n · date · one-line summary`, then `because:`, `files:`, and a sentence on what changed.

### C-20270101-1 · 2027-01-01 · New entry note-source: find where a note's fault comes from before repairing it (0.6.47)
- because: R-20270101-1
- files: references/note-source.md (new), references/qc-loop.md (the line on notes), cinewright-edit's references/assembly-to-delivery.md (pointer)
- One take has the fault: chance, leave the card alone. All takes have it, or it came back: an input holds it, so change that and render again; never repair a returning point the same way twice.

### C-20261222-4 · 2026-12-22 · review-passes: a source that is gone is marked (0.6.42)
- because: a check of every web address in the repository; Frame.io's comment guide no longer answers
- files: references/review-passes.md (sources)

### C-20261222-3 · 2026-12-22 · Failure row on wrong angles names H3's country limits (0.6.42)
- because: cinewright-genvideo's reading of the MiniMax H3 licence (clauses quoted in its RESEARCH.md)
- files: references/failures-framing.md (from shared/vocab)

### C-20261222-2 · 2026-12-22 · Freeze the checklist first; what ready-made scorers can do (0.6.41)
- because: R-20261222-2
- files: references/judge-calibration.md
- The rubric is written from the card before anyone sees the take, now with a measured reason. Judges that see the references beat open reward models, and none orders near ties.

### C-20261222-1 · 2026-12-22 · New entry decision-models; probabilities from Ollama for every token (0.6.41)
- because: R-20261222-1
- files: references/decision-models.md (new), references/vision-judge.md, references/qc-loop.md, SKILL.md (Step 2), evergreen.json (claims)
- The pitfall that only the first token carries a probability is no longer true and is gone. Models that return a probability per claim are described as a judge to try on labelled takes, not as a verdict.

### C-20261213-2 · 2026-12-13 · mix_profile.py: silent and too-short input fail, clean errors, --loo from references (0.6.38)
- because: independent verifier of the earshot-launch-profile harvest: a 0.3 s silent file scored 9 ok, 1 near, 1 miss and dead air read 0.0 on an all-silent file; a missing --profile gave a traceback; a missing mix gave only ffmpeg's error; score --loo demanded --profile. Now silent (integrated at or under -60 LUFS) and under 1 s input get status "silent" or "too short" and exit 1, dead air counts any window under -60 dB, missing files are named, and score --loo REF1 REF2 REF3 measures the references itself.
- files: scripts/mix_profile.py; tests/test_qc_profile.py (6 new tests)

### C-20261213-1 · 2026-12-13 · Step 4: mix_profile.py (profile from your own films, leave-one-out, planted-fault self-test) (0.6.37)
- because: technique harvest earshot-launch-profile (Leonxlnx/earshot, MIT, (c) 2026 Leon Lin; idea only, written fresh, music share left out because it needs a model). qc loud only knew fixed presets. Held-out finished 120 s film against a profile of three other finished films: before no profile score (qc loud web FAIL at -16.7 LUFS), after 10 ok, 1 near (high band 7.3 dB darker), 1 miss (7.9 s fade tail); selftest caught 7 of 7 planted faults. harvestwright: earshot-launch-profile https://github.com/Leonxlnx/earshot/blob/main/eval/launch/RESULTS.md tier - 2026-12-13
- files: scripts/mix_profile.py (new, skill-own: shared/lib is at its runtime budget), SKILL.md Step 4, tests/test_qc_profile.py

### C-20261204-1 · 2026-12-04 · words.py: listen-back of native-voice takes through voicewright
- because: technique harvest 2026-12-04, ms-digital-human (limin112/min-skill digital-human-koubo, MIT, Berryxia and andyhuo520): under 85 % word accuracy re-renders; voicewright's default cap 0.15 matches. Written fresh.
- files: scripts/words.py (new, skill-own; shared/lib is at its runtime budget, so not a `qc measure --words` flag), SKILL.md (Step 3 line). Tests: TestRemakeRules.test_words_skips_without_voicewright, TestRemakeFit.test_words_reads_voicewright_json.

### C-20261203-2 · 2026-12-03 · Step 1: qc measure --format motion (stillness gate)
- because: technique harvest of cinetic (MIT, https://github.com/Leonxlnx/cinetic); on a stop-start test clip the frozen rule passed (longest still 1.00s) while the still-share rule failed it (61.3 %, 4 dead holds); held-out real take passes both (0.3 %). harvestwright: cinetic https://github.com/Leonxlnx/cinetic tier A 2026-12-03
- files: SKILL.md Step 1 item 3, shared/lib/cine.py (MEASURE_STILL_SHARE, MEASURE_STILL_RUN_S), tests/test_cine.py

### C-20261203-1 · 2026-12-03 · Step 1: loop seam against the median step (pixelwright loopcheck)
- because: technique harvest sg-loop-repair of aldegad/sprite-gen (Apache-2.0); on its demo GIFs a seam rule measured against the largest inner step passed two clips whose seams were 3.76x and 2.10x the median step; pixelwright 0.41.0 ships the check
- files: SKILL.md Step 1 (new item 5)

### C-20261121-1 · 2026-11-21 · look pass: face reads the emotion word (0.6.31)
- because: book harvest round 7 track 74 (McCloud, Making Comics pp. 86, 93; Thomas and Johnston PDF p. 470)
- files: references/look-pass.md (one question: `smile-without-eyes`, `face-only-mouth`, `asymmetric-face-no-cause`)

### C-20261120-3 · 2026-11-20 · qc judge --windows N (always and eventually operators)
- because: FVScore, arXiv 2611.22673 (temporal operators 0.550 against 0.183 without; 4x denser frames 0.277). Written fresh from the paper's description; the paper ships no code
- files: shared/lib/cine.py (`qc judge --windows 1-3`, `judge_over`, `judge_combine`, `qc agree` groups by window count), references/vision-judge (one rule, PhyRubric physics number), tests test_judge_windows
- Default stays 1 until a GPU judge run shows kappa no worse (L-009)

### C-20261120-2 · 2026-11-20 · Rubric items count and order; codes extra-person and beat-order
- because: PhyRubric, arXiv 2611.13576 (25 % of takes never showed the event; permanence and count failures 20.4 %, the second-largest type). Idea only: the repository has no licence
- files: shared/lib/cine.py RUBRIC (`count` for every card with a cast, `order` when the action or beats split into 2+ clauses), shared/vocab/failures-composite.md, SKILL.md Step 2 list, tests test_rubric_count_and_order

### C-20261120-1 · 2026-11-20 · Track cost per kept shot at picture lock
- because: technique harvest of an r/aivideomaking thread on daily AI video cost (technique-harvest/ai-docs/notes/2026-11-20-reddit-aivideomaking-cost-thread.md)
- files: SKILL.md
- Practitioner reports, unverified by a local test.

### C-20261119-3 · 2026-11-19 · Williams lip and impact codes, McKee look item (0.6.23)
- because: book distillation round 6 (Williams, Animator's Survival Kit pp. 86, 294, 309; McKee, Story ch. 14)
- files: vocab failures-motion (bilabial-miss, impact-sync; rows tightened to stay under the entry budget), references/look-pass.md (pretty-no-turn, no-turn-blink, both warn)

### C-20261119-1 · 2026-11-19 · qc seam: join and framing checks for chained segments (0.6.22)
- because: R-20261119-1
- files: scripts/cine_seam.py (new, not a shared/lib copy: the runtime budget has under 5 KB left), SKILL.md Step 1 (one item), evals action-3, tests TestSeam
- `python scripts/cine_seam.py A B [...] | film --at/--every [--json]`: spike, colour step, settle, scale at +1 s (warn above 5% and 1.5x the rate before), segment drift; exit 1 on a FAIL. SKILL.md: run it on continued segments, rank competing takes by the join first, colour-match only at 3 dE or more.

### C-20261119-2 · 2026-11-19 · locked scene state reaches the rubric (sc40 S22)
- because: technique-harvest sc40 S22 (script-supervisor log)
- files: shared/lib/cine.py (rubric check `locked`), shared/vocab/failures-composite.md (`locked-drift`, the smallest failures table)

### C-20261117-1 · 2026-11-17 · hold take state (The Godfather Journal)
- because: book distillation (technique-harvest round 20), R-20261117-1
- files: shared/lib/cine.py (takes log choices), references/qc-loop.md (one rule)
- Take log verdict `hold` for a non-keeper with a usable part; qc-loop rule. Book rule, unverified.

### C-20261114-1 · 2026-11-14 · readable-device failure code (Sculpting in Time)
- because: book distillation (technique-harvest), R-20261114-1
- files: references/failures-framing.md (from shared/vocab)
- New code for obvious peak slow motion, theme props and uncaused look-backs; fix by softening or an in-world cause. Book rule, unverified.

### C-20261113-1 · 2026-11-13 · Failure codes shadow-mismatch, toy-scale, clipped-fire, visible-rig (Filming the Fantastic)
- because: book distillation (Filming the Fantastic: A Guide to Visual Effects Cinematography (Mark Sawicki, 2nd ed.)), R-20261113-1
- files: shared vocab failures-composite (new), needs.json of qc and genvideo
- Four codes with cheapest fixes routed to finish and camera. Book rule, unverified; no script check.

### C-20261109-2 · 2026-11-09 · take-selection: relative sharpness and IV Studio ranking weights
- because: technique harvest 2026-11 batch 2 (community posts reviewed in a separate harvest workspace), each item single-source and untested here unless stated
- files: references/take-selection.md; vocab failures-motion `dialogue-wrong` cause. A cine.py qc rank is deferred (shared/lib size budget 193/200 KB)

### C-20261101-1 · 2026-11-01 · Alignment and fidelity asked apart; judge frames at beat times
- because: user request (book learnings, Foster, *Generative Deep Learning* 2e, ch. 13)
- files: references/take-selection.md (Rules, Pitfalls)
- Pairwise review asks card match and realism as separate questions with a pick per axis; frames for a VLM judge come from beat times, not even spacing.

### C-20261110-1 · 2026-11-10 · failures-framing: re-camera a kept take (CrossView-Warp, az <= 30, 8 steps)
- because: technique harvest GPU test 2026-11-10 (CrossView-Warp on MiniMax H3 REF2VA: az 20 measured 19/19/12 deg with the face held; az 40 short; 4-step turbo copied the source)
- files: vocab failures-framing Rules (one line)

### C-20261109-1 · 2026-11-09 · Vocab failures-picture gains `face-mush`
- because: technique harvest 2026-11 (community posts reviewed in a separate harvest workspace), each item single-source and untested here
- files: references/failures-picture.md (copy of shared/vocab)

### C-20261022-4 · 2026-10-22 · Framing failure codes and a framing rubric row (books track 4)
- because: books track 4 (Mateu-Mestre, *Framed Ink* 1 and 2; Mascelli, *The Five C's*; Katz, *Shot by Shot*; Block, *The Visual Story*; Brown, *Cinematography*; Gurney), decision 2026-10-22-books-track4; L-008
- files: shared/vocab/failures-framing.md (new), needs.json; shared/lib/cine.py (RUBRIC `framing`)
- Eight codes (`edge-tangent`, `bg-tangent`, `focal-competitor`, `horizon-split`, `horizon-head`, `floating-feet`, `flat-depth`, `ots-wrong`) and one sheet question for edges, heads and feet. A measured eye trace was left out of the runtime (L-008).

### C-20261022-3 · 2026-10-22 · Look pass and nine light and structure codes (books track 3)
- because: books track 3 (Block, *The Visual Story*; Brown, *Cinematography*; *FilmCraft: Cinematography*; Phillips on Resolve), decision 2026-10-22-books-track3; L-007
- files: SKILL.md (Step 2), references/look-pass.md (new), references/review-passes.md; shared vocab failures-picture (`flat-light`, `source-mismatch`, `atmos-unlit`, `tone-hides-subject`, `space-break`, `attention-jump`) and failures-motion (`move-no-settle`, `pan-strobe`); shared/lib/cine.py RUBRIC rows `space` and `attention`, identity `na` under `light.tone: hide`
- Reviewers judge light and visual structure in one pass with its own codes; settle and pan speed stay by eye because the measures failed on real takes.

### C-20261022-2 · 2026-10-22 · Rank blind to cost, a decisive-frame board, notes as symptoms (books track 2)
- because: books track 2 (Katz, *Shot by Shot*; Mascelli, *The Five C's*; Murch, *In the Blink of an Eye*), decision 2026-10-22-books-track2
- files: references/take-selection.md, references/review-passes.md, references/qc-loop.md, shared vocab failures-motion (`insert-too-fast`)
- Takes are ranked without reroll counts in view; one frame per kept take goes on a board in cut order to catch drift between shots that are not adjacent; a note on the whole cut is traced upstream before a re-render.

### C-20261022-1 · 2026-10-22 · Flicker measure; random sides for reviews; rejected takes in the label queue; drift inside a take
- because: user request (book-learnings track 1: Huyen, *AI Engineering*; Enochs, *Video Generation with AI*); L-006
- files: shared/lib/cine.py (`frame_motion(clip, diff)`, `measure_take` flicker per shot, MEASURE_FLICKER, MEASURE_FLICKER_RATE; `scene_cuts` and `frame_motion` through `run_tool` to stay inside the runtime budget), shared vocab failures-motion (`flicker`, `lip-lag`, two Rules lines), SKILL.md (Step 1, flicker warns), references/take-selection.md (random sides, a side-bias Verify line), references/judge-calibration.md (gate-rejected takes in the label queue), references/identity-score.md (a face against its own first face), tests/test_cine.py (a flickering clip warns, a clean one does not)
- `qc measure` reports flicker a second per shot and warns past the threshold; reviewers see two takes in random order with the sides recorded; every film's label queue carries a few takes the gates removed; identity checks a face against itself across the take.

### C-20261015-2 · 2026-10-15 · Judge grid's black last tile fixed; the rubric checks the faced wall
- because: L-004, L-005
- files: shared/lib/cine.py (`judge_grid`; RUBRIC row `set`, filled from `camera.faces`), shared vocab failures-picture (`set-drift`), tests/test_cine.py, LEARNINGS.md
- The judge's 2x2 grid now holds four frames of a one-card clip; a card that faces a wall gets a `set` item from that wall's string, with the new code `set-drift`.

### C-20261015-1 · 2026-10-15 · Critic research: review passes, a vision judge, calibration, take selection
- because: R-20261015-1 (five research tracks and a 600-claim field test), user request
- files: SKILL.md (Steps 1-2), references/review-passes.md, references/vision-judge.md, references/judge-calibration.md, references/take-selection.md, references/qc-loop.md (note), shared/lib/cine.py (`qc judge`, `qc agree`, standing claims from `qc/standing.json` in `qc rubric`), shared vocab failures-motion (`air-steps`)
- A local vision model gives a second opinion per rubric item without seeing the card text, in both claim orders; the agent's verdict decides; the judge is scored against the agent with kappa and Wilson bounds; competing takes are ranked pairwise.

### C-20261009-1 · 2026-10-09 · Identity score entry
- because: user request (2026-10-09: add the gaps AI film makers fill, face-similarity scoring among them); field test against a reviewer's verdicts on two films
- files: SKILL.md (Step 2, one line before the rubric read), references/identity-score.md (new)
- How to score faces and props against the bible's refs, the verdicts, tuned thresholds, and where it cannot be trusted (faces under about 60 px).

### C-20261007-1 · 2026-10-07 · Step 1: qc measure, machine checks of a take
- because: user request (improve how a run and a shot are judged); field test on a 60 s four-section comedy and 24 reviewed takes of an eight-section film
- files: SKILL.md (Step 1 item 3), shared/lib/cine.py (qc measure)
- Planned cuts are matched 1.0 s early to 0.6 s late, because the model put stamped cuts 0.1-0.8 s early in 24 reviewed takes; a cut within 2 s outside that window is reported early or late (a long line holds a shot); still pictures and silence on static-camera cards that ask for them warn instead of failing.

### C-20261005-1 · 2026-10-05 · Step 1: rubric without a clip, never by hand (S6)
- because: T-20261004-1, L-003
- files: SKILL.md
- Step 1 says `--clip` is left out before the first take and that the checklist is never written by hand

### C-20261004-3 · 2026-10-04 · Description tuned (S6)
- because: T-20261004-1
- files: SKILL.md
- Description trimmed by 42 characters (take logs and last frames left the list) to make room for the S6 trigger fixes in other skills; the body still covers both

### C-20261004-2 · 2026-10-04 · Loudness presets and the loudness-targets vocab
- because: user request (S5) and the S5 loudness re-check recorded in cinewright-sound RESEARCH.md
- files: SKILL.md, references/qc-loop.md, needs.json, references/loudness-targets.md (copy), shared/lib/cine.py
- `qc loud --preset web|ebu-r128|atsc-a85|netflix|music-streaming`; the default moved from -16 ± 1 LUFS, -1 dBTP to the web preset (-18 ± 2, -2 dBTP) after the S5 re-check found the brief's R128 tolerance wrong and EBU's streaming range in R128 s2.

### C-20261004-1 · 2026-10-04 · Prop rubric item shows the prop's description
- because: first local render: 1A failed prop-drift (a cardboard box for a tin one) with nothing on the rubric to say what tin looks like
- files: scripts/cine.py (copy), scripts/schemas/prop-bible.schema.json (copy), needs.json
- `qc rubric` writes the props check as `holds the <name> (<description>)` when the prop bible describes it.

### C-20261003-2 · 2026-10-03 · Lessons from the first real render
- because: L-001, L-002
- files: SKILL.md (Step 1, Step 3), references/qc-loop.md, shared/lib/cine.py (qc spec takes a generation label)
- Multi-shot generations are measured whole and changed one thing at a time; identity is read on a full frame per shot.

### C-20261003-1 · 2026-10-03 · Created as an evergreen unit (cinewright S2)
- because: user request, R-20261003-1
- files: SKILL.md, references/qc-loop.md, needs.json, SETUP.md, RESEARCH.md, LEARNINGS.md, TESTS.md, evals/evals.json, evergreen.json, MAINTENANCE.md
- Initial version. Tier `moderate`, interval 30d. Commands `qc sheet|spec|loud|rubric` and `takes log|lastframe` in the shared runtime; failure codes shared with cinewright-genvideo.
