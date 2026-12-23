# Research: cinewright-genvideo

Findings that back [SKILL.md](SKILL.md). Changes they caused are logged in [CHANGELOG.md](CHANGELOG.md); procedural lessons live in [LEARNINGS.md](LEARNINGS.md); test runs and their evidence in [TESTS.md](TESTS.md); schedule and state in `evergreen.json`. Protocol: [MAINTENANCE.md](MAINTENANCE.md).

Topic: AI video model prompting, compiling and choosing (Veo, Gemini Omni, Kling, Seedance, Muse Video, PixVerse, HappyWan, Runway, Luma, MiniMax H3, Wan, LTX-2.5, SANA-Video). Tier `fast`. Last refresh 2026-12-22, all four tracks.

## Current understanding

As of 2026-12-22. The cards hold the numbers; this is what they add up to.

- 14 model keys. Hosted: Muse Video 2, PixVerse V7, HappyWan, Kling 4.0 (and 3.0, for Motion Control), Seedance 2.5 and 2.6, Gemini Omni 1.2, Veo 3.1 (Google Cloud only), Runway Gen-4.5, Luma Ray3.2. Open weights: MiniMax H3, LTX-2.5, Wan 2.2, SANA-Video 2.5. Sora 2 is shut down, and no Google page names a Veo 4.
- Rights come before quality. H3's open weights, and the films made with them, are barred from the USA, the EU, the UK and South Korea without a permit (R-20261222-2). LTX-2.5 needs a paid licence from 10 million USD of yearly revenue (R-20261222-3).
- One generation now lasts 30 s on Kling 4.0, Seedance and Muse, 45 s on HappyWan and 60 s on PixVerse. About 10 s still looks best and follows the prompt best, by Meta's own tests.
- The hosted models of late 2026 work alike: 10 to 50 pictures, some videos and voice samples, each called by a tag and given a job. They add music, subtitles and cuts unless the prompt says no.
- Dialogue. In quotes with the manner first: Kling 4.0, Muse, PixVerse, HappyWan, LTX-2.5. Veo: `says:` without quotes. Kling 3.0: `Name (tone): line`. Seedance: `{line}`. H3 and SANA-Video: `(S1) says: <d>[English] line</d>`. Omni documents speech only for extension turns. Runway, Luma and Wan 2.2 make no sound.
- Several shots in one generation. Kling 4.0 `0-4s:`, PixVerse `0-3 s:`, HappyWan `Shot 1 (00:00-00:06):`, Muse a numbered list after `Shot by shot:`, Seedance `Shot 1:`, Veo `[00:00-00:02]`, Omni `[0-3s]`, H3 and SANA-Video `[Shot 2] At 00:05.000, the camera cuts to`, LTX-2.5 "A hard cut jumps to", Runway `[00:00 through 00:02]`, Kling 3.0 `Shot 1,` with lengths in the settings.
- Local models add a frame grid and a size rule: H3 17k+5, Wan 4n+1 at 16 fps with fixed sizes, LTX 8n+1 with multiples of 32.
- No maker and no board has tested one cast over twenty shots. The choice of a model for a film with a returning cast rests on single clips.
- Unverified: how to stop burnt-in subtitles on Veo. Google documents nothing.

## Open questions

- Which model holds one cast best over twenty shots: Muse, PixVerse, HappyWan or Kling 4.0? A comparison costs money and needs the user's go.
- Omni: does `Name says: "line"` speak on a new generation? Google documents speech only for extension turns.
- Veo 3.1 Fast at 4K, and paying as you go: the model page lists neither, the price page has prices per second.
- PixVerse V7: the overview page says 1-60 s and no request from audio alone; the endpoint pages say 3-60 s and allow it.
- Luma: one passage of the guide allows HDR in a 10 s clip with keyframes, the table further down refuses it.
- Seedance 2.6 was on no board on 2026-12-22, and 2.6 flash has a price but cannot be called yet.
- What does MiniMax ask for a permit, and how long does it take? The pages read give a form and no terms.
- Do the December models give each voice to the right person? The one test (R-20261222-8) used older versions.

## Search plan

Four tracks; every refresh runs at least one query on each, scoped to the time since the last refresh. Lists and makers' pages come first: on 2026-12-22 the three leaders of one board had no card here, because earlier passes had searched by name.

Subject:

- Hugging Face, most liked and trending: `https://huggingface.co/models?pipeline_tag=text-to-video&sort=likes`, the same with `sort=trending`, and both for `image-to-video`
- Boards, for names without a card: Artificial Analysis from text and from a picture, Arena from text
- Makers' pages, linked in each card's `sources`: change logs, model lists, price pages. Kling's need the `/api/` path or the `.md` ending, otherwise they are empty shells
- Then by name: `Kling OR Seedance OR Runway OR PixVerse video model release <month> <year>`

Tooling:

- `path:SKILL.md "video prompt"` on GitHub code search, sorted by recently updated; skills.sh weekly installs for `video prompt`
- Read again: LearnPrompt/awesome-seedance, Square-Zero-Labs/video-prompting-skill, svenkatreddy/universal-video-skills
- `https://registry.modelcontextprotocol.io/v0/servers?search=video generation`
- Supersession sweep: archive flag on DirectorSKILL and smixs/visual-skills

Practice:

- Makers' guides written for agents; Meta's for Muse Video 2 is the best so far
- `"prompt" Veo OR Kling consistency workflow site:reddit.com <month>`; Hacker News by model name
- `site:simonwillison.net OR site:latent.space video model <year>`

Testing:

- arXiv, newest first: `audio-video generation benchmark`, `multi-shot consistency benchmark`
- `path:SKILL.md veo evals`

Best sources: makers' model, price and deprecation pages, then their prompt guides, then the licence file in the model's own repository. Noisy: third-party Veo blogs, 'Veo 4' speculation, resellers' pages (they give dates and limits of their own).

## Findings log

Newest first. `Track` is subject, tooling, practice, or testing.

### R-20261223-2 · 2026-12-23 · Practice: the host sets the price, not only the model
- Summary: the nine cards with a price, against a reseller's list of 201 video models: other hosts ask 0.55 to 2.4 times the maker's price (one figure at 0.2 is not confirmed). fal sells HappyWan at half price until 2027-01-14. That list gives one figure per size and hides offers that end, regions, the silent rate (Veo 3.1 at 0.20) and longer clips (a 10 s Luma clip costs three times a 5 s one), so read the host's page.
- Track: practice
- Sources: https://videorouter.sh/pricing-index.json (reseller), https://github.com/synvia-corp/Awesome-AI-Video-Models, https://fal.ai/models/bytedance/seedance-2.5/text-to-video, https://fal.ai/models/alibaba/happy-wan/text-to-video
- Magnitude: minor
- Applied: references/model-choice.md

### R-20261222-9 · 2026-12-22 · Practice: worked examples in the prompt of hosted video models
- Summary: "Video models are in-context learners" (Google DeepMind, 2026-11-29) gives unmodified Omni 1.1 Flash and Seedance 2.5 finished examples beside a full text rule. On a colour change Omni cannot do from text, one example cut the error in 31 of 32 layouts on stills and, by our count of its Table 1, in 21 of 32 on one-second video: all 12 edit layouts gained, and 8 of the 9 that ended worse with four examples than with none asked the model to fill a blank region. Examples also made best-of-N sampling pay more, with the pick made against the true answer, so that is an upper bound.
- Limits: written by the maker of one of the two models; we found no control with a wrong or unrelated example, so part of the gain may come from any extra picture; no intervals in Table 1; Omni 1.2 not tested.
- Track: practice
- Sources: https://arxiv.org/abs/2611.40122, https://video-in-context-learning.github.io/
- Magnitude: minor
- Applied: references/worked-examples.md, a pointer in the Omni and Seedance cards

### R-20261222-8 · 2026-12-22 · Testing: the wrong mouth speaks, and sounds miss the action
- Summary: HAVABench (2026-12-15; 20 measures, 1,328 prompts, older versions) scores each voice belonging to the right visible person at best 58.3 of 100 (Seedance 2.0), then Wan 2.7 41.7, Veo 3.1 Fast 25.0, LTX-2.3 9.4. Sounds that match the action reach 16.7 at best. All measures together: Seedance 2.0 79.2, Veo 3.1 Fast 73.3, Wan 2.7 60.4, LTX-2.3 40.5. The hosted models ran on small sets, and the automatic judge agreed with people on 43 of 80 items, so only the direction counts. To watch: CineDive (arXiv 2612.23824), several shots from references.
- Track: testing
- Sources: https://arxiv.org/abs/2612.24081, https://arxiv.org/abs/2612.23824
- Magnitude: 0.3
- Applied: C-20261222-3

