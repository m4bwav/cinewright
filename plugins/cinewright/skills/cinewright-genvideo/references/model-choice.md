---
title: Which video model to use
slug: model-choice
summary: Choosing a video model when the user has none: rights and country first, then local or hosted, size, length, references and price; one default per case, with board scores of 2026-12-22.
tags: [model-choice, comparison, licence, price, leaderboard, hosted, local]
last_checked: 2026-12-22
sources: ["https://artificialanalysis.ai/video/leaderboard/text-to-video", "https://artificialanalysis.ai/video/leaderboard/image-to-video", "https://artificialanalysis.ai/video/methodology", "https://arena.ai/leaderboard/text-to-video", "https://arxiv.org/abs/2612.24081 (HAVABench, speech and sound)", "https://fal.ai/models/bytedance/seedance-2.5/text-to-video (read 2026-12-23)", "the model cards in this folder"]
---

# Which video model to use

If the user already renders with a model, stay with it. Use this entry when there is no choice yet, or when that model keeps failing at something.

## Rules

1. Rights first. MiniMax H3's open weights, and the films made with them, are barred from the USA, the EU, the UK and South Korea unless MiniMax gives a permit ([h3-variants](h3-variants.md)). LTX-2.5 needs a paid licence from 10 million USD of yearly revenue. Hosted models refuse some material: famous people on Muse, uploaded real faces on Seedance, recognisable people on Omni.
2. No cost per take, or the material must stay on the machine: `minimax-h3` where its licence allows it, else `ltx2`.
3. Otherwise hosted, and the default is `muse` at 720p: first from text on both boards, level with the best from a picture, USD 0.08 a second with sound, 20 reference pictures.
4. Leave the default for a reason:

| The film needs | Take |
|---|---|
| a 1080p or 2K master | `pixverse` (USD 0.142 or 0.267 a second), `happywan` (1080p at 0.20) |
| native 4K | HappyWan prime (0.51), `kling` (0.549) |
| HDR | `kling`, HappyWan prime, `runway`, `luma` |
| one take over 30 s | `pixverse` (60 s), `happywan` (45 s); read [long-generations](long-generations.md) |
| a big cast with sets and props as references | `happywan` (50 pictures), `pixverse`, `seedance` (30) |
| the same result again from a seed | `pixverse`, `veo`, `runway`, or a local model |
| pictures pinned in the middle of a take | `kling`, `luma` |
| motion copied from a video | `kling-3` Motion Control; a reference video on `muse`, `seedance`, `happywan` |
| lips and pace that follow a finished voice recording | `ltx2` audio-to-video, or `muse`; how: cinewright-voice, entry `picture-to-voice` |
| a cheap draft, then the same take in full size | `seedance` 2.5 draft mode |

5. Test before you commit. Take the two best candidates and one shot card of this film with its real references. Two takes each, judged with cinewright-qc. Ten seconds cost 0.80 USD on `muse` and 1.42 on `pixverse` at 1080p.

## Numbers

Read on 2026-12-22, higher is better. Read the boards again before you quote them.

| Model | Artificial Analysis, from text | from a picture | Arena, from text |
|---|---|---|---|
| Muse Video 2, 720p | 1260 | 1185 | 1612 |
| PixVerse V7 | 1208 | 1187 | not in the top 15 |
| HappyWan | 1197 | 1186 | not in the top 15 |
| MiniMax H3, 768p | 1161 | 1132 | 1453 |
| Seedance 2.5 | 1151 | 1158 | 1487 |
| Gemini Omni 1.2 | 1148 | 1082 | 1539 |
| Kling 4.0 | 1142 | 1136 | 1507 |

- Well behind, from text: Kling 3.0 1000, Veo 3.1 961, LTX-2.5 933, Runway Gen-4.5 910.
- 10 to 20 points are noise. 200 points mean that about three viewers in four prefer the leader.

## Pitfalls

- The boards rate single clips of about 10 s made from text or one picture. They say nothing about a face over twenty shots, several references, your language or your style.
- A price per second hides retries. Count the price of an accepted shot.
- Prices here and in the cost line of `compile` are the maker's own, without input video. Another host can ask twice as much: fal took USD 0.473 a second for Seedance 2.5 at 720p on 2026-12-23, the maker 0.231. Give the user the figure of the host you render on.
- Two people talking in one clip: the wrong mouth often speaks. In a test of December 2026 with older versions, giving each voice to the right visible person scored 58 of 100 on Seedance 2.0, 25 on Veo 3.1 Fast and 9 on LTX-2.3. Plan one speaker per clip on every model.
- Generated sounds seldom land on the action: no model passed 17 of 100 there. Put the effects that matter in the mix (cinewright-sound).
- That test is a hint. The hosted models ran on small sets, and its automatic judge agreed with people on 43 of 80 items.

## Verify

- The licence covers the country where you work and where the film will be shown, and the user's income.
- The chosen key has a card with a `last_checked` you trust; re-check its volatile claims.
