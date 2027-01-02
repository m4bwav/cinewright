# Research: cinewright-qc

Findings that back [SKILL.md](SKILL.md). What it needs installed (ffmpeg): [SETUP.md](SETUP.md). Changes they caused are logged in [CHANGELOG.md](CHANGELOG.md); procedural lessons live in [LEARNINGS.md](LEARNINGS.md); test runs and their evidence in [TESTS.md](TESTS.md); schedule and state in `evergreen.json`. Protocol: [MAINTENANCE.md](MAINTENANCE.md).

Topic: Quality control of AI-generated video takes against shot cards. Tier `moderate`. Last refresh 2026-12-22; next due in `evergreen.json`.

## Current understanding

- Settled (practice): a take is judged against what the card and bibles asked for, item by item, like a script supervisor's notes; the repair cost ladder orders fixes cheapest first (router entry `pipeline`).
- Settled (tooling): ffmpeg's `tile` filter gives a contact sheet in one call; `ebur128=peak=true` reports integrated loudness, range and true peak; `-sseof` grabs the last frame. All three are in every full ffmpeg build. The ebur128 summary still has the form `qc loud` reads (ffmpeg 9.0.1, run 2026-12-22).
- Moving (testing): automatic video scorers (VBench-2.0, VideoScore2 and successors) rate model quality over many clips; none checks one take against a shot card, so the rubric stays agent- or human-judged. In December 2026 multimodal judges that see the references passed all 15 open scorers, and still could not order the closest models (R-20261222-2).
- Moving (2026-12): decision models answer a list of claims about frames or a clip with a probability each, hosted (Gemini Decision 2) or local (about ten in Ollama read stills, 2 to 35 billion parameters). Not tried on our labels.
- Moving (2026-10-15): a local vision model is a usable second opinion per rubric item when it never sees the card text and describes first; a yes given in both claim orders was right 228 of 231 times on 368 labelled claims, a no in both only 54 of 95 (R-20261015-1, entry vision-judge).
- One data point (2026-10-03, LEARNINGS L-002): a contact sheet at 300 px caught positions, eyelines and actions, but missed a scar on the wrong side; full frames caught it.

## Open questions

- Should the sheet carry timestamps per frame (drawtext needs a font path, which differs per OS)?
- Does a decision model (`clef-flash` or `d3:9b` first, then `pplx-decider` and `gemini-decision-2`) reach the describe-first judge's 83% on the labelled claims? The risk is known: claims asked without a description scored 69 to 82%.
- Do the agreement figures for gemma4:26b still hold? Ollama changed how it feeds images to Gemma 4 in 0.40.12 and 0.40.20. Owed: one run over the labelled claims on a GPU, with log probabilities on and off. Put two newer readers beside it: Qwen 4 35B-A3B (37 GB) and Molmo 3 (4B and 8B, strong on depth and camera angle; in Ollama on a Mac only for now), both Apache-2.0.
- Delivery loudness targets per platform: re-verified 2026-10-04 (cinewright-sound); copied here as shared vocab `loudness-targets`, one preset each in `qc loud --preset`.

## Search plan

Four tracks; every refresh runs at least one query on each, scoped to the time since the last refresh.

Subject:

- `AI video quality evaluation identity consistency benchmark <year>`
- `VBench-2.0 OR VideoScore successor <month> <year>`

Tooling:

- `ffmpeg ebur128 true peak changelog <year>`; ffmpeg release notes for `tile`, `ebur128`, `-sseof`
- `path:SKILL.md "contact sheet" video` on GitHub, sorted by recently updated
- Newest models by kind, sorted by date (keyword searches missed eight of the ten): Ollama's lists for decision and vision models, https://ollama.com/search?c=decision&o=newest and https://ollama.com/search?c=vision&o=newest
- Pages that list changes: https://ffmpeg.org/index.html#news, https://github.com/ollama/ollama/releases, https://aistudio.google.com/docs/changelog (video understanding, Decisions API)

Practice:

- `AI film QC reroll workflow contact sheet <year>`
- `site:reddit.com/r/aivideo review takes consistency checklist` (through a web search; the site refuses automated reads)
- Official forums and issue lists: https://github.com/ollama/ollama/issues, https://discuss.ai.google.dev/c/gemini-api/4, https://trac.ffmpeg.org/, https://lists.ffmpeg.org/pipermail/ffmpeg-user/

Testing:

- `VLM video judge agreement with human raters <year>`; `video reward model human preference benchmark <year>`; `rubric video generation evaluation <year>`
- `path:SKILL.md video qc evals`

