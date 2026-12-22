# Changelog: cinewright-sets

Every change to [SKILL.md](SKILL.md) and its companions, newest first, each with the reason. Reasons cite findings in [RESEARCH.md](RESEARCH.md) (`R-`), lessons in [LEARNINGS.md](LEARNINGS.md) (`L-`), and test runs in [TESTS.md](TESTS.md) (`T-`). State in `evergreen.json`. Protocol: [MAINTENANCE.md](MAINTENANCE.md).

Entry shape: `### C-YYYYMMDD-n · date · one-line summary`, then `because:`, `files:`, and a sentence on what changed.

### C-20261222-6 · 2026-12-22 · Blockout control: H3's country limits (0.6.42)
- because: cinewright-genvideo's reading of the MiniMax H3 licence (clauses quoted in its RESEARCH.md)
- files: references/blockout-control.md (one line; a repeated strength number is removed)

### C-20261222-5 · 2026-12-22 · MiniMax H3 Image for painting the grey frame; two newer panorama LoRAs (0.6.41)
- because: R-20261222-6
- files: references/layout-to-render.md, references/panoramas.md, references/master-plates.md, evergreen.json (claim)
- All three are options read from their makers' pages, each with its licence limit. The tested local routes stay the first choice.

### C-20261222-4 · 2026-12-22 · Splats: mostly layout, sometimes the finished shot (0.6.41)
- because: R-20261222-5
- files: references/3d-models.md
- One wrong sentence corrected.

### C-20261222-3 · 2026-12-22 · Blender 5.3 defaults and two newer angle LoRAs (0.6.41)
- because: R-20261222-4
- files: references/blender-passes.md, references/coverage-angles.md
- A pass script written for Blender 5.2 must now add its Render Layers node and name each output. Two angle LoRAs for Qwen-Image-2.1 are listed as untested options with their licence limit.

### C-20261222-2 · 2026-12-22 · New entry layout-to-render: a clay clip becomes the finished shot (0.6.41)
- because: R-20261222-2
- files: references/layout-to-render.md (new), references/blockout-control.md, SKILL.md (description, Step 3), evals/evals.json (trigger-3)
- The recipe, prices and licence of LTX-2.5 Layout to Render, and the check that has to follow it. The ban on sending the grey clay frame now names H3, the model it was measured on.

### C-20261222-1 · 2026-12-22 · Atlas in place of Marble; reference images per call (0.6.41)
- because: R-20261222-1, R-20261222-3
- files: references/master-plates.md, evergreen.json (claims, event)
- Marble closes on 2027-01-08, so the 3D world route names Atlas and HY-World 2.0. The list of reference images per call is new for six models.

### C-20261121-1 · 2026-11-21 · status beats: dominant head higher (0.6.31)
- because: book harvest round 7 track 74 (McCloud, Making Comics p. 105)
- files: references/blocking-marks.md (one rule, `status-height-inverted`)

