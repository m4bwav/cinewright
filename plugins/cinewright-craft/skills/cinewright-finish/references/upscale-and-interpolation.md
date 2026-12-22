---
title: Upscale and interpolation
slug: upscale-and-interpolation
summary: Upscale and interpolate last, after the grade, crop and composites, once each; retime slow motion with motion interpolation only when the shot has simple motion, and check for warped frames.
tags: [finish, upscale, interpolation, retime, slow-motion, delivery]
last_checked: 2026-12-22
sources: ["https://ffmpeg.org/ffmpeg-filters.html", "cinewright S2 render, 2026-10-03 (practice)", "Wan 16 to 24 fps test, 2026-11-14 (practice)", "https://github.com/taco-group/SparkVSR", "https://github.com/OpenImagingLab/FlashVSR_Plus", "https://huggingface.co/kandinskylab/Kandinsky-6.0-VSR-2.0-distilled2steps-Diffusers", "https://huggingface.co/TaoLiveAIGC/TaoMate-RefVSR", "https://huggingface.co/Efficient-Large-Model/Open-H3-Regenerate-2K", "https://huggingface.co/Comfy-Org/Frame-Interpolation"]
volatile_claims: ["SeedVR2 is still maintained; newer open upscalers are Kandinsky VSR 2.0, SparkVSR, FlashVSR+ and two for MiniMax H3", "ComfyUI ships FILM and RIFE 4.26 weights"]
---

# Upscale and interpolation

## Rules

- Finishing order: conform → cleanup and composites → grade (correct, balance, match, look) → crop to `frame_aspect` → titles → upscale → interpolate or retime → delivery encode. Upscale and interpolation come last because each invents pixels that later steps would amplify.
- Upscale once, straight to the delivery size; two passes double the invented detail. Check faces at 100%: an upscaler can change a face's features (identity) or add texture that flickers.
- Interpolation to raise frame rate (24 → 30 or 60) is for web delivery only; films stay at 24 (cinewright-camera, entry frame-rate-and-shutter).
- Slow motion from a 24 fps render: motion interpolation (`minterpolate` or a learned interpolator) works on simple, slow motion; it warps hands, crossing limbs, spinning objects and fast camera moves. Check every interpolated shot frame by frame; prefer asking the model for slow motion on the card.
- Wan renders at 16 fps: conform to 24 with motion interpolation (FILM, or `minterpolate=fps=24:mi_mode=mci`) before the cut, not `fps=24`. Duplication holds every third output frame and staggers pans (measured: cadence jerk 1.26 duplicated vs 0.56 FILM, 0.58 mci). Fall back to duplication on shots that warp (hands, crossing limbs, fast action). FILM's own repository is archived, but ComfyUI ships its weights, and RIFE 4.26, for its frame interpolation nodes.
- Simple retime without new frames (speed up, or slow by frame doubling) uses `setpts`; frame doubling stutters below about 70% speed.
- Drafts and review copies: RTX VSR (2.2 s for a 3 s clip x2) sharpens edges but does not restore texture; finals: SeedVR2 (400 s, restores texture). Check faces on both.
- When SeedVR2 changes a face, try SparkVSR (untested here, Apache-2.0): upscale and correct a few keyframes with any image upscaler, and it carries them through the clip on the source's motion.
- Straight to 4K without tiles on a 24 GB card: FlashVSR+ (untested here, Apache-2.0, Linux and CUDA, sides divisible by 128). Lower `--temporal-compression` from 4 to 2 or 1 for fast motion. LTX-2.5 Refine Details does the same job in tiles (entry finishing-models).
- Free for any use and newer than SeedVR2: Kandinsky VSR 2.0 (untested here, MIT, November 2026), x2, x2.25 or x4 in tiles. Pass `num_inference_steps=2`: its default of 4 is wrong for this model. It drops the sound.
- Clips made with MiniMax H3 (both untested here; both under H3's licence, which bars use and showing in the USA, the EU, the UK and South Korea without a permit): Open-H3-Regenerate-2K redraws a 768p clip at 2560x1440 in three steps; TaoMate-RefVSR takes reference photos along, so labels and embroidery stay readable, though small letters can still change while they move.
- Keep the source and a pre-upscale master; the upscale is a delivery step, not the archive.

## Numbers

- 864x480 → 1920x1080 is 2.22x; anything over 4x invents most of the frame. A 50% slow motion from 24 fps needs 48 fps of motion.

## Pitfalls

- Interpolating before the edit: the cut lands on invented frames.
- Upscaling before the grade: the grade then pushes upscaler texture and banding.

## Verify

Slow a shot to 50% with motion interpolation, then upscale to 1080p:

```
ffmpeg -i shot.mov -vf "minterpolate=fps=48:mi_mode=mci,setpts=2*PTS,fps=24" -an slow.mov
ffmpeg -i final_cut.mov -vf "scale=1920:-2:flags=lanczos" -c:v libx264 -crf 16 -c:a copy up.mp4
```

- A contact sheet at 4 fps of the slowed shot (`CINE qc sheet slow.mov --fps 4`) shows no warped limbs.
