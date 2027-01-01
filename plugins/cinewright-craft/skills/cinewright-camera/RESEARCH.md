# Research: cinewright-camera

Findings that back [SKILL.md](SKILL.md). Changes they caused are logged in [CHANGELOG.md](CHANGELOG.md); procedural lessons live in [LEARNINGS.md](LEARNINGS.md); test runs and their evidence in [TESTS.md](TESTS.md); schedule and state in `evergreen.json`. Protocol: [MAINTENANCE.md](MAINTENANCE.md).

Topic: Cinematography and lighting for AI video: lens choice, depth of field, exposure, frame rate and shutter, aspect and framing, anamorphic, lighting ratios and setups, color temperature. Tier `slow`. Last refresh 2026-10-04; next due 2027-02-01.

## Current understanding

- Settled (craft): focal-length bands, 180-degree shutter (1/48 s at 24 fps), key-to-fill ratios, portrait setups, color temperatures (Brown 2016, 2018; ASC Manual 2022; RED shutter tutorial; Wikipedia color temperature).
- Settled (dates): Academy 1932, 1.85 in 1953, 2.35 by SMPTE in 1957, 2.39 from 1970 (Wikipedia aspect ratio, checked 2026-10-04).
- Settled (runtime, 2026-10-04): the render aspect stays a size the model offers; `frame_aspect` adds a composition sentence and finishing crops; the lighting string compiles verbatim under a guard.
- Unverified: how far models follow mm numbers, depth words, ratio words, shutter words and the composition sentence; each is marked in its entry.

## Open questions

- Does the 2.39 composition sentence keep heads inside the crop on hosted models? Check on the first render with a frame_aspect.
- Do kelvin numbers help or print as text on any model?

## Search plan

Four tracks; every refresh runs at least one query on each, scoped to the time since the last refresh.

Subject:

- `cinematography lighting ratio technique <year>`
- `ASC American Cinematographer lens choice <year>`

Tooling:

- `path:SKILL.md "cinematography"` on GitHub code search; skills.sh weekly installs for `cinematography`
- `https://registry.modelcontextprotocol.io/v0/servers?search=cinematography`

Practice:

- `AI video prompt lens depth of field lighting <month> <year>`
- `video model aspect ratio 2.39 widescreen prompt <year>`

Testing:

- `camera control evaluation video generation benchmark <year>`
- `path:SKILL.md lighting evals`

Best sources (primary first): ASC Manual; Brown, Cinematography and Motion Picture and Video Lighting; American Cinematographer; vendor prompt guides for each model. Noisy: prompt packs listing camera words without tests.

## Findings log

Newest first. `Track` is subject, tooling, practice, or testing.

### R-20270101-1 · 2027-01-01 · Axial cuts in runs
- Summary: Alexander Nevsky joins whole set-ups by cuts straight in and out on one axis. So the punch-in at the turn is not the only meant straight-in cut.
- Track: subject
- Sources: David Bordwell, The Cinema of Eisenstein, 1993 (paraphrased; no text copied)
- Magnitude: 0.1
- Applied: C-20270101-1

### R-20261117-1 · 2026-11-17 · Low-key practical recipe (In Praise of Shadows)
- Summary: One or two weak warm practicals with flicker, paper diffusion, gold or lacquer catching light in places. Book rule, unverified.
- Track: subject
- Sources: Junichiro Tanizaki, In Praise of Shadows, 1933 (paraphrased; no text copied)
- Magnitude: 0.1
- Applied: C-20261117-1

### R-20261114-2 · 2026-11-14 · Filtration looks (American Cinematographer Manual)
- Summary: Mist halos stay near the source, fog spreads, double fog drops contrast and keeps near objects sharp; effect scales with light; match diffusion across adjacent shots; do not stack cancelling filters; leave a trace of reflection. Book rules, unverified on video models.
- Track: subject
- Sources: ASC, American Cinematographer Manual, 7th ed., 1993, Filters chapter, pp. 201-224 (paraphrased; no text copied)
- Magnitude: 0.1
- Applied: C-20261114-2

### R-20261114-1 · 2026-11-14 · Barely noticeable slow motion (Sculpting in Time)
- Summary: Slow motion kept slight; obvious peak slow motion is qc readable-device. Book rule, unverified.
- Track: subject
- Sources: Andrey Tarkovsky, Sculpting in Time, 1986, ch. I and V (paraphrased; no text copied)
- Magnitude: 0.1
- Applied: C-20261114-1

### R-20261113-1 · 2026-11-13 · Full-size read cues for huge things (Filming the Fantastic)
- Summary: One line: slow motion by the square root of scale, deep focus, wear at the right grain size; else it reads as a toy. Book rule, unverified on our models.
- Track: subject
- Sources: Filming the Fantastic: A Guide to Visual Effects Cinematography (Mark Sawicki, 2nd ed.) (paraphrased; no text copied)
- Magnitude: 0.1
- Applied: C-20261113-2

### R-20261004-1 · 2026-10-04 · Initial research
- Summary: Built from the research brief §3 cinematography and lighting rows (subject), the RED shutter tutorial and Wikipedia pages on aspect ratio, color temperature and anamorphic format (checked this session), the S2 render's prompts (practice: the look string is the only style carrier, so new style fields join it), and TESTING.md (testing: verbatim guard and LENS and MOVE warnings are checkable).
- Track: subject
- Sources: https://www.reddigitalcinema.com/red-101/shutter-angle-tutorial, https://en.wikipedia.org/wiki/Aspect_ratio_(image), https://en.wikipedia.org/wiki/Color_temperature, https://en.wikipedia.org/wiki/Anamorphic_format
- Magnitude: n/a (initial)
- Applied: C-20261004-1