Best sources (primary first): ffmpeg filter docs, EBU R128 and Tech 3341, benchmark papers on arXiv. Noisy: prompt-pack sellers.

## Findings log

Newest first. `Track` is subject, tooling, practice, or testing.

### R-20270101-1 · 2027-01-01 · Book harvest: Catmull with Wallace, Creativity, Inc. (2014), against our own review rounds
- Summary: the reviewers see the problem reliably and its source badly, so the maker takes the problem and looks for the source, often elsewhere (ch. 5, 10); work that comes back from a review with the same problem is stuck (ch. 6). One studio's account, no comparison. Held against one of our scenes with eleven rounds: 6 of 17 points came back (8 if a new fault in the same place counts), and four of them ended when the source was found in the card, the start picture, the trim or an earlier repair. Two local models on six unseen real notes: card and start picture opened before the first change in 2 of 12 plans without the rules, 11 of 12 with them (one run each; plans only, nothing was rendered). On faults of chance 5 of 6 plans left card and picture alone with and without the rules, and none of 6 with an earlier wording that had no separate case for chance.
- Does not carry: reviewers without authority. Here the one who writes the note is the director, and a fix he names is an order.
- Track: practice
- Sources: Ed Catmull with Amy Wallace, Creativity, Inc., Random House, 2014
- Magnitude: 0.3
- Applied: C-20270101-1

### R-20261222-1 · 2026-12-22 · A probability per claim is now cheap: Ollama for every token, and decision models
- Summary: Ollama 0.40.25 returns a log probability for every generated token when asked (three local runs on CPU: 12 of 13, 14 of 14 and 14 of 14 tokens, with alternatives at each keyed yes or no). The entry said first token only, true in 0.35.1. An open issue reports that asking for them can change a long greedy reply. Decision models skip the prose: Gemini Decision 2 (2026-12-15) takes up to 1,000 claims on one text, image, audio or video input for 0.10 USD per million input tokens; about ten run in Ollama on still images, from 0.85 to 34 GB (its decision list, read the same day). They do not describe before they judge, which cost our local judge accuracy.
- Track: tooling
- Sources: https://docs.ollama.com/api/generate, https://github.com/ollama/ollama/issues/18163, https://aistudio.google.com/docs/decisions-api, https://docs.ollama.com/capabilities/decision, https://ollama.com/library/clef-flash, https://ollama.com/library/d3, https://ollama.com/library/pplx-decider-flash, https://ollama.com/library/d1, https://ollama.com/library/clef-2
- Magnitude: 0.4
- Applied: C-20261222-1

### R-20261222-2 · 2026-12-22 · Judges against people, winter 2026
- Summary: On 3,915 videos from 50 models three multimodal judges that saw the references beat all 15 open reward and quality models (rank correlation 0.86 against 0.54 for the best of them); near ties stay unresolved for everyone. Vibrics writes the checklist from the request and freezes it before it sees a candidate: repeated scores spread 0.13 instead of 0.48, and it orders pairs like experts 74.7% of the time. ANIMACT: 40% of scripted contacts between characters do not happen in generated clips and 6.4% of clips pass on every axis. WorldJen: yes/no questions lean to yes.
- Track: testing
- Sources: https://arxiv.org/abs/2612.24019, https://arxiv.org/abs/2612.12662, https://arxiv.org/abs/2612.13992, https://arxiv.org/abs/2605.03475
- Magnitude: 0.3
- Applied: C-20261222-2

### R-20261222-3 · 2026-12-22 · Meters, presets, face models and practice: no change
- Summary: `qc loud` defaults to the web preset (-18 ± 2 LUFS, -2 dBTP); EBU R128 is at version 5 with the same targets. ffmpeg 9.1 changes nothing the skill uses. InsightFace still limits its model weights to non-commercial research; SFace is Apache-2.0 and the same 2021 file, so the thresholds in entry identity-score hold. No first-person account of a new review workflow was found this month.
- Track: subject, practice
- Sources: https://tech.ebu.ch/docs/r/r128.pdf, https://ffmpeg.org/index.html#news, https://github.com/deepinsight/insightface, https://github.com/opencv/opencv_zoo/tree/main/models/face_recognition_sface
- Magnitude: 0.05
- Applied: C-20261222-1 (version number)