### C-20261120-1 · 2026-11-20 · establishing clip compiled; clay-pass pitfall
- because: technique harvest script backlog (verdict #39, r/StableDiffusion 1xlp0kg) and paper note arXiv:2611.16217 WorldDraft (H3 kept conflicting RGB draft colours in 28.6% of checks, framing drift)
- files: references/master-plates.md (compile does the set-return clip via the location's establishing_clip), references/blockout-control.md (Pitfalls, one line; source)

### C-20261113-1 · 2026-11-13 · Clearance beyond logos, standing-set check, set tiers and ticks (Art Direction Handbook)
- because: book distillation (technique-harvest), R-20261113-1
- files: references/set-check.md, set-plan.md
- set-check clearance list (plates, phone numbers, addresses, business names) and a cross-scene wear and hero-dressing check; set-plan tiers (hero, story, dispensable) and signage, graphics, repaint ticks. Book rules, unverified.

### C-20261112-2 · 2026-11-12 · coverage-angles: exact new angles from blockout depth + master + crop
- because: technique harvest GPU test 2026-11-12 (post 1ovih09): layout error 1.5 px chamfer against 2.8 for the Multiple-Angles LoRA and 2.7 for the unchanged master, 60 s against 30 s; one room, one seed, box-room blockout
- files: references/coverage-angles.md (new section, two sources)

### C-20261112-1 · 2026-11-12 · master-plates: two measured local pano routes, seam gate, strip-only fix
- because: technique harvest GPU tests 2026-11-12 (posts 1pltzay Qwen 360 Diffusion v2, MIT; 1rip661 nomadoor Klein 4B ERP outpaint LoRA, Apache-2.0)
- files: references/panoramas.md (new: recipes, a pano.py crop and seam gate < 5, timings, 8-bit pitfall); references/master-plates.md (route 3 points to it)

### C-20261111-1 · 2026-11-11 · blockout-control: solve the plate camera first; unwarp, edit, rewarp
- because: technique harvest 2026-11-11 (post 1v3da53, NKD VFX Tools, GPL: ideas only, untested)
- files: references/blockout-control.md (one rule, source)

### C-20261109-3 · 2026-11-09 · Time-to-Move measured
- because: install tests 2026-11-09 in the technique harvest (post 1xjgy2w)
- files: references/blockout-control.md (41/62/135 px path error, +20-28% GPU, hold 1 of 8 steps)

### C-20261109-2 · 2026-11-09 · master-plates: establishing clip as reference video on return to a set
- because: technique harvest 2026-11 batch 2 (community posts reviewed in a separate harvest workspace), each item single-source and untested here unless stated
- files: references/master-plates.md (H3 Continuity Studio, MIT; never a speaking clip)

### C-20261109-1 · 2026-11-09 · blockout-control: Time-to-Move route
- because: technique harvest 2026-11 (community posts reviewed in a separate harvest workspace), each item single-source and untested here
- files: references/blockout-control.md (Rules, Numbers, Pitfalls: SAM 2.1 for the matte, not the gated SAM 3.1)

### C-20261023-1 · 2026-10-23 · Mist against inverse depth, tested once on H3
- because: L-007
- files: references/blender-passes.md (summary; Rules)
- The Mist line said a video model's response to Mist was untested. One blind test on H3 picked Mist over inverse depth on two seeds; the rule now says to render both and keep the better take.

### C-20261022-2 · 2026-10-22 · Entry blender-passes; master-plates tracking line; description names control passes
- because: books track 7 (van Gumster, *Blender All-in-One For Dummies*, passes and motion tracking; polywright recipes run on Blender 5.2.1); T-20261022-1; L-003
- files: references/blender-passes.md (new), references/master-plates.md (Pitfalls), references/blockout-control.md (Related), SKILL.md (description; the blockout paragraph), evals/evals.json (action-blender)
- How to render a blockout's control passes in Blender: inverse depth over one range per shot, Mist only with care (it is plain distance), masks from the same render, no depth of field or motion blur, Line Art as an untested edge option, baked set pieces. The description now names blockout control passes: without it the eval's three runs never loaded the skill.

### C-20261022-1 · 2026-10-22 · Controls carry no light: light the guide still (books track 4)
- because: books track 4 (Mateu-Mestre, *Framed Ink* 1 and 2; Mascelli, *The Five C's*; Katz, *Shot by Shot*; Block, *The Visual Story*; Brown, *Cinematography*; Gurney), decision 2026-10-22-books-track4
- files: references/blockout-control.md
- Gurney's lit maquette, corrected for this pipeline: depth, edge and pose passes carry no light, so a blockout that is also the first frame gets the planned light, and otherwise the words carry it.

### C-20261017-2 · 2026-10-17 · 3D models for film and AI video, the director's side
- because: user request: each plugin carries 3D modelling knowledge for its topic and points to polywright; R-20261017-1
- files: references/3d-models.md (new), SKILL.md (end of Step 3), RESEARCH.md
- What the 3D is for (previs, techvis, postvis, control), model only what the cards' cameras see, detail by shot size, plates for far scenery, grey controls, real scale and lens, and what to ask polywright for, with links to its contract and its film page.

### C-20261017-1 · 2026-10-17 · 3D models, sets and blockouts come from polywright's asset folder
- because: user request (polywright HANDOFF owed item 6: siblings call polywright through the folder contract)
- files: SKILL.md (end of Step 3)
- One sentence: when polywright is installed, ask it for 3D models, sets, crowd blockouts or figure references through its asset folder with the `video-blockout` target and read `out/` from `manifest.json`.

### C-20261015-2 · 2026-10-15 · First card against the set: control from the card's camera; the scene's sun names no wall
- because: L-005, L-006
- files: LEARNINGS.md
- The grid reference alone lost the room on the first card; Canny control from the card's own blockout camera kept it. The scene bible's sun line reaches every card, so it names no window.

### C-20261015-1 · 2026-10-15 · Blocking marks; light, plates and checks from a one-room field test
- because: user request (2026-10-15: sets, set references, blocking continuity, set LoRAs), L-003, L-004, research note ai-docs/research/2026-10-15-sets-and-loras.md
- files: references/blocking-marks.md (new), references/set-light.md, references/master-plates.md, references/set-check.md, SKILL.md (Step 1)
- Marks in metres per beat and cameras placed from them, with the derived checks; name a window wall's light only in its own plates; blockout plus Canny at a strength that keeps the hero's size, one grid reference; plate claims from a class render, asked twice.

### C-20261009-1 · 2026-10-09 · Blockout control
- because: user request (2026-10-09: research what AI film makers build to raise quality, and add the gaps: prop sheets, LoRAs, animatic, blockout control, identity scoring, one shared grade)
- files: SKILL.md (end of Step 3), references/blockout-control.md (new)
- A blockout or phone footage turned into a depth, pose or layout video drives motion through a model's control input; the entry covers sources, strengths and checks.

### C-20261007-1 · 2026-10-07 · Created as an evergreen unit
- because: user request, R-20261007-1, R-20261007-2, L-001, L-002
- files: SKILL.md, references/ (set-plan, wall-strings, master-plates, coverage-angles, set-light, set-check), needs.json, RESEARCH.md, LEARNINGS.md, TESTS.md, evals/evals.json, evals/check_walls.py, evergreen.json, MAINTENANCE.md; shared: location bible `walls`, shot card `camera.faces`, compile adds the faced wall, WALL check, validator `propertyNames`
- Initial version. Tier `moderate`, interval 30d, because the AI tooling for sets (3D worlds, angle-edit models, reference slots) changes monthly.
