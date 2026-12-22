# Research: cinewright-genvideo

Findings that back [SKILL.md](SKILL.md). Changes they caused are logged in [CHANGELOG.md](CHANGELOG.md); procedural lessons live in [LEARNINGS.md](LEARNINGS.md); test runs and their evidence in [TESTS.md](TESTS.md); schedule and state in `evergreen.json`. Protocol: [MAINTENANCE.md](MAINTENANCE.md).

Topic: AI video model prompting and compiling (Veo, Kling, Seedance, Runway, Luma, Wan, LTX-2, MiniMax H3, SANA-Video). Tier `fast`. Last refresh 2026-12-18.

## Current understanding

- Nine model cards, all re-checked from vendor pages on 2026-10-03 (R-20261003-2): Veo 3.1, Gemini Omni Flash, Kling 3.0, Seedance 2.5, Runway Gen-4.5, Luma Ray3.2, MiniMax H3, Wan 2.2, LTX-2.5. Sora 2 is shut down (no card).
- Each vendor has its own dialogue form: Veo `says:` with no quotes, Kling `Name (tone): line`, Seedance `{line}` in braces, H3 `(S1) says: <d>[English] line</d>`, LTX `says, "line"`. Omni has none documented. Runway, Luma and Wan make no sound at all.
- Multi-shot syntax differs too: Veo `[00:00-00:02]`, Omni `[0-3s]`, Kling `Shot 1,` with lengths in the settings, Seedance `Shot 1:`, H3 `[Shot 2] At 00:05.000, the camera cuts to`, LTX "A hard cut jumps to", Runway `[00:00 through 00:02]`.
- Local models add a frame grid and a size rule: H3 17k+5 (field notes), Wan 4n+1 at 16 fps with fixed sizes, LTX 8n+1 with multiples of 32.
- Veo 3.1 (checked 2026-10-03): Vertex GA IDs `veo-3.1-generate-001` and `-fast-` since 2025-11-17, retirement 2027-05-04 or later (moved, R-20261105-2); Gemini API preview IDs listed with earliest shutdown 2026-10-22 and `gemini-omni-1.2-flash` named as replacement. No Veo 4 on any Google page.
- Gemini Omni (checked 2026-12-18): `gemini-omni-1.2-flash` is the only current Omni; `gemini-omni-1.1-flash` shut down 2026-12-10 and its requests route to 1.2 (R-20261218-1). Never compile the 1.1 ID.
- Veo 3.1 numbers: 4/6/8 s, 720p/1080p/4k (1080p, 4k and refs force 8 s), 16:9 or 9:16, 24 fps, 1,024-token prompt cap, up to 3 asset refs, no style refs, seed uint32.
- Veo prompt form: cinematography, subject, action, context, style; audio in its own sentences; timestamp blocks `[00:00-00:02]` for several shots (blog only, not in the docs pages).
- Contested: dialogue syntax. The blog uses quotes, the Gemini API page speaker labels, the prompt guide a colon with no quotes. cinewright uses the prompt-guide form (newest page, updated 2026-10-01).
- Unverified: how to stop burnt-in subtitles. Google documents nothing; community advice is colon dialogue and negative-prompt nouns.

## Open questions

- Which IDs offer 4k on Vertex (GA or preview)? Google's pages disagree.
- Does `negativePrompt` still work on the Gemini API? It is missing from the current page.
- Omni dialogue syntax and seed support are undocumented; the first paid Omni take should settle the dialogue form.
- Kling 4.0 appears in a SourceForge listing with no date and no vendor page found (R-20261218-1); confirm on klingai.com before adding a card.
- PixVerse V7 (announced 2026-12-14/15, up to 60 s, 40 shots, 2K, audio) has no card; add one if a user renders with it.
- Seedance: the guide puts dialogue in braces, the API reference in quotes. Which one avoids burnt-in captions?

## Search plan

Four tracks; every refresh runs at least one query on each, scoped to the time since the last refresh.

Subject:

