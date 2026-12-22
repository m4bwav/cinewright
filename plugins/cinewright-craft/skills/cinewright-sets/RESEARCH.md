# Research: cinewright-sets

Findings that back [SKILL.md](SKILL.md). Changes they caused are logged in [CHANGELOG.md](CHANGELOG.md); procedural lessons live in [LEARNINGS.md](LEARNINGS.md); test runs and their evidence in [TESTS.md](TESTS.md); schedule and state in `evergreen.json`. Protocol: [MAINTENANCE.md](MAINTENANCE.md).

Topic: Set and location design for AI video: set plans, per-wall location strings, master plates, coverage and reverse angles, set light, plate checks. Tier `moderate`. Last refresh 2026-12-22; next due in `evergreen.json`.

## Current understanding

- Settled (craft): art departments hand the DP a scaled ground plan with a north arrow, elevations, key art, location photos and overheads; coverage is planned per set, with wild walls for the reverse (filmlocal; howtofilmschool; ScreenSkills AAD guide).
- Settled (AI practice, 2026): anchor every shot at a set to one establishing image and pass it as a reference in every call; generate the widest shot first; fix light with a named source, a color temperature and a key side, never reworded (Higgsfield 2026-07-27; HackerNoon 2026-07-23; invideo Seedance guide).
- Settled (field test, 2026-10-07): a whole-room description pulls every angle to its hero wall; framing words alone do not turn the camera. Per-wall strings are the fix (L-001).
- Settled (field test, 2026-10-15): the card's own blockout camera, sent as Canny control beside one grid reference, keeps the room where the grid alone lost it (L-005).
- Moving fast: 3D world sources (hosted World Labs Atlas; Marble closes 2027-01-08; HY-World 2.0 is still the newest with open weights), clay-to-video models (LTX-2.5 Layout to Render), angle-edit LoRAs (Qwen-Image-Edit-2511, Flux 2, Qwen-Image-2.1), open image editors with many references (MiniMax H3 Image, 16), reference images per call (3 to 30, by video model).
- Settled (one benchmark, 2026-11): a clay layout beats a still as the start of a shot, and the video model still loses 29 to 45% of what the clay got right, mostly motion. Compare every render with its clay (ClayBench).
- Unverified: angle-edit models on interiors past about 45 degrees (no measured drift numbers found); location LoRAs for sets (no primary source); Layout to Render, Atlas and MiniMax H3 Image on our own sets (makers' pages only, not run here).

## Open questions

- Do the per-wall plates hold when passed as references to a video model with characters added (H3, Veo)?
- Does a 3D blockout plus depth beat wall strings enough on a local image model to make it the default? Partly answered on 2026-10-15: Canny at 0.95 kept planned sizes where depth washed the plates out (entry master-plates); one room.
- Does LTX-2.5 Layout to Render hold a room as well as Canny from the card's camera does on H3 (L-005)? Same card, same seed count, judged on the set claims.
- Does MiniMax H3 Image paint a grey blockout frame with the plan intact, given the set plate and the props as pictures? Compare with Canny at 0.95 on the same view. Mind its licence: it excludes four markets.
- Can Atlas views of a blockout replace the per-wall plates, or do its invented areas break the plan?
- Should `sets/<id>.md` become a schema the CLI can check (doors and windows per wall)?

## Search plan

Four tracks; every refresh runs at least one query on each, scoped to the time since the last refresh.

Subject:

- `production design ground plan coverage wild walls <year>`
- `location scout package sun path film <year>`

Tooling:

- `path:SKILL.md "location bible"` and `path:SKILL.md "set design"` on GitHub code search; skills.sh installs for `storyboard`, `location`
- `https://registry.modelcontextprotocol.io/v0/servers?search=3d%20world`
- `ComfyUI multi angle camera node <month> <year>`; HY-World releases
- Pages that list changes: https://docs.atlas.worldlabs.ai/llms.txt, https://docs.ltx.io/changelog/llms.txt, https://docs.dev.runwayml.com/changelog.md (new hosted models and their reference limits), https://developer.blender.org/docs/release_notes/
- Hugging Face model search for `multiple angles`, `layout`, `controlnet`, `panorama`, `360 lora` sorted by date, and the most downloaded text-to-image and image-to-image models of the last quarter

Practice:

- `consistent location AI video reverse angle <month> <year>`
- `reference to video environment reference image <model> <year>`
- Official forums and issue lists: https://huggingface.co/Lightricks/LTX-2.5/discussions, https://forum.comfy.org/ and https://github.com/Comfy-Org/ComfyUI/discussions, https://github.com/worldlabsai/skills/issues, https://forum.blender.org/

Testing:

- `scene consistency benchmark video generation background <year>` (WorldScore and successors); `clay layout to video benchmark <year>` (ClayBench and successors)
- `path:SKILL.md storyboard evals`

Best sources (primary first): vendor docs and model cards (Google, Runway, Kling, MiniMax, ByteDance, World Labs, Tencent), Hugging Face cards, ComfyUI blog; LoBrutto for craft. Noisy: prompt packs and aggregator blogs restating vendor claims.

## Findings log

Newest first. `Track` is subject, tooling, practice, or testing.

### R-20261222-1 · 2026-12-22 · World Labs closes Marble; Atlas takes over
- Summary: Marble and its API end on 2027-01-08. New accounts and purchases have stopped, and direct file links work until 2027-02-28. The successor Atlas is an API with a Blender 5.3 extension, a command line and official skills. It finds cameras and depth for photos, renders chosen new cameras, paints a blockout's depth, and makes splats and meshes. It invents what the photos never showed. World Labs says code and weights come early in 2027 and names no licence yet. HY-World 2.0 is still the newest world model with open weights.
- Track: tooling
- Sources: https://docs.worldlabs.ai/discontinuation.md, https://docs.atlas.worldlabs.ai, https://github.com/worldlabsai/skills, https://radiancefields.com/world-labs-plans-to-release-atlas-code-and-weights-in-2027
- Magnitude: 0.6 (the world source named first in entry master-plates closes in 17 days)
- Applied: C-20261222-1; event 2027-01-08

### R-20261222-2 · 2026-12-22 · A grey clay clip can be the control: LTX-2.5 Layout to Render, and a benchmark for the step
- Summary: Lightricks published an adapter trained on clay renders and playblasts. The clip gives camera and placement; a picture painted from its first frame gives the look; the grey frame itself is never the picture. ComfyUI graph and hosted endpoint exist. ClayBench measured the same step on three other video models: they lose 29 to 45% of the checks the clay passed, mostly motion, yet clay beats starting from a still at every difficulty, and the best form of clay depends on the model. Nothing was run here.
- Track: tooling, testing
- Sources: https://docs.ltx.io/open-source-model/vfx-post-production/layout-to-render, https://huggingface.co/Lightricks/LTX-2.5-22b-IC-LoRA-Layout-To-Render, https://docs.ltx.io/pricing, https://arxiv.org/abs/2611.40848
- Magnitude: 0.45
- Applied: C-20261222-2

### R-20261222-3 · 2026-12-22 · Video models take many more reference images
- Summary: Images per call on the makers' own pages: Veo 3.1 3, Omni 1.2 Flash 6, Grok Imagine Video 1.5 7, MiniMax H3 9, Kling 4.0 10, WAN 3.0 10, Muse Video 2 20, Seedance 2.6 30, PixVerse V7 30, HappyWan 50. The October numbers (3 to 9) are out of date for every model but Veo. A plate per wall now fits beside the characters on most hosted models. Whether more pictures help was not measured.
- Track: tooling
- Sources: https://docs.dev.runwayml.com/assets/inputs.md, https://kling.ai/document-api/guides/capability-map/video.md, https://aistudio.google.com/docs/video-generation
- Magnitude: 0.3
- Applied: C-20261222-1

### R-20261222-4 · 2026-12-22 · Blender 5.3 compositor defaults; two angle LoRAs for Qwen-Image-2.1; what did not change
- Summary: Blender 5.3 (2026-11-10): a new compositor tree has no Render Layers node, File Output names files after the .blend file, and OpenEXR and opentimelineio ship as Python modules. A Multiple-Angles LoRA for Qwen-Image-2.1 adds elevations up to 90 degrees; a second one, QMA Camera Angles (2026-10-13), was trained on pairs that keep the scene around the subject. The base weights of both are non-commercial. Unchanged: the 2511 angle LoRA's parameters and MiniMax H3 Fun ControlNet Union 2.0 (2026-09-22) as the newest official H3 control. Lead: Nano Banana 3 Layers and Seedream 5.5 Layers split a finished plate into transparent layers.
- Track: tooling, practice
- Sources: https://developer.blender.org/docs/release_notes/5.3/compositor/, https://developer.blender.org/docs/release_notes/5.3/python_api/, https://huggingface.co/akhaliq/Qwen-Image-2.1-Multiple-Angles-LoRA, https://huggingface.co/gribbliest/qwen-image-2.1-qma-camera-angles, https://huggingface.co/Qwen/Qwen-Image-2.1, https://huggingface.co/fal/Qwen-Image-Edit-2511-Multiple-Angles-LoRA, https://huggingface.co/alibaba-pai/MiniMax-H3-Fun-Controlnet-Union-2.0
- Magnitude: 0.2
- Applied: C-20261222-3

### R-20261222-6 · 2026-12-22 · MiniMax H3 Image: an open image editor that takes 16 pictures
- Summary: Published 2026-11-16 with open weights: one checkpoint for text to image and for editing, up to 16 reference pictures, 4 to 20 megapixels, 6 steps, ComfyUI templates since 0.45.0. Its card shows two jobs of this skill: a grey 3D render painted into a film still, and an empty room furnished from nine pictures of furniture. Its licence leaves out the EU, the UK, South Korea and the USA, results included, unless MiniMax agrees, and asks for a separate permit above 1,000,000 USD yearly revenue. An outside test found that the H3 video ControlNet perturbs it and never steers it. A LoRA of 2026-12-18 turns one photo into a 360 panorama with it; another for Qwen-Image-2.1 mends the seam but is non-commercial. Nothing was run here.
- Track: tooling
- Sources: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image, https://docs.comfy.org/tutorials/image/minimax/minimax-h3-image, https://huggingface.co/akhaliq/MiniMax-H3-Image-Fun-Controlnet-Union-2.0, https://huggingface.co/mickmumpitz/MiniMax-H3-Image-360-ERP-LoRA, https://huggingface.co/nomadoor/qwen-image-2.1-360-panorama-outpaint-lora
- Magnitude: 0.4
- Applied: C-20261222-5

### R-20261222-5 · 2026-12-22 · Splats have reached finished shots
- Summary: The entry said that productions use Gaussian splats for layout, not for final pixels. Framestore rendered the hologram parents in *Superman* (2025) straight from moving splats, as 4K frames with alpha for the comp, and Nuke 17 (February 2026) loads, masks and renders splats itself. Scouting and layout stay the usual job.
- Track: practice
- Sources: https://radiancefields.com/gaussian-splatting-in-superman, https://radiancefields.com/nuke-17.0-officially-ships-with-native-gaussian-splat-support
- Magnitude: 0.15
- Applied: C-20261222-4

### R-20261113-1 · 2026-11-13 · Clearance beyond logos, standing-set check, set tiers and ticks (Art Direction Handbook)
- Summary: set-check clearance list (plates, phone numbers, addresses, business names) and a cross-scene wear and hero-dressing check; set-plan tiers (hero, story, dispensable) and signage, graphics, repaint ticks. Book rules, unverified.
- Track: subject
- Sources: The Art Direction Handbook for Film (paraphrased; no text copied)
- Magnitude: 0.2
- Applied: C-20261113-1

### R-20261017-1 · 2026-10-17 · 3D for film and AI video, from the director's side
- Track: subject, practice · magnitude minor (new reference)
- Previs, techvis and postvis answer different questions (The Third Floor). Detail follows the largest on-screen size, with an LOD ladder per shot size (CAVE Academy, 2020); hero status comes from screen time and story, not polish. Far scenery is a 2.5D projection or a plate card while the camera moves little. Kitbashing builds hard-surface sets fast. Productions use Gaussian splats for scouting, layout and sightlines, not final pixels (Jurassic World Rebirth, 2026-02-13). For AI video the blockout is for spatial reference, and too much detail confuses the model (flick.art, 2026-06). Matches the field tests of 2026-10-13 to 10-17. Led to entry 3d-models.
- Sources: https://thethirdfloorinc.com/?p=76, https://caveacademy.com/wiki/post-production-assets/modelling/model-lods/, https://www.tripo3d.ai/blog/explore/hd-model-hero-asset-requirements-for-film-vfx, https://3dart.it/camera-projection-in-nuke, https://unity.com/blog/games/realizing-rapid-conceptual-design-with-kitbashing, https://radiancefields.com/jurassic-world-rebirth-and-gaussian-splatting, https://flick.art/blog/blender-ai-filmmaking, https://dev.epicgames.com/documentation/en-us/unreal-engine/unreal-vcam-virtual-camera-settings

### R-20261007-2 · 2026-10-07 · Field test: a real public building as eleven sets
- Track: practice · magnitude 0.6
- Eleven locations, 34 planned stills on a local image model, 16:9, one seed per set. The two off-wall shots rendered first (a reverse to the fireplace wall, an east-door shot) both came back as the establishing desk-and-windows view: the description named the desk and windows. Rewritten as per-wall strings for the re-render. Led to the `walls` field, `camera.faces` and entry wall-strings.

### R-20261007-1 · 2026-10-07 · Initial research
- Track: subject, tooling, practice, testing · magnitude n/a (creation)
- Subject: ground plans at 1/4 inch to 1 foot with a north arrow; overheads; wild and flyaway walls; virtual art departments and digital twins (filmlocal; howtofilmschool; ASC on The Book of Boba Fett; No Film School volume glossary).
- Tooling: no dedicated set or location bible skill found. Closest: DirectorSKILL (continuity bible with a location schema, MIT, about 179 stars), Storyboarder.ai location editor (a locked reference image and 4 angles per location), ComfyUI-qwenmultiangle (about 1.2k stars), ComfyUI_HYWorld2 (pano to views), pytorch360convert, preview360panorama.
- Practice: master plate first, location plate in every call, last frame carried forward; reference slots Veo 3.1 3, Runway Gen-4 1-3, Kling 3.0 4, MiniMax H3 1-5, Seedance 2.0 9 images; blockout as depth saved 7-8 tries per angle in one account; signage garbles, add text in post.
- Testing: WorldScore ranks 3D and photometric consistency (HunyuanWorld-Voyager first, 2025); no checker for set plates found, so the skill's check is a checklist plus the WALL diff.
- Sources: https://filmlocal.com/?p=1450172, https://higgsfield.ai/blog/consistent-characters-locations, https://hackernoon.com/every-ai-generated-shot-invents-its-own-light-heres-how-to-keep-lighting-consistent, https://huggingface.co/fal/Qwen-Image-Edit-2511-Multiple-Angles-LoRA, https://docs.worldlabs.ai/marble/export/gaussian-splat/index.md, https://github.com/Tencent-Hunyuan/HY-World-2.0, https://github.com/wuwangzhang1216/DirectorSKILL, https://help.storyboarder.ai/en/articles/14067900-how-to-create-consistent-locations-with-the-location-editor, https://arxiv.org/pdf/2506.04225
