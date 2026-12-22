---
title: Repairing a start frame before it moves
slug: start-frame-repair
summary: "Fix a face or a sun that drifted in a still before any motion: which image editor, which licence allows a film that will be sold, and what the repair measured."
tags: [continuity, repair, identity, light, image-edit, licence]
last_checked: 2026-12-22
sources: ["https://huggingface.co/Qwen/Qwen-Image-2.1/raw/main/LICENSE", "https://huggingface.co/Qwen/Qwen-Image-2.1-Turbo/raw/main/LICENSE", "https://huggingface.co/Qwen/Qwen-Image-Edit-2511", "https://huggingface.co/black-forest-labs/FLUX.2-klein-4B", "https://huggingface.co/black-forest-labs/FLUX.2-klein-9B (licence field: flux-non-commercial-license)", "https://huggingface.co/Alissonerdx/BFS-Best-Face-Swap", "https://huggingface.co/MiniMaxAI/MiniMax-H3-Image", "r/comfyui 1rcemhe and 1ulomm5; maintainer GPU tests 2026-11-12"]
---

# Repairing a start frame before it moves

A wrong face or a wrong sun in the start frame stays wrong for the whole clip. Repair the still, then animate it.

## Rules

- Face off the bible: edit the frame with an image editor. Picture 1 is the frame, picture 2 the bible face, the prompt is the head_swap prompt from the BFS card. Then paste only the head region back, because the edit shifts the whole frame a little.
- Choose the editor by its licence first. For a film that will be sold, use Qwen-Image-Edit-2511 or FLUX.2 klein 4B (both Apache-2.0), each with the BFS head LoRA made for it (MIT). This pair is not measured here: compare the face with the bible before you use the frame.
- For tests, and for films nobody earns money with: Qwen-Image-2.1 Turbo (int8), without a LoRA, gave the numbers below. Its licence allows research and evaluation only. Any commercial use needs a separate licence from Qwen, so a frame it repaired stays out of a sold film.
- Face, costume, prop and plate in one edit: MiniMax H3 Image takes up to 16 pictures. Its licence does not cover using it, or showing the results, in the EU, the UK, South Korea or the USA: ask MiniMax first. Not tried here.
- Sun drifted between plates: relight with the Klein 9B sun-direction LoRA. Overcast pass first, the ball placed from the bible azimuth, then check the lit side. The 9B base is non-commercial too: never in a sold film.

## Numbers

- Face fix with Qwen-Image-2.1 Turbo int8 (6 drifted frames, 2026-11-12): SFace to the bible 0.34-0.50 before, 0.73-0.86 after, about 20 s a frame on 16 GB. The BFS LoRA on the same checkpoint scored lower (0.31-0.71).
- Sun relight (2026-11-12): 4 of 6 at +-90 degrees lit the asked side; street plates flipped 2 of 2.

## Pitfalls

- A family name does not carry a licence: Qwen-Image-Edit-2511 is Apache-2.0, Qwen-Image-2.1 is not; klein 4B is, klein 9B is not.

## Verify

- Read the licence file in the model's own repository, not the page of a repackaged copy, before the frame goes into a film.