- `Veo 3.1 OR "Gemini Omni" video prompt guide changes <month> <year>`
- `Kling OR Seedance OR Runway video model release <month> <year>`

Tooling:

- `path:SKILL.md "video prompt"` on GitHub code search, sorted by recently updated; skills.sh weekly installs for `video prompt`
- `https://registry.modelcontextprotocol.io/v0/servers?search=video generation`
- Supersession sweep: `"video prompt" skill deprecated OR archived <year>`; archive flag on DirectorSKILL and smixs/visual-skills

Practice:

- `"prompt" Veo OR Kling consistency workflow site:reddit.com <month>`
- `site:simonwillison.net OR site:latent.space video model <year>`

Testing:

- `video generation prompt adherence benchmark <year>` (VBench-2.0, VideoScore2)
- `path:SKILL.md veo evals`

Best sources (primary first): Vendor docs and deprecation pages first (aistudio.google.com/docs/deprecations, Vertex model pages), vendor prompt guides second. Noisy: third-party Veo blogs and 'Veo 4' speculation.

## Findings log

Newest first. `Track` is subject, tooling, practice, or testing.

### R-20261222-1 · 2026-12-22 · Practice: worked examples in the prompt of hosted video models
- Summary: "Video models are in-context learners" (Google DeepMind, 2026-11-29) gives unmodified Omni 1.1 Flash and Seedance 2.5 finished examples beside a full text rule. On a colour change Omni cannot do from text, one example cut the error in 31 of 32 layouts on stills and, by our count of its Table 1, in 21 of 32 on one-second video: all 12 edit layouts gained, and 8 of the 9 that ended worse with four examples than with none asked the model to fill a blank region. Examples also made best-of-N sampling pay more, with the pick made against the true answer, so that is an upper bound.
- Limits: written by the maker of one of the two models; we found no control with a wrong or unrelated example, so part of the gain may come from any extra picture; no intervals in Table 1; Omni 1.2 not tested.
- Track: practice
- Sources: https://arxiv.org/abs/2611.40122, https://video-in-context-learning.github.io/
- Magnitude: minor
- Applied: references/worked-examples.md, a pointer in the Omni and Seedance cards

### R-20261214-1 · 2026-12-14 · Subject: SANA-Video 2.5 model card (text-only H3-format model)
- Summary: NVIDIA SANA-Video 2.5 (16.9B, released 2026-11-30, card updated 2026-12-15) generates 5, 10 or 15 s of 1344x768 video with stereo sound from text only. Its prompt is H3's three labelled fields with `[Shot N] At 00:05.000` cuts, so the H3 compile layout fits, minus reference tags and the frame grid. New card `sana-video-2-5` with durations snapped to 5/10/15 s. Upstream samples: subtitle-ban sentence in 4 of 4 with dialogue, H3's lips-closed clause in 0 of 7. Licence split: the HF card says Apache 2.0, NVIDIA's docs put the few-step model and audio VAE under the MiniMax H3 Community License (US, EU, UK, Korea excluded). Vendor memory: about 46 GB for 5 s; community block-swap nodes report 6.5 GB peak. No render here: weights not downloaded.
- Track: subject
- Sources: https://huggingface.co/Efficient-Large-Model/SANA-Video_2.5 ; https://github.com/NVlabs/Sana/blob/main/docs/sana_video25.md ; https://github.com/NVlabs/Sana/issues/619 (harvestwright: efficient-large-model-sana-video-2-5 https://huggingface.co/Efficient-Large-Model/SANA-Video_2.5 tier - 2026-12-14)
- Magnitude: minor (a new local model card; no default changes)

