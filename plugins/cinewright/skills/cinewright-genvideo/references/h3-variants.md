---
title: MiniMax H3 versions and rights
slug: h3-variants
summary: Which MiniMax H3 to run and whether you may: countries and income limits of the licence, hosted versions with prices, speed LoRAs, merged builds, Pika H3 Flex, and H3 Image for start frames.
tags: [minimax, h3, licence, hosted, lora, image, price]
last_checked: 2026-12-22
sources: ["https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE (licence of 2026-08-02)", "https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/docs/QA-about-License.md (permit, hosted API)", "https://huggingface.co/MiniMaxAI/MiniMax-H3-Image (card and licence of 2026-11-10)", "https://platform.minimax.io/docs/guides/pricing-paygo.md (prices)", "https://platform.minimax.io/docs/api-reference/video-generation-v2-create (hosted limits)", "https://platform.minimax.io/docs/guides/local-deploy-h3.md (local set-up)", "https://huggingface.co/Pika-Labs/Pika-H3-Flex", "https://huggingface.co/larryvrh/MiniMax-H3-Turbo-Lora", "https://huggingface.co/CCP6/DopeRef"]
---

# MiniMax H3 versions and rights

A reading of the licence, not legal advice. For a film that earns money let a lawyer read it.

## Rules

- Where: the open weights may not be used in the USA, the EU, the UK or South Korea (clause I.5), and the ban covers the output: a film made with them may not be distributed or shown there either (V.4). LoRAs, merges and distilled models built on H3 fall under the same licence (I.11), whatever tag their page carries.
- In those countries: ask MiniMax for a permit (https://platform.minimax.io/h3-license), use MiniMax's own hosted API, which its licence page calls globally available, or run another model. Other companies that host the open weights fall under the licence too (I.8, I.12): ask them for their permit.
- Elsewhere: written permission above 20 million USD of yearly revenue (IV.1); "MiniMax H3" shown in the interface of a commercial product (IV.2); no training of other models on the output (V.3). A published film must say clearly that it is machine-generated (Exhibit A, 12). MiniMax claims no rights in it (VI.4).
- MiniMax H3 Image has its own licence with the same four markets, a limit of 1 million USD, and a permit for anyone who hosts it for others.
- Which build:

| Task | Take |
|---|---|
| text, first frame, first and last frame | `H3-Base-FL2VA`, local |
| people, sets, motion or voice by reference | `H3-Base-Ref2VA`, local |
| more than 768p | hosted `MiniMax-H3` (2K) or `-Max` (1080p) |
| many cheap tries | hosted `-Lite` or `-Max-Turbo` |
| a start frame or an edited still | MiniMax H3 Image |

- H3 Image makes and edits stills with one file: up to 16 pictures named `<Picture 1>`, 6 steps, no guidance and no negative prompt, best near 16 megapixels, from a long English description. ComfyUI has templates (0.45.0 or later). Not rendered here.

## Numbers

Hosted, USD per second of output; seconds of input video are billed too.

| Id | 480p | 768p | 1080p | 2K |
|---|---|---|---|---|
| `MiniMax-H3` | 0.038 | 0.08 | | 0.13 |
| `MiniMax-H3-Highspeed` | 0.04 | 0.06 | | |
| `MiniMax-H3-Lite` | 0.025 | 0.04 | | |
| `MiniMax-H3-Max` | 0.05 | 0.08 | 0.16 | |
| `MiniMax-H3-Max-Turbo` | 0.025 | 0.04 | 0.08 | |

- With references `-Max-Turbo` costs 0.05 at 480p and 0.08 at 768p. On Max and Max-Turbo a second of input video costs more than a second of output: 0.143 and 0.12 at 768p.
- Hosted: 4-15 s (Max and Max-Turbo 5-15 s). First or last frame and references exclude each other.
- The open files lack the prompt rewriter and the 2K pass, so a local take does not match the hosted one.
- MiniMax's local setup: ComfyUI 0.30.0 or later, 1344x768 (the 0.98 megapixel step, not 1.0), 20 steps.

## Notes

Makers' claims read on 2026-12-22. None was rendered here.

- Speed: MiniMax's own 8-step LoRA is faster and can cost motion and sound. `larryvrh/MiniMax-H3-Turbo-Lora` v4 wants 6-8 steps, strength 1.0, scheduler `simple`; at 4 steps fast motion smears.
- `CCP6/DopeRef` merges both base files: references with less ghosting in fast motion.
- `Pika-Labs/Pika-H3-Flex`: six steps, 5-15 s, 480p or 768p in 11 aspects, 9 pictures, 3 videos, 3 sounds. It scored 1118 against 1161 for H3 on one board.

## Verify

- Before a commercial job write down country, revenue and build, and keep a copy of the licence that you relied on.
