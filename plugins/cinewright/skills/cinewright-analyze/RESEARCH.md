# Research: cinewright-analyze

Findings that back [SKILL.md](SKILL.md). Changes they caused are logged in [CHANGELOG.md](CHANGELOG.md); procedural lessons live in [LEARNINGS.md](LEARNINGS.md); test runs and their evidence in [TESTS.md](TESTS.md); schedule and state in `evergreen.json`. Protocol: [MAINTENANCE.md](MAINTENANCE.md).

Topic: Taking existing video apart: film notation, shots, room scale in character heights, rebuild to shot cards or level briefs, signs that a video is AI-made, and models that read video. Tier `fast`. Last refresh 2026-12-22; next due in `evergreen.json`.

## Current understanding

- Settled (measured here, 2026-11): cuts come from local scene detection and sizes from points read off a frame. A model reading the video got on-screen text right and the cuts wrong (one 40 s take became six shots).
- Settled (measured here, 2026-11): tags and manifests decide most "is it AI" questions. Of the picture signals only the high-frequency share separated 21 generated clips from 3 phone clips.
- Settled (one controlled study, 2026-11): code-rendered video carries no generator trace in its pixels, so a pixel check cannot say who wrote a motion-graphics clip.
- Settled (2026-12): a take of 30 to 60 s can be one generation, so length does not speak against AI any more. SynthID can be checked by anyone, by hand.
- Moving fast: Gemini's video modes, model ids and prices; which makers' marks the SynthID Detector reads; transcription models.
- Unverified: WeMM-Video against Gemini on the benchmark film; Cohere Transcribe 2.0 and `gemini-transcribe-1` against faster-whisper on film dialogue; LENS on our own renders; that two separate questions tell camera motion from subject motion better than one.

## Open questions

- Does Gemini's `agentic` mode return every shot of a film over 20 minutes, or does it skip some? Compare with `AN shots` on one film.
- Do PySceneDetect's new histogram and hash defaults handle animation flashes better than the ffmpeg scene score? Run both on the benchmark.
- Does the still-background check for code-rendered clips survive a platform's re-encode?
- The `aidetect` bands rest on three phone clips. Add ten more, from other phones and after a re-upload.

## Search plan

Four tracks; every refresh runs at least one query on each, scoped to the time since the last refresh.

Subject:

- `AI-generated video detection benchmark <month> <year>`; `video language model camera motion shot understanding <year>`
- `SynthID Detector video <year>`; `C2PA video credentials <year>`; `AI Act Article 50 marking <year>`

Tooling:

- Pages that list changes: https://aistudio.google.com/docs/changelog, https://aistudio.google.com/docs/pricing, https://www.scenedetect.com/changelog/, https://platform.claude.com/docs/en/build-with-claude/vision
- Most liked models made since the last refresh, per task (video-text-to-text, automatic-speech-recognition, depth-estimation): `https://huggingface.co/api/models?filter=<task>&sort=likes&direction=-1&limit=100`, then keep the new ones by `createdAt`
- GitHub releases: SYSTRAN/faster-whisper, m-bain/whisperX, contentauth/c2pa-rs, facebookresearch/videoseal, yt-dlp/yt-dlp
- `path:SKILL.md "shot list" video analysis` on GitHub code search; `https://registry.modelcontextprotocol.io/v0/servers?search=video`

Practice:

- `shot by shot film breakdown with AI <month> <year>`; `is this video AI how to tell <month> <year>`
- Official forums and discussion pages: https://discuss.ai.google.dev/c/gemini-api/4, https://github.com/Breakthrough/PySceneDetect/discussions. Reddit refuses automated reads (403): open it in a browser.

Testing:

- `cinematography understanding benchmark shot size camera movement <year>` (ShotBench, RefineShot)
- `AI video detector evaluation adversarial <year>` (CivicBench, AIGVDBench)

Best sources (primary first): Google's Gemini docs and changelog; the PySceneDetect changelog; the C2PA specification; the SynthID pages; papers with released code. Noisy: accuracy claims on commercial "AI detector" sites.

## Findings log

Newest first. `Track` is subject, tooling, practice, or testing.

### R-20261222-1 · 2026-12-22 · Gemini reads video in three modes, and the newest model picks one by itself
- Summary: `static` samples frames at a fixed rate, `agentic` opens only the parts a question needs (up to 88% fewer tokens on long video), and `auto` chooses by length. `gemini-helium` (2026-12-18) defaults to auto, older models to static; REST calls and older SDKs fall back to static. Google recommends static when the whole recording matters, which is what a shot list is. The default resolution now costs about 100 tokens a second, 300 at high, so 1M tokens hold about 3 hours or 1 hour; the entry said an hour. Free-tier uploads are used to improve Google's products. No call was made here.
- Track: tooling
- Sources: https://aistudio.google.com/docs/video-understanding, https://aistudio.google.com/docs/pricing, https://aistudio.google.com/docs/changelog
- Magnitude: 0.4
- Applied: extraction-routes; CHANGELOG 2026-12-22