### R-20261218-1 · 2026-12-18 · Omni 1.1 shut down 2026-12-10 (not 12-03); other vendors quiet
- Summary: Google's deprecations table lists `gemini-omni-1.1-flash` (released 2026-08-27) with shutdown 2026-12-10 and replacement `gemini-omni-1.2-flash`: "Effective December 10, 2026, API requests to `gemini-omni-1.1-flash` route to `gemini-omni-1.2-flash`." The card said 2026-12-03 (the date in the 2026-11-05 page). The model page lists 1.2 as the only stable Omni, 1.1 deprecated, the flash preview shut down; no newer version; prices and limits unchanged (3-15 s, 360p-4k, $12/1M video output tokens). Veo 3.1 Gemini API previews stay shut down since 2026-10-22, replacement 1.2. Other models: one search found no December release from Kling, Seedance, Runway, Luma, Wan or LTX; PixVerse V7 announced 2026-12-14/15 (lead, no card); a Kling 4.0 listing without a date or vendor page (open question). Flagged by cinewright-curate R-20261218-1.
- Track: subject. Tooling, practice, testing: nothing new searched; this pass settled a flagged contradiction.
- Sources: https://aistudio.google.com/docs/deprecations, https://aistudio.google.com/docs/models/gemini-omni-flash; leads: https://magichour.ai/blog/ai-video-model-release-tracker-2026, https://sourceforge.net/software/product/Kling-4.0/
- Magnitude: 0.3 (a dated claim was wrong; the recommended model, 1.2, did not change)
- Applied: C-20261218-1

### R-20261212-1 · 2026-12-12 · Watch: MPEG Diffusion (mixed-resolution tokens for video DiTs)
- Summary: MPEG Diffusion (arXiv 2611.12069, Apache-2.0) lets a light head pick subject blocks to denoise at full resolution and the rest at half, saving tokens. Released for Wan2.1-T2V 14B (704x1280, low 352x640) and 1.3B (480x832, low 240x416) outside ComfyUI, with training scripts; an unofficial MiniMax H3 port exists (johndpope/MiniMax-H3-MPEG-Diffusion). Commenters hoped it fixes small faces on H3; one argues it cannot lift the model's own limits. Our route is H3 in ComfyUI, so nothing changes now. Watch for a ComfyUI node or an official H3 port; queue a 1.3B Wan test only if Wan becomes a route.
- Track: watch
- Sources: https://www.reddit.com/comments/1yib3nr/ ; https://arxiv.org/abs/2611.12069 (harvestwright: rd-mpeg-diffusion https://www.reddit.com/comments/1yib3nr/ tier - 2026-12-12)
- Magnitude: 0 (watch item)

### R-20261109-1 · 2026-11-09 · Tooling: IV Studio as an H3 reference app
- Summary: IV Studio 1.0 (MIT, hollisorg/iv-studio): lint.js and ranking.js are worth reading; lint rules adapted into cine.py compile (h3_lint), ranking into take-selection.md. H3 Recast (Bambushu, MIT) rules into minimax-h3.md, untested.
- Track: practice, tooling
- Sources: r/StableDiffusion 1xqfux1, https://github.com/hollisorg/iv-studio, https://github.com/Bambushu/h3-recast
- Magnitude: minor
- Applied: C-20261109-3

### R-20261105-2 · 2026-11-05 · Omni 1.2 Flash replaces 1.1; Veo Vertex end moved; Google docs moved
- Summary: `gemini-omni-1.2-flash` released 2026-11-05: 3-15 s by a `duration` parameter, lower prices, control tags deprecated, extended total 30 s. `gemini-omni-1.1-flash` routes to it from 2026-12-03. Veo 3.1 Vertex GA retirement is 2027-05-04 or later; `veo-3.1-lite-generate-001` is in preview with no refs. Gemini API docs now live at aistudio.google.com/docs. Web search found no third-party coverage of 1.2 yet; the vendor pages carry it. Still undocumented: Omni dialogue syntax in the part read, and whether numbered ref wording helps.
- Track: subject. Tooling, practice, testing: not searched, this pass settled a flagged contradiction.
- Sources: https://aistudio.google.com/docs/omni, https://aistudio.google.com/docs/models/gemini-omni-flash, https://aistudio.google.com/docs/deprecations, https://aistudio.google.com/docs/pricing, https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-versions, https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate
- Magnitude: 0.6
- Applied: C-20261105-3

