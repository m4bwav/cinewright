# cinewright-analyze research

## R-20261111-1 (2026-11-11): film analysis tooling, Gemini video, AI-video detection, room-scale failure

- Findings and sources: `ai-docs/research/2026-11-11-film-analysis-and-gemini-video.md`, `2026-11-11-ai-video-detection.md` and `2026-11-11-room-scale-failure.md` in the cinewright repo.
- Changed: new skill; entries film-notation, room-scale, extraction-routes, ai-video-tells.

## R-20261221-1 (2026-12-21): video models mix up camera motion and subject motion

- Finding: MoSDeR (https://arxiv.org/abs/2612.31264) shows that video-language models often credit a change in the frame to the wrong source, worst when camera and subject both move. The fix in the paper is a trained adapter; its benchmark gain over the runner-up is 3.64%.
- For a clip review: ask two questions, never one. "What does the camera do?" and "What does the subject do relative to the ground or the walls?" Treat a one-line answer about a shot where both move as unconfirmed, and check it on frames or with optical flow of the background. That splitting the question helps is an inference; the paper tested a trained model, not prompts.
