# Changelog: cinewright-finish

Every change to [SKILL.md](SKILL.md) and its companions, newest first, each with the reason. Reasons cite findings in [RESEARCH.md](RESEARCH.md) (`R-`), lessons in [LEARNINGS.md](LEARNINGS.md) (`L-`), and test runs in [TESTS.md](TESTS.md) (`T-`). State in `evergreen.json`. Protocol: [MAINTENANCE.md](MAINTENANCE.md).

Entry shape: `C-YYYYMMDD-n · date · one-line summary`, then `because:`, `files:`, and a sentence on what changed.

### C-20261222-6 · 2026-12-22 · animatic keeps the stills' colors in HD; convert before you tag (0.6.43)
- because: L-006
- files: shared/lib/cine_post.py (`segment`), references/color-spaces.md, references/delivery-color.md, LEARNINGS.md, tests/test_cine.py
- Stills are converted with the BT.709 matrix and tagged (worst patch 20 of 255 off before, 2 after). The color entries say when an untagged or RGB-made clip needs a conversion before `setparams`.

### C-20261222-5 · 2026-12-22 · The H3 add-ons: where they and their results may be used (0.6.42)
- because: cinewright-genvideo's reading of the MiniMax H3 licence (clauses quoted in its RESEARCH.md)
- files: references/mattes-and-removal.md, references/upscale-and-interpolation.md, RESEARCH.md (an address of Kling's guide that returned no text)
- The entries said that the licence does not cover users in four markets. It also bars showing the result there, unless MiniMax gives a permit.

### C-20261222-4 · 2026-12-22 · New entry mattes-and-removal; three newer upscalers (0.6.41)
- because: R-20261222-5
- files: references/mattes-and-removal.md (new), references/upscale-and-interpolation.md, references/finishing-models.md, references/compositing-and-cleanup.md, SKILL.md (description names keying, Step 2), evergreen.json (claims)
- A green-screen keyer, background removers and two tools that take people or objects out of a shot, each with its limits and licence. The upscale entry lists newer models beside SeedVR2, which stays the default because it is the one measured here.

### C-20261222-3 · 2026-12-22 · Repair the region, not the shot; keep generative passes few (0.6.41)
- because: R-20261222-3
- files: references/compositing-and-cleanup.md
- Two rules on repairing a take: inpaint one bad region before re-rendering, and make all changes in one pass from the master.

### C-20261222-2 · 2026-12-22 · Upscalers for faces and for 4K; where FILM lives now (0.6.41)
- because: R-20261222-2
- files: references/upscale-and-interpolation.md, references/vertical-to-wide.md
- SeedVR2 stays the default. SparkVSR and FlashVSR+ are listed as untested options for a face it changes and for 4K without tiles. The wide-frame entry names the official adapter and its opposite prompt rule.

### C-20261222-1 · 2026-12-22 · New entry finishing-models (0.6.41)
- because: R-20261222-1
- files: references/finishing-models.md (new), references/delivery-color.md, references/day-for-night.md, SKILL.md (description, Step 2), evals/evals.json (trigger-3), evergreen.json (claims, event)
- One entry for models that do a single finishing job, with limits, prices and licence. The HDR rule now names what to do when HDR is demanded.

### C-20261204-2 · 2026-12-04 · delivery-color: HLG-from-SDR note
- because: technique harvest 2026-12-04, ms-hdr-video (limin112/min-skill hdr-video, MIT), verdict note; untested here
- files: references/delivery-color.md (Rules, one line)

### C-20261204-1 · 2026-12-04 · HDR10 code values and metadata check
- because: technique harvest Leonxlnx/room-at-dawn (MIT, method only); numbers verified by an independent ffmpeg decode
- files: references/delivery-color.md
- One line with the PQ code values for 203/1000/10000 nits, the encode tags and the ffprobe check.

### C-20261120-1 · 2026-11-20 · Double exposure recipe for split character and environment motion
- because: technique harvest of an r/aivideomaking thread on daily AI video cost (technique-harvest/ai-docs/notes/2026-11-20-reddit-aivideomaking-cost-thread.md)
- files: references/compositing-and-cleanup.md
- Practitioner reports, unverified by a local test.

### C-20261114-1 · 2026-11-14 · Wan 16 fps conform: interpolate, not duplicate
- because: book harvest (Murch, In the Blink of an Eye); measured on a Wan pan and walk, FILM and mci cut cadence jerk from 1.26 to about 0.57 with no warping on the contact sheets
- files: references/upscale-and-interpolation.md
- One rule: conform Wan 16 fps to 24 with motion interpolation before the cut; duplication stays the fallback for warping shots.

### C-20261113-2 · 2026-11-13 · Matching card, natural-edge joins, contact surfaces (Filming the Fantastic)
- because: book distillation (Filming the Fantastic: A Guide to Visual Effects Cinematography (Mark Sawicki, 2nd ed.)), R-20261113-1
- files: references/compositing-and-cleanup.md
- Four lines: one matching card shared by every part, joins on natural edges, contact surfaces generated with the subject, post rotation only under a soft or agreeing key. Book rule, unverified.

### C-20261113-1 · 2026-11-13 · Dominant hue in grade measure
- because: book track if-its-purple (Bellantoni 2005: readings turn on the hue variant); measured on 12 kept local takes, 11 matched by eye
- files: references/shot-matching.md (Numbers), shared/lib/cine_post.py
- `grade measure` prints a chroma-weighted dominant hue word per shot, and `--plan` flags a shot more than 45 degrees from every hue word in the scene row.

### C-20261112-1 · 2026-11-12 · Vertical to wide with the LTX-2.3 Outpaint IC-LoRA
- because: GPU test 2026-11-12 in the technique harvest (post 1tbuovn): centre kept at 35 dB, no seam, 70-92 s per 2 s clip
- files: references/vertical-to-wide.md (new), SKILL.md (Step 4)

### C-20261109-3 · 2026-11-09 · RTX VSR for drafts
- because: install tests 2026-11-09 in the technique harvest (post 1x3y8ot)
- files: references/upscale-and-interpolation.md (RTX VSR drafts and review copies, 2.2 s vs SeedVR2 400 s, no texture restore)

### C-20261109-2 · 2026-11-09 · shot-matching: light wrap after a matte composite
- because: technique harvest 2026-11 batch 2 (community posts reviewed in a separate harvest workspace), each item single-source and untested here unless stated
- files: references/shot-matching.md, RESEARCH R-20261109-1 (KESHIKI, GPL, idea only)

### C-20261109-1 · 2026-11-09 · crowd-multiplication: aim a whole-frame matte by inpainting the others out
- because: technique harvest 2026-11 (community posts reviewed in a separate harvest workspace), each item single-source and untested here
- files: references/crowd-multiplication.md (Isolate groups)

### C-20261022-1 · 2026-10-22 · grade stabilize, saturation and warmth targets, repair order (books track 3)
- because: books track 3 (Block, *The Visual Story*; Brown, *Cinematography*; *FilmCraft: Cinematography*; Phillips on Resolve), decision 2026-10-22-books-track3; L-004, L-005
- files: SKILL.md (Step 3), references/shot-matching.md, references/grade-order.md, evals/evals.json (action-2); shared/lib/cine_post.py (`grade stabilize`, `grade match --sat --warm`, `grade measure --plan`)
- Drift inside a shot is held to its middle frame before the match; a scene's colour-script chroma and warmth survive the match; colour management is set first and repairs go whole-image, local, single frame.

### C-20261013-1 · 2026-10-13 · crowd-multiplication: alpha plates, tracked masks, whole-frame unify
- because: user request (battle and crowd scenes from separate generations, Blender offloading), R-20261013-1
- files: references/crowd-multiplication.md, SKILL.md step 2
- Adds the empty first-frame plate, Wan-Alpha, SAM 3.1 Multiplex and MatAnyone 2 for cut-outs, hero layer first, and relighting the merged frame.

### C-20261009-1 · 2026-10-09 · Shot matching with cine_post.py grade
- because: user request (2026-10-09: research what AI film makers build to raise quality, and add the gaps: prop sheets, LoRAs, animatic, blockout control, identity scoring, one shared grade)
- files: SKILL.md (CINE_POST line, Step 3), references/shot-matching.md (new), needs.json (cine_post.py)
- Per-shot match to a hero frame as a .cube (stdlib Reinhard fit, pooled over the shot so it cannot flicker), luma targets per scene, then one look LUT and grain.

### C-20261004-2 · 2026-10-04 · Description tuned (S6)
- because: T-20261004-2, L-003
- files: SKILL.md
- Description tuned for triggering: the Use clause ends "not restoring home video"

### C-20261004-1 · 2026-10-04 · Created as an evergreen unit (cinewright S5)
- because: user request, R-20261004-1, L-001, L-002
- files: SKILL.md, references/, needs.json, RESEARCH.md, LEARNINGS.md, TESTS.md, evals/evals.json, evergreen.json, MAINTENANCE.md
- Initial version. Tier `moderate`, interval 30d. Lessons L-001 and L-002 recorded at creation from the S5 exit check. First test run is logged in TESTS.md.