### R-20261222-7 · 2026-12-22 · Practice: rules for long takes and for references
- Summary: Meta publishes tested practice for Muse Video 2: when to split, how to repair a weak second half, how to extend, a sheet instead of one photo, one speaker per clip. Kling's guide, Seedance's guide and the awesome-seedance templates agree on references: give each a job, say what to take and what must not carry over (background, pose, light, lettering), name garments one by one. *Boss*, a 77-minute film, was cut from 15 s Seedance 2.0 clips that each start from a picture, with sheets for every character, prop and place. A consistency benchmark (arXiv 2605.15199) points the same way, to a stored record per person, object and setting; light and background objects still drift. One Hacker News thread on Muse held no usable practice.
- Track: practice
- Sources: https://dev.meta.ai/docs/skills/muse-video-2-guide.md, https://kling.ai/document-api/api/usage-guide/kling-4-0-prompt-guide.md, https://docs.byteplus.com/en/docs/modelark/seedance-2-5-prompt-guide, https://github.com/LearnPrompt/awesome-seedance, https://spectrum.ieee.org/ai-movie-seedance-sora-films, https://arxiv.org/abs/2605.15199, https://news.ycombinator.com/item?id=50960160
- Magnitude: 0.4
- Applied: C-20261222-1, C-20261222-3

### R-20261222-6 · 2026-12-22 · Tooling: one collection re-runs its prompts, and nobody else compiles a card
- Summary: LearnPrompt/awesome-seedance (MIT, 2,897 stars) holds 1,175 checked cases and re-ran 494 Seedance prompts unchanged on a second model: 363 came out alike, 123 worse, 8 failed. The quarter that suffers is what a compile step per model is for. Square-Zero-Labs/video-prompting-skill (Apache-2.0) and svenkatreddy/universal-video-skills (MIT) also keep one guide per model; neither compiles a card or checks that an identity string arrived word for word. DirectorSKILL and smixs/visual-skills are not archived. The MCP registry lists paid wrappers only. Nothing installed.
- Track: tooling
- Sources: https://github.com/LearnPrompt/awesome-seedance, https://github.com/Square-Zero-Labs/video-prompting-skill, https://github.com/svenkatreddy/universal-video-skills, GitHub API and https://registry.modelcontextprotocol.io on 2026-12-22
- Magnitude: 0.1
- Applied: none

### R-20261222-5 · 2026-12-22 · Subject: Google, Runway, Luma and Wan read again; the Wan card was wrong
- Summary: Wan 2.2 does have first and last frame (ComfyUI's own template) and control inputs (Alibaba PAI's VACE-Fun, Animate-2); the card had said 2.1 only. Veo 3.1 is sold on Google Cloud alone; prices re-read there, Fast and silent rates added. Omni 1.2 stays the newest Omni; speech is documented only for extension turns, and it edits no voices. Runway's own newest is still Gen-4.5; Gen-3 Alpha Turbo and Gen-4 Aleph are gone, Aleph 2.0 edits. Luma's `ray-3.2` pins up to 64 pictures along a clip and is priced in credits. Read and left without a card: xAI `grok-imagine-video-1.5` (1-15 s, up to 1080p, 14 reference pictures at 720p).
- Track: subject
- Sources: https://docs.comfy.org/tutorials/video/wan/wan2_2, https://huggingface.co/alibaba-pai/Wan2.2-VACE-Fun-A14B, https://huggingface.co/Wan-AI/Wan2.2-Animate-2-14B, https://cloud.google.com/model-garden/pricing, https://aistudio.google.com/docs/omni, https://docs.dev.runwayml.com/changelog.md, https://docs.agents.lumalabs.ai/guides/videos/generation, https://docs.agents.lumalabs.ai/guides/pricing
- Magnitude: 0.4
- Applied: C-20261222-6

### R-20261222-4 · 2026-12-22 · Subject: lists and boards, and what got no card
- Summary: Hugging Face, most liked: LTX-2.5 (16,720), MiniMax-H3 (7,602); no open Wan base newer than 2.2. Artificial Analysis, from text: Muse 1260, PixVerse V7 1208, HappyWan 1197, H3 1161, Seedance 2.5 1151, Kling 4.0 1142, Veo 3.1 961. Arena: Muse 1612, Omni 1.2 1539, Kling 4.0 1507, Seedance 2.5 1487. No card for MAGI-2 (Apache-2.0, but eight datacentre cards for 10 s), nor for Agnes 3.0, Utopai X, FLUX 3 Max, Hyperflow, HeyGen Video 1, SkyReels V4 and Grok Imagine 1.5: none scores above the three leaders. Write one when a user renders with it.
- Track: subject
- Sources: https://huggingface.co/models?pipeline_tag=text-to-video&sort=likes, https://artificialanalysis.ai/video/leaderboard/text-to-video, https://artificialanalysis.ai/video/leaderboard/image-to-video, https://arena.ai/leaderboard/text-to-video, https://huggingface.co/sand-ai/MAGI-2-preview
- Magnitude: 0.4
- Applied: C-20261222-3

