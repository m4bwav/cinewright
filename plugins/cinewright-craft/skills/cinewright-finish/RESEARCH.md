# Research: cinewright-finish

Findings that back [SKILL.md](SKILL.md). Changes they caused are logged in [CHANGELOG.md](CHANGELOG.md); procedural lessons live in [LEARNINGS.md](LEARNINGS.md); test runs and their evidence in [TESTS.md](TESTS.md); schedule and state in `evergreen.json`. Protocol: [MAINTENANCE.md](MAINTENANCE.md).

Topic: Color grading and VFX finishing for AI video: grade order, color spaces and delivery, crop to the film's frame, day for night, crowd multiplication, compositing and cleanup, upscale and interpolation. Tier `moderate`. Last refresh 2026-12-22; next due in `evergreen.json`.

## Current understanding

- Settled (craft): grade order correct, balance, match, look; ASC CDL; day-for-night method; the compositing match list (Van Hurkman 2014, ASC Manual 2022, VES Handbook 2020, Brinkmann 2008).
- Settled (standards, checked 2026-10-04): BT.1886 gamma 2.4 (2011), BT.2100-3 current (02/2025), ACES 2 released 2025 with ACEScct as the grading encoding, DCI direct-view SDR 48 cd/m² (addendum v1.1, 2023).
- Settled (runtime, 2026-10-04): generated clips are display-referred 8-bit and can carry an sRGB transfer tag; ffmpeg 9 keeps a frame's tag over `-color_trc`, `setparams` replaces it.
- Settled (measured here, 2026-11): SeedVR2 for finals and RTX VSR for drafts; motion interpolation, not duplication, from 16 to 24 fps (FILM and mci about equal); the LTX-2.3 outpaint route keeps the centre at 35 dB.
- Moving fast: models that do one finishing job. Lightricks has an open LTX-2.5 adapter for each (matte, empty plate, HDR, night, detail) and sells most of them by the second; Runway sells SDR to HDR. Entry finishing-models holds limits and prices; entry mattes-and-removal has the open keyer, the background removers and the two H3 add-ons that take things out of a shot.
- Settled (one benchmark, 2026-12): generative passes add up. Brightness falls and artifacts grow with each edit of an edited clip.
- Unverified: the main DCI spec's 14 fL figure and SMPTE ST 2084's contents beyond its title (both paywalled); every LTX-2.5 adapter, Runway Ruby, the newer upscalers, CorridorKey 2.0 and the H3 removal tools on our own takes.

## Open questions

