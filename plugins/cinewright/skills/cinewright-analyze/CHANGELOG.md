# cinewright-analyze changelog

Changes to [SKILL.md](SKILL.md) and its companions, newest first. `R-` findings are in [RESEARCH.md](RESEARCH.md), `L-` lessons in [LEARNINGS.md](LEARNINGS.md), `T-` test runs in [TESTS.md](TESTS.md).

## 2026-12-22 (0.6.42)

- room-scale: the address of Depth Anything 3 was wrong; its repository is ByteDance-Seed/Depth-Anything-3. The rules did not change.

## 2026-12-22 (0.6.41)

- extraction-routes: which of Gemini's reading modes a shot list needs, current token costs and prices, two questions to tell camera motion from subject motion, PySceneDetect's changed defaults, and a warning that free-tier uploads are used by Google (R-20261222-1, R-20261222-3, R-20261221-1).
- extraction-routes: a local model for footage that may not be uploaded (R-20261222-4).
- ai-video-tells: anyone can check SynthID now, a long take no longer speaks against AI, code-rendered video needs its own answer, and new detector figures (R-20261222-2).
- evals: outcome-2, a motion-graphics explainer with no metadata.
- SKILL.md: a Maintenance section, so the research, lessons and tests can be found from the skill.

## 2026-11-11 (unreleased)

- `pan --method auto|orb|phase`: ORB landmarks with a RANSAC fit by default when opencv is present (L-20261111-2); on the benchmark first shot steps are 0 when static and ramp smoothly through pans, where phase gave -256 to +384 px.
- Description: not for judging your own take against its card (cinewright-qc); fixes decoy-2 (T-20261111-1).
- harvest.json: technique-harvest targets (r/aivideo, r/LocalLLaMA, r/Filmmakers, Gemini video docs, arXiv cs.CV).

## 2026-11-11 (0.6.1)

- `aidetect`: tags, C2PA, 32 sampled frame pairs, flow-warp residual, ORB homography, FFT and Laplacian, log-odds score, report.json and contact sheet. Calibrated on 21 generated and 3 phone clips; ai-video-tells records the bands.

## 2026-11-11 (0.6.0)

- New skill: film notation 0.1 and `cine_analyze.py` (probe, shots, frame, pan, scale, notate, rebuild); four entries.