### R-20261222-2 · 2026-12-22 · Is it AI: SynthID is open, length says nothing, and code-rendered clips are a separate question
- Summary: The SynthID Detector opened to everyone on 2026-10-07 for images, video and audio, with OpenAI, NVIDIA, Kakao and Apple as partners; since 2026-12-10 it also reads C2PA. The Gemini app checks video under 90 s. Google Cloud's API for this takes images only. Single generations of 30 to 60 s are on sale, so the entry's rule that a long take speaks against AI was wrong. Veo's formats stand (4, 6 or 8 s, 24 fps), now up to 4K. A study of code-rendered video (Manim, Remotion, Blender) found no generator trace: background shimmer is exactly zero, as in human After Effects work, and public detectors call it human. On CivicBench published detectors reach AUC 0.78 at most, and a crafted change of one grey level per pixel defeats those not built to resist it. EU marking has applied to older systems since 2026-12-02.
- Track: subject, testing
- Sources: https://synthid.com, https://blog.google/innovation-and-ai/models-and-research/google-deepmind/synth-id-ai-content/, https://blog.google/innovation-and-ai/technology/ai/new-updates-to-synthid-detector, https://support.google.com/gemini/answer/16722517, https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/ai-content-detection, https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate, https://arxiv.org/abs/2612.32296, https://arxiv.org/abs/2611.29766, https://arxiv.org/abs/2612.15883, https://digital.nemko.com/news/eu-ai-act-article-502-marking-deadline-hits-legacy-ai-systems
- Magnitude: 0.5
- Applied: ai-video-tells; evals outcome-2; CHANGELOG 2026-12-22

### R-20261222-3 · 2026-12-22 · Cuts and dialogue: changed defaults, two new transcribers
- Summary: PySceneDetect is at 0.7.4 (2026-12-05). Version 0.7.2 raised the histogram threshold from 0.05 to 0.20 with 128 bins and lowered the hash threshold from 0.395 to 0.35 with size 8, after its own benchmarks. faster-whisper 1.2.1 and WhisperX 3.8.6 are still current. New: Cohere Transcribe 2.0 (2026-12-04, Apache-2.0, 14 languages, word timestamps) and `gemini-transcribe-1` (2026-12-10, files to 8 hours, speaker labels to 15 minutes). Claude still takes images only, now with 3,000 px a side as the limit once a request holds more than 20.
- Track: tooling
- Sources: https://www.scenedetect.com/changelog/, https://www.scenedetect.com/benchmarks/, https://huggingface.co/CohereLabs/cohere-transcribe-2.0, https://aistudio.google.com/docs/changelog, https://platform.claude.com/docs/en/build-with-claude/vision
- Magnitude: 0.25
- Applied: extraction-routes; CHANGELOG 2026-12-22

### R-20261222-4 · 2026-12-22 · An open model that reads video with its sound
- Summary: Tencent's WeMM-Video (Apache-2.0, 2B, 4B, 9B and 35B-A3B, November 2026) takes frames and soundtrack together and runs locally, also as GGUF files. By the makers' own tests the largest one beats other open models and stays behind Gemini 3.0 Flash. Its defaults sample 2 frames a second up to 128 frames, and the guide warns that lower settings miss brief actions and cuts. Depth Pro 2 and MoGe-3 are out as well, both with research licences. Found through the list of most liked new models; nothing was run here.
- Track: tooling
- Sources: https://github.com/Tencent/WeMM-Video, https://arxiv.org/abs/2611.26409, https://huggingface.co/tencent/WeMM-Video-9B, https://huggingface.co/apple/DepthPro2, https://huggingface.co/microsoft/moge-3-vitl
- Magnitude: 0.2
- Applied: extraction-routes; CHANGELOG 2026-12-22

### R-20261221-1 · 2026-12-21 · Video models mix up camera motion and subject motion
- Finding: MoSDeR (https://arxiv.org/abs/2612.31264) shows that video-language models often credit a change in the frame to the wrong source, worst when camera and subject both move. The fix in the paper is a trained adapter; its benchmark gain over the runner-up is 3.64%.
- For a clip review: ask two questions, never one. "What does the camera do?" and "What does the subject do relative to the ground or the walls?" Treat a one-line answer about a shot where both move as unconfirmed, and check it on frames or with optical flow of the background. That splitting the question helps is an inference; the paper tested a trained model, not prompts.
- Added 2026-12-22: a second paper measures the same mix-up in four video foundation models, in both directions (https://arxiv.org/abs/2611.36350). The two questions are now a rule in extraction-routes.

### R-20261111-1 · 2026-11-11 · Film analysis tooling, Gemini video, AI-video detection, room-scale failure
- Findings and sources: `ai-docs/research/2026-11-11-film-analysis-and-gemini-video.md`, `2026-11-11-ai-video-detection.md` and `2026-11-11-room-scale-failure.md` in the cinewright repo.
- Changed: new skill; entries film-notation, room-scale, extraction-routes, ai-video-tells.