### R-20261014-1 · 2026-10-14 · Practice: violence, fight LoRAs and the forced end frame on MiniMax H3
- Summary: See the movement skill's R-20261014-1 and ai-docs/research/2026-10-14-violence-healing-flight.md. For this skill: local H3 refuses nothing (hosted strips blood); Combat Base V2 versus Weapon Combat is unresolved; first/last-frame H3 overshoots and snaps onto its end frame.
- Track: practice
- Sources: https://huggingface.co/JOKER141/MiniMax-H3-Combat-Base-V2, https://huggingface.co/RunningHubAI/rh-v1-weapon-combat-lora, https://www.reddit.com/r/StableDiffusion/comments/1wtcitg/, https://www.reddit.com/r/StableDiffusion/comments/1wmhny6/
- Magnitude: minor
- Applied: C-20261014-1

### R-20261013-1 · 2026-10-13 · Practice: crowd prompting and subject limits
- Summary: Tiered crowds (hero, featured, groups), movement lanes, a stress ladder and per-frame scoring (seedance.tv crowd workflow, 2026-09-13); one reference per subject with a role, subject-count stability limits for Seedance (smixs visual-skills); no open model holds more than about 4 identities (Phantom); Kling 3.0 best crowd motion in one vendor test (Beeble).
- Track: practice
- Sources: https://www.seedance.tv/blog/comfyui-crowd-video-workflow, https://github.com/smixs/visual-skills, https://beeble.ai/blog/canvas-tutorial-crowd-vfx, https://github.com/HKUDS/ViMax, ai-docs/research/2026-10-13-battle-crowd-compositing.md
- Magnitude: minor
- Applied: C-20261013-1

### R-20261003-2 · 2026-10-03 · Every model re-verified from vendor docs (S2)
- Summary: four subagents read the vendor pages; full notes are in the repo's ai-docs/research/2026-10-03-s2-model-verification.md. Corrections to the S1 brief: Luma's API model is ray-3.2 (Ray3 and 3.14 have no API ID); LTX-2.5 is current; Wan 2.2 has no first/last-frame or VACE (2.1 only); Seedance 2.5 is live; Seedance tags have a space (`@Image 1`); H3's official form uses labelled fields and `with small amplitude at slow speed`, and the guide does not mention the old bracket camera syntax.
- Track: subject
- Sources: model card `sources` lists (veo-3-1, gemini-omni, kling-3, seedance-2-5, runway-gen-4-5, luma-ray-3-2, minimax-h3, wan-2-2, ltx-2)
- Magnitude: 0.6 (several brief claims wrong)
- Applied: C-20261003-2

### R-20261003-1 · 2026-10-03 · Initial research
- Summary: Veo 3.1 re-checked from Google pages for the model card: IDs and dates, durations, sizes, refs, timestamps, dialogue forms (subject). Tooling: no competitor compiles one card into several models' syntax. Practice: community subtitle workarounds, marked unverified. Testing: compile output is checked by the identity-verbatim guard and by tests.
- Track: subject
- Sources: https://ai.google.dev/gemini-api/docs/veo, https://ai.google.dev/gemini-api/docs/deprecations, https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate, https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-veo-3-1
- Magnitude: n/a (initial)
- Applied: C-20261003-1

### R-20261221-1 · 2026-12-21 · Seedance 2.6: native 4K, same reference limits as 2.5
- Summary: Announced 2026-12-16. 4 to 30 s, 720p, 1080p or native 4K at 24 fps, synchronized audio, up to 30 images, 10 videos and 10 audio clips per request, editing and extension by prompt. The gains over 2.5 in fast action and prompt following are the vendor's words. Open: ModelArk id, price, and whether the 2.5 prompt format carries over.
- Track: subject
- Sources: https://github.com/Comfy-Org/docs/commit/ef590450a24b82bfb8179684eb1cb1b75a69dde4
- Magnitude: minor
- Applied: seedance-2-5 card, Numbers
