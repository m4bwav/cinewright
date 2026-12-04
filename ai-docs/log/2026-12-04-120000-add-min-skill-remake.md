## [2026-12-04] add | min-skill harvest: shot-remake, remake.py fit/compare/lint, qc words.py, explainer and HLG notes

- remake.py (genvideo) and words.py (qc) are skill-own scripts: shared/lib was at 205819 of 205823 bytes for its 200 KB red line, so any runtime addition goes red. Planned `takes fit` / `qc measure --words` flags became these scripts.
- Measure: tuning clip 60 frames (10 frozen) to 72: stretch frozen tail 12, fit 0, frames 72. Held-out mandelbrot 100 frames (30 frozen) to ho_src 1-3 s at 30 fps: stretch 18 frozen, fit 0, 60 frames; dE 22.41 to 15.61 at strength 0.7.
- Checks: see the PR description.
