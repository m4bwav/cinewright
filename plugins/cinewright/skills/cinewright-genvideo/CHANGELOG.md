# Changelog: cinewright-genvideo

Every change to [SKILL.md](SKILL.md) and its companions, newest first, each with the reason. Reasons cite findings in [RESEARCH.md](RESEARCH.md) (`R-`), lessons in [LEARNINGS.md](LEARNINGS.md) (`L-`), and test runs in [TESTS.md](TESTS.md) (`T-`). State in `evergreen.json`. Protocol: [MAINTENANCE.md](MAINTENANCE.md).

Entry shape: `### C-YYYYMMDD-n · date · one-line summary`, then `because:`, `files:`, and a sentence on what changed.

### C-20261222-9 · 2026-12-22 · worked-examples entry: a finished frame beside the words for an edit's look (0.6.43)
- because: R-20261222-9 (arXiv 2611.40122, read, not rendered here)
- files: references/worked-examples.md (new), references/gemini-omni.md, references/seedance-2-5.md, references/INDEX.md, RESEARCH.md

### C-20261222-8 · 2026-12-22 · Cards point to the voice skill for a finished voice track (0.6.42)
- because: cinewright-voice's research of 2026-12-22 (LTX-2.5 and Muse Video 2 make a picture to a given track)
- files: references/ltx-2.md, references/muse-video-2.md, references/model-choice.md

### C-20261222-7 · 2026-12-22 · Research file rebuilt; entry ids and counts repaired (0.6.42)
- because: the 2026-12-22 refresh; two entries carried C-20261110-1
- files: RESEARCH.md (current understanding, open questions, search plan, eight findings, older entries sorted newest first), CHANGELOG.md (the CrossView-Warp entry is now C-20261110-5), references/compile-rule.md (14 keys; what the compiler says against unasked music, subtitles and cuts), evergreen.json (topic, dated claims, counts)

### C-20261222-6 · 2026-12-22 · Wan, Veo, Omni, Runway and Luma cards corrected (0.6.42)
- because: R-20261222-5
- files: references/wan-2-2.md (first and last frame, VACE-Fun and Animate-2 exist for 2.2), references/veo-3-1.md (Google Cloud only, prices for silent and Fast), references/gemini-omni.md (speech only in extension turns, no voice editing), references/runway-gen-4-5.md (output formats, Aleph 2.0), references/luma-ray-3-2.md (keyframes, prices in credits)

### C-20261222-5 · 2026-12-22 · MiniMax H3: the licence bars four markets, for the films too (0.6.42)
- because: R-20261222-2, which quotes the clauses
- files: references/h3-variants.md (new: rights, permit, hosted ids and prices, builds, H3 Image), references/minimax-h3.md, references/model-choice.md, references/recast.md, references/shot-remake.md, references/h3-long-takes.md, references/viggle-remake.md, references/bullet-time.md, references/failures-framing.md (from shared/vocab), SKILL.md (Step 2)
- Every entry that sends a reader to H3 now names the limit or points to `h3-variants`. The entries of finish, sets, design and movement do the same.

### C-20261222-4 · 2026-12-22 · LTX-2.5: free only below 10 million USD of yearly revenue; adapters (0.6.42)
- because: R-20261222-3
- files: references/ltx-2.md (licence, hosted lengths and prices, memory, stages, prompt rules), references/ltx-adapters.md (new)
- The card had said that commercial use is free.

### C-20261222-3 · 2026-12-22 · New entries model-choice and long-generations; the skill answers "which model" (0.6.42)
- because: R-20261222-1, R-20261222-4, R-20261222-7, R-20261222-8
- files: references/model-choice.md, references/long-generations.md, SKILL.md (Step 2: keys, choice, licences, long takes; description names the new models and the question), evals/evals.json (trigger-3, not run yet)

### C-20261222-2 · 2026-12-22 · Kling 3.0 and Seedance cards rewritten from the vendors' pages (0.6.42)
- because: R-20261222-1
- files: references/kling-3.md (key `kling-3`; kept for Motion Control), references/seedance-2-5.md (2.5, 2.6, flash and 2.0 in one table; draft mode; face rule; dialogue language)