### R-20261222-3 · 2026-12-22 · Subject: the LTX-2.x licence has an income limit, and LTX-2.5 has its own adapters
- Summary: the card said that commercial use is free. The licence (August 11, 2026, amended November 11, 2026) grants it, "provided however, that Entities with annual revenues of at least $10,000,000 (the "Commercial Entities") are required to obtain a paid license for any use" (section 2.1). Companies under common control count together (1.6). Such a company also needs its own paid licence for a LoRA somebody else trained (3.5). Lightricks "claims no rights in the Output" (5). Watermark and provenance functions must stay on (6), and published output must be called machine generated (Attachment A, 5). Hosted lengths and prices re-read. The maker's adapter list for 2.5, and the ones that still need a 2.3 file, are in the new entry `ltx-adapters`.
- Track: subject
- Sources: https://raw.githubusercontent.com/Lightricks/LTX-2/main/LICENSE-2_x, https://docs.ltx.io/pricing, https://docs.ltx.io/open-source-model/integration-tools/ic-lo-ra-adapters
- Magnitude: 0.6 (a wrong licence statement)
- Applied: C-20261222-4

### R-20261222-2 · 2026-12-22 · Subject: MiniMax H3, who may use it and where its films may go
- Summary: read in the licence file itself, "MiniMax H3 COMMUNITY LICENSE AGREEMENT", license date August 2, 2026. The card had the four excluded markets in its frontmatter only and did not say that the ban covers the films.
- Territory, clause I.3: "“Applicable Territory” means worldwide, excluding the Excluded Territories." Clause I.5: "“Excluded Territories” means the European Union, the United Kingdom, the Republic of Korea and the United States of America." Clause II grants its rights "Solely within the Applicable Territory".
- Output, clause V.4: "You may not use, reproduce, modify, distribute, or display the MiniMax H3 Works or any of their Outputs or results outside the Applicable Territory. Any such use outside the Applicable Territory is not authorized by this Agreement." Clause I.12: "“Output” means any result of operating or otherwise using MiniMax H3 or any Model Derivatives (including through Hosted Services)." Exhibit A, item 1, forbids "Use outside the Applicable Territory" for the model, its derivatives "or any Output".
- Derivatives, clause I.11: every modification, every work based on the model, and models distilled from it. That takes in LoRAs and merges.
- The way in, clause II: anyone in the excluded places may "contact us about obtaining a license"; the form is https://platform.minimax.io/h3-license. MiniMax's Q&A says of its own service: "API: Globally available with built-in safeguards and responsible-use controls."
- Everywhere else: written authorization above 20 million USD of yearly revenue (IV.1), the name "MiniMax H3" in the interface of a commercial product (IV.2), no training of other models on the output (V.3), a clear machine-generated notice on anything public (Exhibit A, 12). "MiniMax claims no rights over the Outputs you generate." (VI.4)
- MiniMax H3 Image has a licence of its own (November 10, 2026) with the same I.5 and V.4. Its IV.1 asks for authorization above 1 million USD of yearly revenue, and from anyone who hosts it for others.
- A reading, not legal advice: a finished film is a result of using the model, so V.4 covers it. Open: clips from another company's hosted copy. I.8 and I.12 point to the same ban; MiniMax's own API is the only service its pages call globally available.
- Track: subject
- Sources: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE, https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/docs/QA-about-License.md, https://huggingface.co/MiniMaxAI/MiniMax-H3-Image/blob/main/LICENSE
- Magnitude: 0.6 (what the card left out decides whether a film may be shown)
- Applied: C-20261222-5

