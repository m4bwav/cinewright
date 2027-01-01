# Research: cinewright-edit

Findings that back [SKILL.md](SKILL.md). Changes they caused are logged in [CHANGELOG.md](CHANGELOG.md); procedural lessons live in [LEARNINGS.md](LEARNINGS.md); test runs and their evidence in [TESTS.md](TESTS.md); schedule and state in `evergreen.json`. Protocol: [MAINTENANCE.md](MAINTENANCE.md).

Topic: Film editing for AI video: assembly from takes, Murch's rule of six, J and L cuts, match cuts, cutting on action, pacing and average shot length, cutting around bad frames, cutting a battle, conform with ffmpeg. Tier `slow`. Last refresh 2026-10-04; next due 2027-02-01.

## Current understanding

- Settled (craft): the rule of six and its order (Murch 2001), split edits, match cuts, cutting on action, a re-establishing wide in battle cutting (Katz 1991, Dancyger 2019, Reisz and Millar 1968).
- Settled (runtime, 2026-10-04): a multi-shot generation's internal cuts are found by ffmpeg scene detection; a frame-accurate conform needs a re-encode (trim, atrim, concat), never stream copy.
- Approximate: average shot length figures by period (Bordwell 2006), not checked against a shot database this session.
- Unverified: how long generated clips take to settle at the head across models (0.1-0.5 s is practice, from one local model).

## Open questions

- Do hosted models (Veo, Kling) show head settle frames, and how many?
- Is a J or L cut worth cutting a multi-shot generation apart for, or do models' own cuts already carry dialogue well?

## Search plan

Four tracks; every refresh runs at least one query on each, scoped to the time since the last refresh.

Subject:

- `film editing technique cutting on action pacing <year>`
- `Murch rule of six editing <year>`

Tooling:

- `path:SKILL.md "video editing"` on GitHub code search; skills.sh weekly installs for `video editing`
- `https://registry.modelcontextprotocol.io/v0/servers?search=video%20editing`

Practice:

- `AI video editing generated clips cut <month> <year>`
- `ffmpeg scene detection trim concat frame accurate <year>`

Testing:

- `automatic video editing evaluation benchmark <year>`
- `path:SKILL.md editing evals`

Best sources (primary first): Murch, In the Blink of an Eye; Dancyger, The Technique of Film and Video Editing; Reisz and Millar; the ffmpeg filter documentation. Noisy: listicles of transition types without reasons.

## Findings log

Newest first. `Track` is subject, tooling, practice, or testing.

### R-20270101-1 · 2027-01-01 · How even a cut may be: shot lengths of 134 films
- Summary: Bordwell counts pace by mean shot length and tells a steady beat from an irregular one (pp. 46, 131). Measured: spread (standard deviation / mean) over runs of 13 shots, 145,319 shots of 134 Hollywood films 1935-2005: middle 0.74, 1 in 100 under 0.30. Held out, 200 annotated phone videos: middle 0.67, 0.8% of 126 runs under 0.30. Our own trailers: 0.18 to 0.19 (13 shots, ten cuts of one film) and 0.15 (6 shots); under 0.2 lie 2 in 10,000 runs of the films. Fifteen shots within 40% of their mean, planted in each film, were found in 134 of 134; within 50% in 96. In 25 cinema trailers and 18 old television adverts (archive.org, cuts found by ffmpeg at three thresholds) one or two of each were marked, middle 0.77 and 0.75, so the limit holds for short pieces too; the trailers were marked in the fast run of one-second shots before the end, which is meant. In whole films the mark comes once in 434 shots. In 1,153 released films a higher spread did not go with a better rating (-0.12 points per doubling, -0.21 to 0.05), so the mark says unusual, not bad. Scene detection found 8 of 12 cuts in one of our videos and would have called an even cut varied, so the script reads cut lists only.
- Track: subject
- Sources: David Bordwell, The Cinema of Eisenstein, 1993 (paraphrased; no text copied); https://github.com/DrNickRedfern/hollywood-hawkes; https://github.com/wentaozhu/AutoShot; https://github.com/astaileyyoung/CinemetricsFilmSample
- Magnitude: 0.3
- Applied: C-20270101-1

### R-20261222-1 · 2026-12-22 · Generated takes of 30 to 60 s, and the cuts inside them
- Summary: `time-pressure` said that generated clips run 5 to 15 s. Some models make 30 to 60 s at once, and they cut inside the take unless the prompt asks for one continuous shot. The book rules stand.
- Track: subject
- Sources: https://kling.ai/document-api/api/usage-guide/kling-4-0.md, https://dev.meta.ai/docs/skills/muse-video-2-guide.md
- Magnitude: 0.2
- Applied: C-20261222-1

### R-20261114-1 · 2026-11-14 · Time-pressure tags (Sculpting in Time)
- Summary: New entry: still/flowing/rushing tag per shot, flag fast cuts of still frames, regenerate a shot that will not cut. Long takes marked partly applicable to 5-15 s clips. Motion-measure script skipped. Book rules, unverified.
- Track: subject
- Sources: Andrey Tarkovsky, Sculpting in Time, 1986, ch. I and V (paraphrased; no text copied)
- Magnitude: 0.1
- Applied: C-20261114-1

### R-20261113-2 · 2026-11-13 · Early pick-up of a move as a tension beside cut-on-action (Murch)
- Summary: One line: an early pick-up from a new angle can jar, to be judged by watching, not a rule. Book view, unverified.
- Track: subject
- Sources: Walter Murch, Suddenly Something Clicked, 2025 (paraphrased; no text copied)
- Magnitude: 0.1
- Applied: C-20261113-2

### R-20261113-1 · 2026-11-13 · Draft cut review: structure map and draft-cut failures (Documentary Storytelling)
- Summary: New entry draft-cut-review: a structure map (section times, loudness peaks, cut times, train start) and the draft-cut failure list. The map was tried on one 148 s local cut and flagged real faults (transit as loud as the crash, even cut rhythm, train at 30 percent); failure list is book rule, unverified.
- Track: subject
- Sources: Sheila Curran Bernard, Documentary Storytelling, 5th ed. (paraphrased; no text copied)
- Magnitude: 0.2
- Applied: C-20261113-1

### R-20261004-1 · 2026-10-04 · Initial research
- Summary: Built from the research brief §3 editing row (subject: Murch's six with his weights, J and L cuts, match and smash cuts, cut on action, average shot length), the ffmpeg filter documentation (tooling: trim, atrim, concat, scene detection; checked this session), the S5 exit check on the S2 render (practice: internal cuts at 6.000 s and 10.458 s, 336 frames conformed to 14.000 s), and TESTING.md (testing: a cut list file and a conform whose length matches it are checkable evidence).
- Track: subject
- Sources: https://ffmpeg.org/ffmpeg-filters.html
- Magnitude: n/a (initial)
- Applied: C-20261004-1
