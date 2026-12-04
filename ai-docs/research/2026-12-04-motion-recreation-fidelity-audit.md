# Scoring a frame-by-frame recreation against its reference (motion-recreation harvest, 2026-12-04)

Source: github.com/Leonxlnx/motion-recreation, read 2026-12-04. No licence is granted (NOTICE.md), so ideas only: no code, text or media taken. Verdict: note, nothing built.

What it is: a 20-second motion-design film (489 frames at 24000/1001 fps) rebuilt as Canvas and WebGL scene code from measured motion, traced vector type and recovered grain textures, with an audit of every frame against the reference at 2880 x 2160.

Lessons for cinewright-qc when a shot must match a reference (a recreation, a pickup, a VFX plate):

1. Whole-frame SSIM flatters a match. The source's audit gives mean whole-frame SSIM 0.977 but mean foreground SSIM 0.939, and only 155 of 489 frames reach 0.99. Score a foreground mask (the moving subject) as well as the whole frame, and report the minimum and the 5th percentile next to the mean (here min 0.938, p5 0.946). A mean alone hides the worst frames.
2. Keep the per-frame table (frame, seconds, SSIM, foreground SSIM, foreground fraction, MAE, PSNR) as a JSON file next to the render, so a later refinement can be re-audited and compared frame by frame. The source says its later code was never re-audited, and says so; do the same rather than carry an old score forward.
3. Two timings from one scene description: the measured native cadence for comparison, and an interpolated smooth timing for viewing. Audit only the native cadence.

Not checked here: cinewright-qc has no reference-match command today (it builds contact sheets and rubric verdicts). A `qc match <render> <reference> --mask` with these statistics is the natural place if a project needs it.