### R-20261222-1 · 2026-12-22 · Subject: four hosted models that had no card, and Kling 4.0 is current
- Summary: the open question of 2026-12-18 is settled: Kling 4.0 has been in Kling's API since 2026-10-28, 4.0 Flash since 11-04, 4K and HDR since 11-19, and 4.5 Preview in beta since 12-15 (30-45 s). Muse Video 2 (Meta, on sale since 2026-12-16), PixVerse V7 (guide of 2026-12-13) and HappyWan (Alibaba, pages of 12-11 to 12-21) are new. All four make sound, take 10 to 50 pictures and can cut inside one generation. Seedance 2.6 has an id and prices, and ByteDance's page keeps the 2.5 prompt form, dialogue in braces included, which settles braces against quotes. Hosted H3 has five ids with prices. Every price, length, size and id on these cards was found again on the page that the card names behind the source; where a page is silent or two pages disagree, the card says so.
- Track: subject
- Sources: https://kling.ai/document-api/updates/api.md, https://dev.meta.ai/docs/muse-video.md, https://docs.platform.pixverse.ai/text-to-video-13016634e0.md, https://www.alibabacloud.com/help/en/model-studio/happywan-video-generation-api-reference, https://docs.byteplus.com/en/docs/modelark/seedance-2-6, https://platform.minimax.io/docs/guides/pricing-paygo.md
- Magnitude: 0.6 (the three leading models were missing, and key `kling` compiled for the old version)
- Applied: C-20261222-1, C-20261222-2, C-20261222-3

### R-20261221-1 · 2026-12-21 · Seedance 2.6: native 4K, same reference limits as 2.5
- Summary: Announced 2026-12-16. 4 to 30 s, 720p, 1080p or native 4K at 24 fps, synchronized audio, up to 30 images, 10 videos and 10 audio clips per request, editing and extension by prompt. The gains over 2.5 in fast action and prompt following are the vendor's words. Open: ModelArk id, price, and whether the 2.5 prompt format carries over.
- Track: subject
- Sources: https://github.com/Comfy-Org/docs/commit/ef590450a24b82bfb8179684eb1cb1b75a69dde4
- Magnitude: minor
- Applied: seedance-2-5 card, Numbers

### R-20261218-1 · 2026-12-18 · Omni 1.1 shut down 2026-12-10 (not 12-03); other vendors quiet
- Summary: Google's deprecations table lists `gemini-omni-1.1-flash` (released 2026-08-27) with shutdown 2026-12-10 and replacement `gemini-omni-1.2-flash`: "Effective December 10, 2026, API requests to `gemini-omni-1.1-flash` route to `gemini-omni-1.2-flash`." The card said 2026-12-03 (the date in the 2026-11-05 page). The model page lists 1.2 as the only stable Omni, 1.1 deprecated, the flash preview shut down; no newer version; prices and limits unchanged (3-15 s, 360p-4k, $12/1M video output tokens). Veo 3.1 Gemini API previews stay shut down since 2026-10-22, replacement 1.2. Other models: one search found no December release from Kling, Seedance, Runway, Luma, Wan or LTX; PixVerse V7 announced 2026-12-14/15 (lead, no card); a Kling 4.0 listing without a date or vendor page (open question). Flagged by cinewright-curate R-20261218-1.
- Track: subject. Tooling, practice, testing: nothing new searched; this pass settled a flagged contradiction.
- Sources: https://aistudio.google.com/docs/deprecations, https://aistudio.google.com/docs/models/gemini-omni-flash; leads: https://magichour.ai/blog/ai-video-model-release-tracker-2026, https://sourceforge.net/software/product/Kling-4.0/
- Magnitude: 0.3 (a dated claim was wrong; the recommended model, 1.2, did not change)
- Applied: C-20261218-1

### R-20261214-1 · 2026-12-14 · Subject: SANA-Video 2.5 model card (text-only H3-format model)
- Summary: NVIDIA SANA-Video 2.5 (16.9B, released 2026-11-30, card updated 2026-12-15) generates 5, 10 or 15 s of 1344x768 video with stereo sound from text only. Its prompt is H3's three labelled fields with `[Shot N] At 00:05.000` cuts, so the H3 compile layout fits, minus reference tags and the frame grid. New card `sana-video-2-5` with durations snapped to 5/10/15 s. Upstream samples: subtitle-ban sentence in 4 of 4 with dialogue, H3's lips-closed clause in 0 of 7. Licence split: the HF card says Apache 2.0, NVIDIA's docs put the few-step model and audio VAE under the MiniMax H3 Community License (US, EU, UK, Korea excluded). Vendor memory: about 46 GB for 5 s; community block-swap nodes report 6.5 GB peak. No render here: weights not downloaded.
- Track: subject
- Sources: https://huggingface.co/Efficient-Large-Model/SANA-Video_2.5 ; https://github.com/NVlabs/Sana/blob/main/docs/sana_video25.md ; https://github.com/NVlabs/Sana/issues/619 (harvestwright: efficient-large-model-sana-video-2-5 https://huggingface.co/Efficient-Large-Model/SANA-Video_2.5 tier - 2026-12-14)
- Magnitude: minor (a new local model card; no default changes)
- Applied: C-20261214-1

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
