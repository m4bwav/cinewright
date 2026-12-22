---
title: AI-made video tells
slug: ai-video-tells
summary: How to judge whether a video is AI-generated: provenance first, then a frame checklist (text, hands, permanence, physics, boiling, identity drift, light), answered in confidence bands with timestamps.
tags: [analysis, ai-detection, provenance, qc]
last_checked: 2026-12-22
sources: ["https://c2pa.org/specifications/", "https://synthid.com", "https://blog.google/innovation-and-ai/technology/ai/new-updates-to-synthid-detector", "https://github.com/facebookresearch/videoseal", "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate", "https://arxiv.org/abs/2612.32296", "https://arxiv.org/abs/2611.29766", "https://arxiv.org/abs/2612.15883", "cinewright ai-docs/research/2026-11-11-ai-video-detection.md"]
---

# AI-made video tells

## Rules

- Run `AN aidetect VIDEO --out DIR` first: it reads tags (ComfyUI workflow, generator names, phone make and model), runs c2patool when installed, samples 32 frame pairs, scores and writes report.json plus a 4x4 contact sheet for the checklist below. Its score is one input to the bands, not the answer.
- Calibration 2026-11-11 (21 generated clips: 16 of our MiniMax H3 and LTX renders, 5 Sora; 3 phone clips plus re-encodes): metadata decided almost everything. A ComfyUI `prompt` tag naming the model was on 13 of 16 of our renders; Pixel clips carry `com.android.model`. Of the picture signals only the high-frequency share of the luma spectrum (hf_ratio at 480 px wide) separated them: Sora 0.002-0.005, ours 0.008-0.045 (median about 0.014), phone 0.020-0.035, and a phone clip re-encoded small at CRF 35 fell to 0.018. Scored band: 0.020 camera-like to 0.008 generator-like. Flow-warp residual, homography inliers and motion jerk overlapped and are reported raw, not scored. With tags stripped our renders score about 0.5 (inconclusive): expect that, do not tune it away on three phone clips.
- Provenance first: `AN probe VIDEO` prints container tags; run `c2patool` if it is installed. A C2PA manifest naming a generator is decisive. A missing manifest proves nothing (re-uploads strip it). Camera make and model tags count against AI, weakly.
- SynthID: anyone can check a file at https://synthid.com (open since 2026-10-07; it reads C2PA too). It finds marks from Google and partners such as OpenAI. No local check exists, and the check uploads the clip, so ask first when it is not public. A hit is strong; no hit proves nothing. Video Seal finds only Meta's marks. Say which checks were run.
- EU law has required a machine-readable mark on generated output since 2026-12-02 for older systems too, so expect more marks. A missing one still proves nothing: re-uploads strip it, and a model run at home may add none.
- Format hints, weak alone: Veo clips are 4, 6 or 8 s at 24 fps, 720p to 4K. Length no longer clears a clip: single takes of 30 s (Kling 4.0, Seedance 2.6) to 60 s (PixVerse V7) are on sale.
- Motion graphics, explainers and 3D renders need two answers: were the pixels generated, and did a model write the project? Code-rendered video (Manim, Remotion, Blender) carries no generator trace, so pixel checks read it as human work. A still background with no shimmer at all points to a render. Only the project, its tags or its maker settle who wrote it.
- Frame checklist (sample 16-32 frames, plus pairs a few frames apart): text that warps or changes between frames; hands and fingers; objects that appear, vanish or merge; physics (liquids, cloth, contact, weight); texture that boils while the camera is still; faces or clothes that drift; background that morphs during a camera move; shadows or reflections that disagree with the light; skin and surfaces too smooth.
- Answer in bands: "strong signs of generation", "some signs", "no clear signs", with the top three timestamps and what each shows. Never say "this is AI" or "this is real" from tells alone.
- False positives: heavy compression, 2D or 3D animation, VFX, phone beautification, frame interpolation and screen recordings all produce some tells. Name the medium before scoring.
- Open detectors are one weak signal. On a new test set the best published one reached AUC 0.78. A crafted change of one grey level per pixel hid nearly every fake from detectors not built to resist it, and made four of them flag nearly every real clip. LENS (no training, 87% average AUC over 37 generator sets) is one to try; not run here.
- Breaking down an AI video for study: run the same notation steps and add the likely generator and clip length to the source notes.
