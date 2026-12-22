---
title: Panoramas for plates
slug: panoramas
summary: Make a 360 equirectangular pano locally (from words with Qwen 360 v2, or around existing plates with Klein 4B ERP outpaint), gate its wrap seam, fix only the strip, crop perspective plates.
tags: [sets, plates, panorama, equirectangular, 360]
last_checked: 2026-12-22
sources: ["huggingface.co/ProGamerGov/qwen-360-diffusion (MIT; r/StableDiffusion 1pltzay)", "huggingface.co/nomadoor/flux-2-klein-4B-360-erp-outpaint-lora (Apache-2.0; r/comfyui 1rip661, u/nomadoor)", "maintainer GPU tests, one 16 GB card, 2026-11-12", "https://huggingface.co/mickmumpitz/MiniMax-H3-Image-360-ERP-LoRA, 2026-12-18", "https://huggingface.co/nomadoor/qwen-image-2.1-360-panorama-outpaint-lora, 2026-10-30"]
volatile_claims: ["newest open 360 pano models", "LoRA licences"]
---

# Panoramas for plates

## Rules

- Size 2048x1024 (2:1). Smaller 2:1 sizes break the horizon.
- From words: Qwen-Image-2512 (Apache-2.0) + Qwen 360 Diffusion v2 LoRA (ProGamerGov, MIT) at 1.0, prompt starting "equirectangular 360 panorama of". Without the LoRA the base draws an ordinary wide photo.
- Around plates you already have: FLUX.2 Klein 4B base, not distilled, + nomadoor's 4B ERP outpaint LoRA (Apache-2.0) at 0.9. Paste the reference photos at their yaw on a green 2:1 canvas, pass it as the reference latent; the LoRA fills the green. The 9B LoRA sits on non-commercial Klein 9B: never in a sellable project.
- From one photo, newer and not tried here: the 360 ERP LoRA for MiniMax H3 Image. Place a level, eye-height photo on a green 1408x704 canvas at its field of view, use the LoRA at 1.0 on the first three of the six steps only, and add one sentence about the whole place. It redraws the photo area, so small details change. The base model's licence excludes four markets (entry layout-to-render).
- An outpaint LoRA for Qwen-Image-2.1 (v0.1) mainly joins the seam better than its base. Its licence is non-commercial: never in a sold film.
- Crop and gate with a `pano.py` helper: `crop` (yaw, pitch, fov) and `seam` (mean wrap-edge step over mean neighbour step). Ratio under 5 passes.
- Over 5: roll the pano by half its width, refill a ~96 px strip over the old seam, then paste back only that strip.

## Numbers

- Qwen 360 v2: about 260 s and 15.3 GB a pano; seam 2.2-2.7 on 4 prompts against 7.4-9.3 for the base without the LoRA; horizon level 4 of 4.
- Klein 4B ERP: about 180 s and 14 GB; seam 1.65-2.18 before any fix, 0.7-1.4 after a strip refill; pasted references held within 11-16/255 in the re-cropped view.
- Crops at fov 75-90 read as straight-walled photos.

## Pitfalls

- A full refill pass regenerates the whole pano and drifts the pasted references (20-32/255): composite the strip only.
- A generated pano is an 8-bit picture: a background and a plate source, not an HDR light probe.

Related: builds on [master-plates](master-plates.md); see also [layout-to-render](layout-to-render.md).
