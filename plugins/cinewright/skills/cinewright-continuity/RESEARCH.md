# Research: cinewright-continuity

Findings that back [SKILL.md](SKILL.md). Changes they caused are logged in [CHANGELOG.md](CHANGELOG.md); procedural lessons live in [LEARNINGS.md](LEARNINGS.md); test runs and their evidence in [TESTS.md](TESTS.md); schedule and state in `evergreen.json`. Protocol: [MAINTENANCE.md](MAINTENANCE.md).

Topic: Film continuity (script supervision) applied to AI-generated video. Tier `slow`. Last refresh 2026-10-03; next due 2027-01-31.

## Current understanding

- Settled (craft, decades old): the 180-degree rule, screen direction, the 30-degree rule and matched eyelines decide whether separate shots read as one space (Arijon 1976; Miller 1999).
- Settled (AI-specific, field lessons 005, 011, 012, 013): each generation starts from nothing, so identity, props, direction and sound must be restated verbatim in every prompt; a first frame carries composition, not identity.
- Settled: a verbatim identity string plus reference images is the strongest identity carrier; Veo takes up to 3 asset refs (genvideo card).
- Moving: models with multi-shot generation (Kling, Seedance, Veo timestamps) reduce seam problems; the rules stay, their weight shifts.
- Unverified: the head-trim and audio-overlap numbers in ai-continuity come from one local model; re-check on the first hosted render (S2 rendered locally only).

## Open questions

- Can QC check eyeline and screen direction on rendered frames with a VLM reliably enough to automate? (S2 qc)
- Should key-light side be checked across shot and reverse shot, or is that a DP call (cinewright-camera)?

## Search plan

Four tracks; every refresh runs at least one query on each, scoped to the time since the last refresh.

Subject:

- `script supervisor continuity AI video consistency <year>`
- `180 degree rule AI generated video character consistency <month> <year>`

Tooling:

- `path:SKILL.md "continuity"` on GitHub code search, sorted by recently updated; skills.sh weekly installs for `continuity`
- `https://registry.modelcontextprotocol.io/v0/servers?search=storyboard`
- Supersession sweep: `"continuity" skill deprecated OR archived <year>`; archive flag on DirectorSKILL and smixs/visual-skills

Practice:

- `"character consistency" AI video workflow reference images <year>`
- `site:reddit.com/r/aivideo "same character" shots <month>`

Testing:

- `video generation consistency benchmark identity <year>` (VBench-2.0 and successors)
- `path:SKILL.md continuity evals`

Best sources (primary first): Miller, Script Supervising and Film Continuity; Arijon, Grammar of the Film Language; vendor reference-image docs. Noisy: prompt-pack sellers.

## Findings log

Newest first. `Track` is subject, tooling, practice, or testing.

### R-20261222-1 · 2026-12-22 · Which image editor may repair a frame of a film for sale
- Summary: `ai-continuity` said that Qwen-Image-2.1 is Apache-2.0. Its licence file is the "Qwen RESEARCH LICENSE AGREEMENT": research and evaluation only, commercial use after a separate agreement with Qwen. The Turbo version carries the same file. FLUX.2 klein 9B is non-commercial as well. Editors whose own page says Apache-2.0: Qwen-Image-Edit-2511 and FLUX.2 klein 4B; the BFS head LoRAs for both are MIT. That pair is not measured here. MiniMax H3 Image takes up to 16 pictures, but its licence bars the USA, the EU, the UK and South Korea, results included. Longest single take, read on the vendors' pages: 30 to 60 s on some hosted models.
- Track: subject, tooling
- Sources: https://huggingface.co/Qwen/Qwen-Image-2.1/raw/main/LICENSE, https://huggingface.co/Qwen/Qwen-Image-2.1-Turbo/raw/main/LICENSE, https://huggingface.co/Qwen/Qwen-Image-Edit-2511, https://huggingface.co/black-forest-labs/FLUX.2-klein-4B, https://huggingface.co/black-forest-labs/FLUX.2-klein-9B (licence field), https://huggingface.co/Alissonerdx/BFS-Best-Face-Swap, https://huggingface.co/MiniMaxAI/MiniMax-H3-Image, https://dev.meta.ai/docs/skills/muse-video-2-guide.md
- Magnitude: 0.5 (a wrong licence on the repair that touches the frame itself)
- Applied: C-20261222-1, C-20261222-2

### R-20261117-1 · 2026-11-17 · Period anachronism check and moving car-interior light (The Godfather Journal)
- Summary: shot-checklist: check takes for lamps, cars, signs, hair newer than the story; vehicles: light passing across faces sells motion. Book rules, unverified.
- Track: subject
- Sources: Ira Zuckerman, The Godfather Journal, 1972 (paraphrased; no text copied)
- Magnitude: 0.1
- Applied: C-20261117-1

### R-20261003-1 · 2026-10-03 · Initial research
- Summary: Built from film continuity practice (subject: Arijon, Miller, Rowlands), four field lessons from the maintainer's local renders (practice), the competitor study (tooling: no competitor ships a scripted continuity diff), and TESTING.md (testing: the diff's summary line is the evidence).
- Track: subject
- Sources: https://en.wikipedia.org/wiki/180-degree_rule, https://en.wikipedia.org/wiki/30-degree_rule
- Magnitude: n/a (initial)
- Applied: C-20261003-1
