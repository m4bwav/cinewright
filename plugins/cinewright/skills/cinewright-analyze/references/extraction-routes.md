---
title: Extraction routes
slug: extraction-routes
summary: Which tool extracts what from a video: ffmpeg or PySceneDetect for cuts, frames plus a vision model for content, Gemini for video with audio and YouTube links, Whisper for dialogue.
tags: [analysis, gemini, extraction, audio, tools]
last_checked: 2026-12-22
sources: ["https://aistudio.google.com/docs/video-understanding", "https://aistudio.google.com/docs/pricing", "https://ai.google.dev/gemini-api/terms", "https://www.scenedetect.com/changelog/", "https://platform.claude.com/docs/en/build-with-claude/vision", "https://huggingface.co/CohereLabs/cohere-transcribe-2.0", "https://github.com/Tencent/WeMM-Video", "https://arxiv.org/abs/2612.31264", "https://arxiv.org/abs/2611.36350", "cinewright ai-docs/research/2026-11-11-gemini-video-test.md"]
volatile_claims: ["Gemini video modes, tokens per second, YouTube limits, model ids and prices", "PySceneDetect version and detector defaults"]
---

# Extraction routes

## Rules

- Cuts and timecodes: local first (`AN shots`). PySceneDetect 0.7.4 is a second opinion with adaptive, histogram and hash detectors; 0.7.2 changed the histogram and hash defaults, so a threshold from an older note cuts differently. Never let a model invent timecodes the shot list can measure.
- Content (who, what, props, text): sampled frames read by a vision model. Claude takes images only, no video or audio: 600 a request over the API (100 on models with a 200k context), 20 a message on claude.ai. Past 20 images in one request keep each side at 3,000 px or less, so shrink 4K frames.
- Motion: ask two questions, "what does the camera do?" and "what does the subject do against the ground or the walls?". Models mix the two up, most when both move. Asking twice is our own remedy, not a tested one: confirm such a shot with `AN pan` or on frames.
- Gemini takes the video with its synced audio, and public YouTube URLs without a download (up to 10 a request). Set the reading mode (`processing`) yourself. `static` reads the whole film at 1 frame a second (`fps` up to 24, start and end can be set): use it for a shot list. `agentic` opens only what the question needs, for up to 88% fewer tokens: use it to find one moment in a long film. `gemini-helium` sends long videos to agentic unless told otherwise.
- In `static`, count about 100 tokens a second at the default resolution and 300 at high, so 1M tokens hold about 3 hours or 1 hour. Answers cite MM:SS. Use them to draft per-shot descriptions and dialogue; check the timecodes against `AN shots` and never take sizes from them (on our benchmark it cut one 40 s take into six shots).
- Footage that may not leave the machine: WeMM-Video (open weights, Apache-2.0, 2B to 35B, November 2026) reads a clip together with its soundtrack locally. It looks at 128 frames at most by default and can miss short actions and cuts, so give it one shot or one scene at a time. Not tried here.
- Gemini model ids and prices change monthly, and the pricing page lists models a key may not have: list the key's models (`GET v1beta/models`) before a run and record the model id in the notation. Per 1M tokens in and out on 2026-12-22: Helium $1.50 and $7.50; 3.8 Flash $0.75 and $3.75, double from 2027-01-01; 3.5 Flash-Lite $0.30 and $2.50. A short film costs cents; stop and ask before any run over a few dollars.
- Dialogue with timestamps: faster-whisper or WhisperX locally. Not tried here: Cohere Transcribe 2.0 (open weights, 14 languages, word timestamps) and the hosted `gemini-transcribe-1` (about $0.19 an hour; speaker labels only on files up to 15 minutes). Music and effects stems: Demucs or BS-RoFormer. Sound events: CLAP or PANNs tags.
- Pose and blocking: rtmlib (RTMPose on onnxruntime) on live action; on cartoons pose models are unreliable, so mark positions by hand on the floor plan.
- Terms: the source film's art, logos and characters never enter a repo or a rebuild; keep downloads in a work folder and record only measurements and descriptions. Google uses what is sent on Gemini's free tier to improve its products: send unreleased work only on a paid key.