- Which upscalers keep identity on generated faces? Test on the first 1080p delivery: SeedVR2 against Kandinsky VSR 2.0 and SparkVSR with two corrected keyframes, same shot.
- Can a generated subject on green be keyed cleanly, or does the model light the subject green? One card on a green background, CorridorKey 2.0 with a first-frame hint.
- Does Alpha Gen beat tracked masks plus a soft-edge matte (entry crowd-multiplication) on hair and smoke? One shot, same background.
- Does an HDR conversion of an 8-bit generated clip hold in a dark gradient, or does the banding survive? Runway Ruby against LTX-2.5 SDR To HDR on one night shot.
- Does the 2.39 composition sentence keep heads inside the crop (cinewright-camera's open question)? Check on the first render with a frame_aspect.

## Search plan

Four tracks; every refresh runs at least one query on each, scoped to the time since the last refresh.

Subject:

- `color grading order correction balance match look <year>`
- `ACES 2 release notes output transforms <year>`; https://github.com/AcademySoftwareFoundation/OpenColorIO/releases

Tooling:

- `path:SKILL.md "color grading"` on GitHub code search; skills.sh weekly installs for `color grading`
- `https://registry.modelcontextprotocol.io/v0/servers?search=video%20grading`
- Most liked models made since the last refresh, per task (video-to-video, image-segmentation, mask-generation, image-to-image): `https://huggingface.co/api/models?filter=<task>&sort=likes&direction=-1&limit=100`, then keep the new ones by `createdAt`. Keyword searches missed the most used new keyer, matte and upscaler models in December 2026.
- Pages that list changes: https://docs.ltx.io/changelog/llms.txt, https://docs.dev.runwayml.com/changelog.md, https://ffmpeg.org/index.html#news, https://huggingface.co/Lightricks
- GitHub: ByteDance-Seed/SeedVR, numz/ComfyUI-SeedVR2_VideoUpscaler, OpenImagingLab/FlashVSR_Plus, taco-group/SparkVSR, hzwer/Practical-RIFE (release or last push)

Practice:

- `AI video upscale interpolation workflow <month> <year>`
- `AI generated video color grade compositing crowd <year>`
- Official forums and discussion pages: https://community.acescentral.com/, https://github.com/AcademySoftwareFoundation/OpenColorIO/discussions, https://github.com/numz/ComfyUI-SeedVR2_VideoUpscaler/discussions, https://huggingface.co/Lightricks/LTX-2.5/discussions, https://forum.comfy.org/, https://forum.doom9.org/. The Blackmagic and Avid forums refuse automated reads (403): open them in a browser.

Testing:

- `video quality metric upscaling interpolation benchmark <year>`; `multi-turn video editing degradation benchmark <year>`
- `path:SKILL.md ffmpeg color evals`

Best sources (primary first): ACES documentation (acescentral); ITU-R BT.1886 and BT.2100; Van Hurkman, Color Correction Handbook; VES Handbook; Brinkmann; the ffmpeg filter documentation. Noisy: LUT packs sold as looks.

## Findings log

Newest first. `Track` is subject, tooling, practice, or testing.

### R-20261222-1 · 2026-12-22 · A model for each finishing job: the LTX-2.5 adapters and their hosted versions
- Summary: Since September 2026 Lightricks has published open adapters on LTX-2.5 for mattes, empty plates, SDR to HDR, day to night, detail at 4K, and a clay-to-render step (cinewright-sets). Most also run as hosted endpoints billed by the second. In November the hosted matte came out, and in December rough masks on up to 5 frames that choose its subject. Runway's Ruby converts SDR to HDR and states that it keeps the source's pixels; Kling 4.0 generates 10-bit HDR directly. The skill had no route for a soft matte without a green screen, an empty plate from a moving shot, or HDR from a generated clip. Nothing was run here.
- Track: tooling
- Sources: https://docs.ltx.io/open-source-model/vfx-post-production/overview, https://docs.ltx.io/pricing, https://docs.ltx.io/changelog/llms.txt, https://huggingface.co/Lightricks, https://github.com/Lightricks/LTX-2/blob/main/LICENSE-2_x, https://docs.dev.runwayml.com/api, https://kling.ai/document-api/api/usage-guide/kling-4-0.md
- Magnitude: 0.45
- Applied: C-20261222-1; event 2027-01-01 (the hosted HDR price doubles)

### R-20261222-2 · 2026-12-22 · Upscalers and interpolators: what is maintained
- Summary: ByteDance has published nothing after SeedVR2; its ComfyUI node is still at 2.5.23 and active (newer models from others: R-20261222-5). New beside it: SparkVSR (Apache-2.0, ECCV 2026), which carries a few corrected keyframes through a clip, and FlashVSR+ (Apache-2.0, October 2026), one step and no tiles at 4K on a 24 GB card. Google's FILM repository is archived, while ComfyUI ships FILM and RIFE 4.26 weights for its own nodes. ffmpeg 9.1 (2026-11-20) adds a GPU frame-rate filter for NVIDIA cards (`fruc_vulkan`); `minterpolate` has only bug fixes.
- Track: tooling
- Sources: https://github.com/numz/ComfyUI-SeedVR2_VideoUpscaler, https://github.com/taco-group/SparkVSR, https://github.com/OpenImagingLab/FlashVSR_Plus, https://github.com/google-research/frame-interpolation, https://huggingface.co/Comfy-Org/Frame-Interpolation, https://ffmpeg.org/index.html#news
- Magnitude: 0.25
- Applied: C-20261222-2

### R-20261222-5 · 2026-12-22 · Keying, cutting out, taking people out, and three more upscalers
- Summary: A scan of the most liked new models per task found what the keyword searches had missed. CorridorKey 2.0 (October 2026, a film studio's own keyer, 2,400 stars) keys green and blue screens at the clip's size with EXR output and runs on 4 GB. BEN3 (MIT, December) and BiRefNet-V2 (MIT, native in ComfyUI since 0.48.0) cut stills and single frames. Two add-ons for MiniMax H3 take a person out of a shot or let you move and delete layers and fill the holes. Upscalers: Kandinsky VSR 2.0 (MIT), and for H3 clips Open-H3-Regenerate-2K and TaoMate-RefVSR, which uses reference photos. ObsSplat (Apache-2.0, 20 million parameters, camera footage) is a lead only. Limits are the makers' own; nothing was run here.
- Track: tooling, practice
- Sources: https://github.com/nikopueringer/CorridorKey2.0, https://huggingface.co/PramaLLC/BEN3, https://github.com/ZhengPeng7/BiRefNet-V2, https://huggingface.co/akatz-ai/MiniMax-H3-Person-Remover-LoRA, https://huggingface.co/VoidEclipseAI/MiniMax-H3-ReFrame-VideoInpainting-LoRA, https://huggingface.co/kandinskylab/Kandinsky-6.0-VSR-2.0-distilled2steps-Diffusers, https://huggingface.co/Efficient-Large-Model/Open-H3-Regenerate-2K, https://huggingface.co/TaoLiveAIGC/TaoMate-RefVSR, https://huggingface.co/LatrixLabs/obs-splat
- Magnitude: 0.4
- Applied: C-20261222-4

### R-20261222-3 · 2026-12-22 · Repeated generative edits wear a clip down; repair the region, not the shot
- Summary: MTVEdit-Bench ran 350 chains of five and ten edits: brightness loss and artifacts build up from edit to edit, even when the model is told to leave the clip alone, and single-edit tests miss it. ArtiFix finds the faulty region, inpaints only that with a cutout of the original object, and ranked first with viewers for both the repair and what it left alone.
- Track: practice, testing
- Sources: https://arxiv.org/abs/2612.20174, https://arxiv.org/abs/2611.40165
- Magnitude: 0.3
- Applied: C-20261222-3

### R-20261222-4 · 2026-12-22 · Colour standards: no change
- Summary: ACES 2.0 (April 2025) is still current, and its repositories moved to the aces-aswf organisation. A reference library for ACES metadata files was announced on 2026-12-02. OpenColorIO is at 2.6.0. BT.1886 and BT.2100-3 stand. Skills and servers for grading exist (davinci-resolve-mcp, MIT, which needs Resolve Studio for its full route; ffmpeg-skill, MIT); none grades by eye.
- Track: subject, tooling
- Sources: https://community.acescentral.com/t/6091, https://github.com/AcademySoftwareFoundation/OpenColorIO/releases, https://github.com/samuelgursky/davinci-resolve-mcp, https://github.com/kajisho5/ffmpeg-skill
- Magnitude: 0
- Applied: none

### R-20261113-1 · 2026-11-13 · Matching card, natural-edge joins, contact surfaces (Filming the Fantastic)
- Summary: Four lines: one matching card shared by every part, joins on natural edges, contact surfaces generated with the subject, post rotation only under a soft or agreeing key. Book rule, unverified.
- Track: subject
- Sources: Filming the Fantastic: A Guide to Visual Effects Cinematography (Mark Sawicki, 2nd ed.) (paraphrased; no text copied)
- Magnitude: 0.1
- Applied: C-20261113-2

### R-20261109-1 · 2026-11-09 · Subject: depth-controlled background swap
- Summary: KESHIKI (GPL-3.0, idea only): depth-controlled background swap with refine-details, a route to watch; its light-wrap step went into shot-matching.md.
- Track: practice, tooling
- Sources: r/comfyui 1xnm2tl
- Magnitude: minor
- Applied: C-20261109-2

### R-20261013-1 · 2026-10-13 · Subject: alpha generation, tracked masks, whole-frame unify
- Summary: Wan-Alpha generates RGBA video in ComfyUI (text-to-video, Wan 2.1 14B); SAM 3.1 Multiplex tracks many objects with shared memory; MatAnyone 2 is the current soft-edge video matting; per-frame matting flickers. Relight the merged frame, not the layer (Beeble crowd tutorial). GenCompositor needs 40 GB+ and HarmoVid has no code: not usable on consumer cards.
- Track: subject
- Sources: https://docs.comfy.org/tutorials/video/wan/wan-alpha, https://docs.comfy.org/tutorials/utility/video-segment-sam3, https://arxiv.org/abs/2512.11782, https://beeble.ai/blog/canvas-tutorial-crowd-vfx, https://github.com/TencentARC/GenCompositor, ai-docs/research/2026-10-13-battle-crowd-compositing.md
- Magnitude: minor
- Applied: C-20261013-1

### R-20261004-1 · 2026-10-04 · Initial research
- Summary: Built from the research brief §3 color, finishing and VFX rows (subject), ACES 2 and ACEScct pages, ITU BT.1886 and BT.2100 pages, the DCI direct-view addendum and the ffmpeg filter documentation (checked this session by a research pass), the S5 exit check on the S2 render (practice: signalstats per shot, balance by linear luma maps, sRGB transfer tag replaced with setparams), and TESTING.md (testing: probe tags, qc spec and a contact sheet are checkable).
- Track: subject
- Sources: https://docs.acescentral.com/background/about-aces-2/, https://www.itu.int/rec/R-REC-BT.1886, https://www.itu.int/rec/R-REC-BT.2100, https://ffmpeg.org/ffmpeg-filters.html
- Magnitude: n/a (initial)
- Applied: C-20261004-1
