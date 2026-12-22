# cinewright-analyze learnings

Lessons from using [SKILL.md](SKILL.md). Findings with sources are in [RESEARCH.md](RESEARCH.md), changes in [CHANGELOG.md](CHANGELOG.md), test runs in [TESTS.md](TESTS.md).

## L-20261111-1 `room-by-eye-too-wide` (2026-11-11)

A Project Nexus level sized its first room as a multiple of a sample box read off contact-sheet thumbnails; it came out about 16 H wide against a film room of about 6 H. Measure in character heights on a full-size frame (room-scale).

## L-20261111-2 `phase-pan-fails-on-cel` (2026-11-11)

Whole-frame phase correlation gave steps of -176 to +200 px between frames on the benchmark's flat cel pan: moving characters swamp a flat background. On cel animation read pans off shared landmarks. Fixed 2026-11-11: `pan` now defaults to ORB matches with a RANSAC similarity fit; the benchmark 0-40 s gives clean ramps and zeros when static. One spike pair (+408/-375 px) at about 1.6 s sits on a title or cut; split ranges at cuts from `shots`.