### C-20261222-1 · 2026-12-22 · Four new model cards; key `kling` now compiles for Kling 4.0 (0.6.42)
- because: R-20261222-1, R-20261222-7
- files: references/kling-4.md, references/muse-video-2.md, references/pixverse-v7.md, references/happywan.md, references/INDEX.md, tests/test_cine.py (each vendor's own example matches the compiled form)
- A project that must stay on Kling 3.0 uses `--model kling-3`. Behind each source a card says which numbers it holds.

### C-20261221-1 · 2026-12-21 · Seedance card mentions 2.6 (0.6.40)
- because: R-20261221-1
- files: references/seedance-2-5.md. The compile target stays 2.5 until the ModelArk id is checked.

### C-20261218-1 · 2026-12-18 · Omni 1.1 shutdown date corrected to 2026-12-10 (0.6.39)
- because: R-20261218-1
- files: references/gemini-omni.md (frontmatter, Numbers, Notes), references/INDEX.md, RESEARCH.md (Current understanding, Open questions), evergreen.json (volatile_claims, contradiction cleared)

### C-20261214-1 · 2026-12-14 · SANA-Video 2.5: model card and compile target
- because: R-20261214-1
- files: references/sana-video-2-5.md (new), references/INDEX.md, SKILL.md, tests/test_cine.py
- Added on 2026-12-22 from the commit (#174), which had left it out.

### C-20261212-1 · 2026-12-12 · MPEG Diffusion watch entry (0.6.36)
- because: R-20261212-1 (technique harvest rd-mpeg-diffusion; verdict note)
- files: RESEARCH.md
- Research only: no route changes until a ComfyUI node or official H3 port exists.

### C-20261204-1 · 2026-12-04 · shot-remake route and remake.py fit/compare/lint
- because: technique harvest 2026-12-04, ms-video-remake and ms-copy-kakasi (limin112/min-skill video-remake and copy-kakasi skills, MIT, (c) 2026 limin112 and Berryxia); written fresh from the harvest notes, no code copied. Measured on synthetic clips: 60-frame take with 10 frozen frames to 72 frames: plain stretch 12 frozen tail frames, fit 0; held-out 100-frame take (30 frozen) to a 2.0 s 30 fps span: stretch 18 frozen, fit 0, 60 frames exact.
- files: scripts/remake.py (new, skill-own: fit, compare, lint; kept out of shared/lib, which sits at its 200 KB runtime budget), references/shot-remake.md (new), SKILL.md (routing line), shared/schemas/shot-card.schema.json (remake_source). Tests: TestRemakeRules, TestRemakeFit.

### C-20261120-2 · 2026-11-20 · face-mush row names comfyui-gen face_refine.py (0.6.28)
- because: technique-harvest GPU test 2026-11-20 (front-lit 50 px face, bible ref, denoise 0.5: identity 0.24 to 0.48, no shimmer; comfyui-gen PR #236)
- files: shared/vocab/failures-picture.md (copied to genvideo and qc references)
- The face-refine rung now names the script with `--ref` and its measured identity gain.

### C-20261120-1 · 2026-11-20 · compile: set-return clip and h3-weak-cut lint
- because: technique harvest script backlog, verdicts #39 (r/StableDiffusion 1xlp0kg, H3 Continuity Studio, MIT) and #10 (r/comfyui 1xj2omy, Picky, GPL-3.0: idea only, nothing read or copied); written fresh from the harvest notes
- files: scripts/cine.py (shared/lib: set_returns, approved_take, h3_weak_cuts; compile passes a location's establishing_clip as ref_videos when a card returns to a set after a cut away, else names the approved take; warns when the establishing card has speech), references/minimax-h3.md (max_reference_videos 3, ref_videos param; three phrases trimmed for budget), references/h3-prompt-lint.md (h3-weak-cut). Cut density and short shots were already linted (h3-many-shots, h3-shot-short). Tests: TestSetReturn, TestH3Lint.test_weak_cut

### C-20261118-1 · 2026-11-18 · compile-rule: timed segments anchor first, then changes only
- because: technique harvest 2026-11-18 (ct10 O2-1, kijai/ComfyUI-PromptRelay, no licence: idea only, own words)
- files: references/compile-rule.md (Rules, one line)

### C-20261113-1 · 2026-11-13 · h3-long-takes: two-stage latent upscale measured, not adopted
- because: technique harvest GPU test 2026-11-12d (post 1wio4eg; two schedules vs windows vs motion-latent chain, one seed)
- files: references/h3-long-takes.md (Rules, one line; Numbers, the table)

### C-20261111-1 · 2026-11-11 · h3-reference-mode: Ref2VA prompt syntax from the official ref guide
- because: technique harvest 2026-11-11 (posts 1vhloyz, 1ul9iei; guide read at huggingface.co MiniMaxAI/MiniMax-H3 docs, untested here)
- files: references/h3-reference-mode.md (new), references/minimax-h3.md (pointer; three lines trimmed for the model card budget)

### C-20261110-4 · 2026-11-10 · h3-long-takes: end chained segments on a held still beat
- because: technique harvest GPU test 2026-11-10c (post 1vkfb49; still vs motion ending, one seed per arm)
- files: references/h3-long-takes.md (Rules, one line)

### C-20261110-3 · 2026-11-10 · recast: swap LoRA measured (9/9 vs 4/9 frames held)
- because: technique harvest GPU test 2026-11-10b (post 1wsknup; akatz v1.5 at 0.6 and 1.0 vs none, one seed, one clip)
- files: references/recast.md (swap LoRA line, sources)

### C-20261110-5 · 2026-11-10 · failures-framing: re-camera a kept take (CrossView-Warp, az <= 30, 8 steps)
- because: technique harvest GPU test 2026-11-10 (CrossView-Warp on MiniMax H3 REF2VA: az 20 measured 19/19/12 deg with the face held; az 40 short; 4-step turbo copied the source)
- files: vocab failures-framing Rules (one line)

### C-20261110-2 · 2026-11-10 · Bullet time entry; tapered overlap; swap LoRA optional
- because: technique harvest 2026-11-10 (posts 1wuzyq0 GPU-tested, 1wio4eg GPL idea only, 1wsknup single report)
- files: references/bullet-time.md (new: orbit LoRA route, 154 s vs 410 s, people hold, props morph), references/h3-long-takes.md (tapered overlap mask as the next drift fix; trims for budget), references/recast.md (swap LoRA optional, helps fast motion)

### C-20261110-1 · 2026-11-10 · Install-test numbers
- because: install tests 2026-11-10 in the technique harvest
- files: references/h3-long-takes.md (SyncTile open test closed)

### C-20261109-5 · 2026-11-09 · face-refine measured
- because: install tests 2026-11-09 in the technique harvest (post 1xhmt6x)
- files: references/h3-long-takes.md (+21% sharpness, 311 s per 5.2 s), vocab failures-picture `face-mush` rung marked measured

### C-20261109-4 · 2026-11-09 · H3 windows and Motion Context chaining marked measured
- because: install tests 2026-11-09 in the technique harvest (posts 1xgcfk3, 1x42kt9)
- files: references/h3-long-takes.md (124/22 windows; motion-latent chain default, last-frame for hard cuts), references/minimax-h3.md, references/viggle-remake.md

### C-20261109-3 · 2026-11-09 · H3 prompt lint in cine.py compile; new entries h3-prompt-lint and recast
- because: technique harvest 2026-11 batch 2 (community posts reviewed in a separate harvest workspace), each item single-source and untested here unless stated
- files: shared/lib/cine.py `h3_lint` (rules adapted from IV Studio lint.js, MIT) with tests, references/h3-prompt-lint.md, references/recast.md (H3 Recast rules, Bambushu MIT; Viggle vendor MCP note), references/h3-long-takes.md (SyncTile 4K two-stage, swap anti-revert, third test arm), minimax-h3.md pointer, vocab failures-motion `dialogue-wrong` cause, RESEARCH R-20261109-1

### C-20261109-2 · 2026-11-09 · New entry h3-long-takes; minimax-h3 and viggle-remake point to it
- because: technique harvest 2026-11 (community posts reviewed in a separate harvest workspace), each item single-source and untested here
- files: references/h3-long-takes.md (one-take routes incl. motion-latent chaining, windowed long v2v, known misreads as a pre-render checklist, refine pass drops cloned voice and mux stage-1 audio, face-refine recipe, one H3 LoRA data point), references/minimax-h3.md, references/viggle-remake.md (pitfall line; small trims for budget), vocab failures-picture `face-mush`. A cine.py compile lint for the misreads is in the backlog, not built.

### C-20261109-1 · 2026-11-09 · Compile says the card's perform fields, task before verb
- because: book notes round5 (books/plugin-learnings, track 21)
- files: scripts/cine.py (shared/lib), shot-card schema; vocab performance-verbs
- cast[].perform verb, task, body, masks and enters_from become sentences; objective, obstacle and subtext stay out. Cards without perform compile byte-identically (test).

### C-20261105-4 · 2026-11-05 · gemini-omni: speech documented only for multi-turn extends
- because: the last unread part of the Omni page, and the dialogue claim in the earlier part
- files: references/gemini-omni.md

### C-20261105-3 · 2026-11-05 · gemini-omni moved to 1.2 Flash; veo-3-1 dates
- because: R-20261105-2
- files: references/gemini-omni.md (Numbers, Rules, Verify, Compile), references/veo-3-1.md (Notes, frontmatter), references/INDEX.md, evergreen.json (volatile_claims), tests/test_cine.py (test_omni). Omni now compiles 3-15 s with a duration parameter, new prices and worded refs in place of deprecated tags.

### C-20261105-2 · 2026-11-05 · viggle-remake repair verdict from the owner review
- because: Mark picked the route as first try for one wrong prop on the askwright page, and noted the take's real mistakes lie later.
- files: references/viggle-remake.md. Pending review replaced by the verdict and its limit.

### C-20261105-1 · 2026-11-05 · viggle-remake card from a smoke test
- because: Mark asked for a thorough smoke test on the 16 GB PC; the render log stays on that PC.
- files: references/viggle-remake.md, references/INDEX.md. Settings, failures and a repair route tried once; the fight use is marked untested.

### C-20261101-1 · 2026-11-01 · wan-2-2 two experts and paired LoRAs; ltx-2 LoRA training notes
- because: book distill (Enochs, *Video Generation with AI*, sections 98 and 192), verified against the Wan2.2 README, the ComfyUI 14B template, the LightX2V Lightning repo and the ltx-trainer configuration reference on 2026-11-01
- files: references/wan-2-2.md (Numbers), references/ltx-2.md (new Notes section on LoRA training)
- Wan A14B needs both high- and low-noise models, each with its own LoRA; the book's `first_frame_conditioning_p` is now a `first_frame` condition with a probability in ltx-trainer.
### C-20261026-1 · 2026-10-26 · crowd-prompting: blockout depth at 0.6, refs only for a lifelike side
- because: the owner's review of the 2026-10-25 takes and a follow-up test (ai-docs/research/2026-10-25-layered-character-passes.md, Update 2026-10-26)
- files: references/crowd-prompting.md (Rules, Numbers, last_checked); shared/lib/cine.py CAST-COUNT message
- At 0.8 the render paints the blockout's dummies as mannequins; the route is now 0.6/0.4 with sheets only for a side that looks like real people, the other side in words, and a start frame approved before a batch because the look varies by seed.
### C-20261025-1 · 2026-10-25 · crowd-prompting: blockout plus per-side refs over 5 people; layered passes ruled out
- because: user request (layered character passes); test in ai-docs/research/2026-10-25-layered-character-passes.md
- files: references/crowd-prompting.md (Rules, Numbers, last_checked)
- The limit drops from about 8 to about 5 acting people; above it, one render from a 3D blockout's depth at 0.8 with one or two sheets per side; adding people a few per pass was tested and does worse; the CAST-COUNT check and the ask-or-run rule.

### C-20261023-1 · 2026-10-23 · --sequence keeps a card's featured props and says a shared soundscape once
- because: a film's G08 (field lesson; two cards, the second with an arrow as a featured prop) stopped with "compiler bug: prop 'arrow' not verbatim": featured props were only in the single-card subject, which a sequence block does not carry
- files: shared/lib/cine.py (card_parts staging, compile_cards sound), tests/test_cine.py (test_sequence_keeps_featured_props)
- A sequence shot block now states each featured prop and where it is (a prop a cast member holds is said once, in the holding words), and cards of one place that share a soundscape no longer repeat it.

### C-20261022-4 · 2026-10-22 · Compile writes horizon, dutch side, view and the new moves (books track 4)
- because: books track 4 (Mateu-Mestre, *Framed Ink* 1 and 2; Mascelli, *The Five C's*; Katz, *Shot by Shot*; Block, *The Visual Story*; Brown, *Cinematography*; Gurney), decision 2026-10-22-books-track4
- files: SKILL.md (failure code pointer), needs.json (failures-framing), shared/lib/cine.py (card_parts: HORIZON_WORDS, dutch side, VIEW_WORDS)
- Set fields compile to words ("the horizon on the lower third of the frame", "the frame tilted down to the right", "seen from behind at a three-quarter rear angle, only the cheek line showing"); unset fields change nothing, so no committed prompt changed.

### C-20261022-3 · 2026-10-22 · Compile writes space, line, attention and light words (books track 3)
- because: books track 3 (Block, *The Visual Story*; Brown, *Cinematography*; *FilmCraft: Cinematography*; Phillips on Resolve), decision 2026-10-22-books-track3
- files: references/compile-rule.md; shared/lib/cine.py `card_parts`
- The scene's space goes into the context, the card's line and attention cell after the camera words, and the light gets the far-side key, backlit atmosphere, firelight flicker and a hidden face.

### C-20261022-2 · 2026-10-22 · Compile says entrances, exits, end positions, head turns and held moves (books track 2)
- because: books track 2 (Katz, *Shot by Shot*; Mascelli, *The Five C's*; Murch, *In the Blink of an Eye*), decision 2026-10-22-books-track2
- files: references/compile-rule.md, shared/lib/cine.py (card_parts), shared vocab camera-moves (settle and move meanings), shared schema shot-card (`camera.settle`)
- `enters`, `exits`, `position_end` and `eyeline_end` become sentences in the action; `camera.settle` compiles to a move that starts and ends on held frames.

### C-20261022-1 · 2026-10-22 · LTX-2: judge stage 1 before paying for stage 2
- because: user request (book-learnings track 1: Enochs, *Video Generation with AI*, on the LTX-2.3 two-stage pipeline); checked on the LTX-2.5 model page 2026-10-22 (base stage, 2x spatial upsampler, distilled refine)
- files: references/ltx-2.md (a Rules line, a volatile claim dated 2026-10-22; last_checked stays with the last full card refresh); shared vocab failures-motion copy (`flicker`, `lip-lag`)
- Blocking, cuts, motion and sound timing are fixed in stage 1, so `qc measure` and the sheet run on the decoded stage-1 latent and rerolls happen there; look and faces are judged on the final.

### C-20261016-2 · 2026-10-16 · minimax-h3: card beats compile to a Timeline
- because: L-016
- files: references/minimax-h3.md (`beat_stamp`, `beats_lead`, a Rules line); shared schemas and lib (card `beats`)
- A card's `beats` compile to `Timeline: [t0s-t1s] ...` in place of its action on models whose card has `beat_stamp`; others get the action.

### C-20261016-1 · 2026-10-16 · Lesson: a fight card's hits land when each hit has its own timecode
- because: L-016
- files: LEARNINGS.md (Active: L-016)
- Open test 2 of the fight-planning research note, answered on one card at two step counts.

### C-20261014-1 · 2026-10-14 · minimax-h3: violence, fight LoRAs, forced end frame
- because: user request (impalement, fights, healing, flying), R-20261014-1
- files: references/minimax-h3.md (Rules, sources, last_checked)
- Three rules: nothing is refused locally and a pinned contact still lands a stab; the fight LoRA conflict and the one-LoRA rule; first/last frame overshoots and snaps to the end frame.

### C-20261013-1 · 2026-10-13 · crowd-prompting entry
- because: user request (battle and crowd scenes from separate generations, Blender offloading), R-20261013-1
- files: references/crowd-prompting.md (new), SKILL.md step 2
- New entry: tiers, lanes, one reference per subject, clone ban, priority line, stress ladder and subject limits per model.

### C-20261007-2 · 2026-10-07 · compile --join and the music field
- because: field test on a 60 s four-section comedy: an exterior establishing shot in the same generation as two interior shots came out with the interior's sofas and rug on the lawn, since the sequence header named only one place; user request (improve the audio)
- files: SKILL.md (Step 2 item 4), shared/lib/cine.py (compile_cards join, location change in sequence blocks, music), shared/schemas/shot-card.schema.json (music), references/minimax-h3.md (layout {music})
- `--join` keeps cards of different scenes in one generation and describes the new place in the block where it changes; a card's `music` fills H3's non_diegetic_music, or follows the sound on other audio models.

### C-20261007-1 · 2026-10-07 · Off-screen lines as H3 voiceovers, listeners silent, names respelled; lessons renumbered
- because: L-012 (owner's review of the library film), L-009 to L-011
- files: references/minimax-h3.md, LEARNINGS.md
- The H3 card gains `dialogue_offscreen` (the guide's "says in an off-screen voiceover") and `dialogue_silent`; models without a voiceover template leave an off-screen line out of the prompt with a warning. The library-test lessons were filed from number 6, which the archive already holds; they are now L-009 to L-011

### C-20261005-1 · 2026-10-05 · L-006 retired: the rerun did not move its case (S6)
- because: T-20261005-1, L-006
- files: LEARNINGS.md, LEARNINGS-ARCHIVE.md
- L-006 moved to the archive; the description is unchanged

### C-20261004-2 · 2026-10-04 · Description tuned (S6)
- because: T-20261004-1, L-006
- files: SKILL.md
- Description tuned for triggering: open with "Writes AI video prompts" and say "Use when asked for a prompt for one of these models or to turn shots into video-model prompts"

### C-20261004-1 · 2026-10-04 · Held props compile as the prop bible's description, with a verbatim guard
- because: first local render's prop drift (cinewright-design L-003)
- files: references/compile-rule.md, scripts/cine.py (copy), scripts/schemas/prop-bible.schema.json (copy), needs.json
- When `bibles/props.json` describes a held prop, subject and staging parts paste its description, and compile stops if it is missing from the prompt, like the identity guard. The staging part in sequences is kept (L-004).

### C-20261003-2 · 2026-10-03 · Every model card and compiler; failure codes; staging in sequences (cinewright S2)
- because: user request, R-20261003-2, L-003, L-004
- files: references/ (8 new model cards, veo-3-1 re-checked, compile-rule), SKILL.md, needs.json (failure codes), shared/lib/cine.py, shared/schemas/model-card.schema.json
- The Compile block gains vendor parameter names, ref tags, sentence moves, frame and size grids, layouts, multi-shot markers and cost. Sequence blocks now restate positions and props in hand.

### C-20261003-1 · 2026-10-03 · Created as an evergreen unit (cinewright S1)
- because: user request, R-20261003-1
- files: SKILL.md, references/, needs.json, RESEARCH.md, LEARNINGS.md, TESTS.md, evals/evals.json, evergreen.json, MAINTENANCE.md
- Initial version. Tier `fast`, interval 14d. Lessons L-001 to L-002 recorded at creation. First test run is logged in TESTS.md.