### R-20261119-1 · 2026-11-19 · seam metric and framing check at chained joins (sc40 S28, S30, S39, S27, S12)
- Summary: stdlib seam score (luma spike over the local median, CIE76 colour step of 6 frames each side, settle dE at 0.5/1/2 s, segment drift) separates chained joins (spike 1.4-2.1x, step 0.4-1.6 dE) from scene cuts (spike 25-53x, step about 20 dE). Spike and step miss a push-in that speeds up at the join; a block-matching zoom estimate (192x108, median distance ratio) catches it: A's last frame to B at +1 s 1.063 against 1.005 over the second before (warn), still ending 1.000, a --continue-from join 0.978, steady pull-out chains 0.93 at a 1.1x rate (pass). Global colour transfer (MKL, Reinhard) removes a step (8.6 to 0.12 dE on a synthetic join) but real H3 joins sit under 2 dE already, and a ramp brings the offset back as creep: match only at 3 dE or more, constant. Rank competing takes of a continuation by the join before the rubric (S39, an unreleased pipeline, idea only).
- Track: tooling
- Sources: maintainer chain-join study 2026-11-19 (own code, stdlib + ffmpeg; ORB similarity fits with opencv as the reference); Reinhard et al. 2001; Pitie and Kokaram 2007; https://www.reddit.com/r/StableDiffusion/comments/1sdn1ga/ (S39)
- Magnitude: 0.3
- Applied: C-20261119-1

### R-20261119-2 · 2026-11-19 · background drift by DINOv2 embeddings (sc40 S29), noted
- Summary: masked background crops compared with the scene plate by DINOv2 embeddings (facebookresearch/dinov2, Apache-2.0 code and weights) would measure set drift that colour and thumbnail checks miss. Not installed or run. Worth it only once a film has scene plates and a person mask in its pipeline; cine_seam's struct and zoom checks cover the cheap part. Face embedders such as ArcFace have non-commercial weights.
- Track: tooling
- Sources: https://github.com/facebookresearch/dinov2
- Magnitude: 0.05
- Applied: none (note)

### R-20261117-1 · 2026-11-17 · hold take state (The Godfather Journal)
- Summary: Take log verdict `hold` for a non-keeper with a usable part; qc-loop rule. Book rule, unverified.
- Track: subject
- Sources: Ira Zuckerman, The Godfather Journal, 1972 (paraphrased; no text copied)
- Magnitude: 0.1
- Applied: C-20261117-1

### R-20261114-1 · 2026-11-14 · readable-device failure code (Sculpting in Time)
- Summary: New code for obvious peak slow motion, theme props and uncaused look-backs; fix by softening or an in-world cause. Book rule, unverified.
- Track: subject
- Sources: Andrey Tarkovsky, Sculpting in Time, 1986, ch. I and V (paraphrased; no text copied)
- Magnitude: 0.1
- Applied: C-20261114-1

### R-20261113-1 · 2026-11-13 · Failure codes shadow-mismatch, toy-scale, clipped-fire, visible-rig (Filming the Fantastic)
- Summary: Four codes with cheapest fixes routed to finish and camera. Book rule, unverified; no script check.
- Track: subject
- Sources: Filming the Fantastic: A Guide to Visual Effects Cinematography (Mark Sawicki, 2nd ed.) (paraphrased; no text copied)
- Magnitude: 0.1
- Applied: C-20261113-1

### R-20261015-1 · 2026-10-15 · How people and machines critique AI video, images, voices and sound
- Summary: five tracks (human review practice, vision judges, audio and voice judges, agentic critic loops, practitioner forums) and a field test of a vision judge on 624 labelled claims; full note ai-docs/research/2026-10-15-critic-research.md.
- Track: practice, testing, tooling
- Sources: https://arxiv.org/abs/2511.18102, https://arxiv.org/abs/2510.15831, https://arxiv.org/abs/2608.15574, https://arxiv.org/abs/2506.19441, https://arxiv.org/abs/2507.12705, https://www.movielabs.com/md/qcvocabulary/, https://www.reddit.com/r/comfyui/comments/1vknr0v/
- Magnitude: major (new judge, calibration and selection rules; two commands)
- Applied: C-20261015-1

### R-20261003-1 · 2026-10-03 · Initial research
- Summary: ffmpeg filters chosen from the ffmpeg docs (tooling); the rubric is built from the shot card's fields and the failure codes (practice: script supervision, the maintainer's field lessons); benchmark scorers checked and set aside for per-take review (testing: VBench-2.0, arXiv 2503.21755).
- Track: tooling
- Sources: https://ffmpeg.org/ffmpeg-filters.html#ebur128-1, https://ffmpeg.org/ffmpeg-filters.html#tile-1, https://arxiv.org/abs/2503.21755
- Magnitude: n/a (initial)
- Applied: C-20261003-1
