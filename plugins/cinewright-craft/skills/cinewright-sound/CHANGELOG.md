# Changelog: cinewright-sound

Every change to [SKILL.md](SKILL.md) and its companions, newest first, each with the reason. Reasons cite findings in [RESEARCH.md](RESEARCH.md) (`R-`), lessons in [LEARNINGS.md](LEARNINGS.md) (`L-`), and test runs in [TESTS.md](TESTS.md) (`T-`). State in `evergreen.json`. Protocol: [MAINTENANCE.md](MAINTENANCE.md).

Entry shape: `### C-YYYYMMDD-n · date · one-line summary`, then `because:`, `files:`, and a sentence on what changed.

### C-20270102-1 · 2027-01-02 · Two voices at once, a set in the room, a line through a wall, in numbers (0.6.48)
- because: R-20270102-1
- files: references/sound-perspective.md, references/sound-layers.md, references/mix-and-loudness.md
- `voice_treatment: speaker` had no numbers, overlapping lines had no rule, and the advice to blur music under a line was untested. It is tested now and saves no words.

### C-20270101-1 · 2027-01-01 · Cuts go to the downbeat only when music leads (0.6.46)
- because: R-20270101-1
- files: references/audio-qc.md, references/music-spotting.md
- The one rule that contradicted two other entries has its condition now; the spotting plan names the few moments where picture, cut and music meet.

### C-20261222-4 · 2026-12-22 · Where to get a dialogue stem from a one-track take (0.6.41)
- because: R-20261222-5
- files: references/generated-audio.md, references/mix-and-loudness.md
- The loudness gap check needed a dialogue stem that generated clips do not come with. An open voice isolator is named, with what it cannot do.

### C-20261222-3 · 2026-12-22 · A better sync score to sort takes with (0.6.41)
- because: R-20261222-4
- files: references/audio-qc.md
- SyncReward is named beside Synchformer with both agreement figures. The rule stays: a sync score flags a take, it never rejects one.

### C-20261222-2 · 2026-12-22 · Generated sound: separate stems, and which tools (0.6.41)
- because: R-20261222-2
- files: references/generated-audio.md, evergreen.json (claims, event)
- Ask a video-to-audio model for ambience, effects and foley apart. Three tools are named with the limit that matters for each. The sample-rate rule says that the makers give no number.

### C-20261222-1 · 2026-12-22 · Mix at most 5 LU above the dialogue; R128 version 5 (0.6.41)
- because: R-20261222-1
- files: shared/vocab/loudness-targets.md (copied to references/), references/mix-and-loudness.md, shared/lib/cine.py (preset text)
- The targets did not move. New is a check for TV and streaming: measure the mix and the dialogue stem, and keep the gap within 5 LU by lowering the rest, not by raising the dialogue.

### C-20261213-1 · 2026-12-13 · mix-and-loudness: short promo and launch film norms (0.6.37)
- because: technique harvest earshot-launch-norms (Leonxlnx/earshot docs/launch-video-sound.md, MIT; numbers in our words, an observation of seven films, not a standard). harvestwright: earshot-launch-norms https://github.com/Leonxlnx/earshot/blob/main/docs/launch-video-sound.md tier - 2026-12-13
- files: references/mix-and-loudness.md (Notes bullet, source added)

### C-20261204-1 · 2026-12-04 · AAC encoder delay check for muxes outside ffmpeg
- because: technique harvest Leonxlnx/tastecode-v0.5-launch-film (MIT, method only); measured 0 samples late through ffmpeg, 1024 with the edit list off
- files: references/audio-qc.md (Verify)

### C-20261201-1 · 2026-12-01 · voice captions: narration cues to a readable SRT (0.6.34)
- because: harvest d12-papermorph (DozenTwelve/Papermorph, MIT, captions rule in its core/sound reference): a cue wider than 42 columns (about 3 s of speech) is cut at the clause mark nearest its middle, else at the nearest space when over by a fifth, and each piece starts at its share of the characters. Held-out 6-cue list: 5 cues wider than 42 before, 0 after. Written fresh from the harvest notes.
- files: SKILL.md (Step 4), shared/lib/cine.py (`voice captions`), tests/test_cine.py, .gitattributes (LF for *.py so the shared/lib budget reads the same on Windows)

### C-20261129-1 · 2026-11-29 · voice fit: narration cues fitted to the timeline
- because: harvest mt-party (MengTo/a-long-expected-party, MIT): a timeline-driven film fits each spoken cue to the gap before the next by a capped, pitch-kept speed-up. Held-out 6-cue list: overlaps 4 (4.40 s) placed as-is, 1 (0.09 s) after fit.
- files: SKILL.md (Step 4), shared/lib/cine.py (`voice fit`), tests/test_cine.py
- Step 4 points to `CINE voice fit`, which reports rate, room and leftover overlap per cue and prints the adelay/atempo/amix chain.

### C-20261114-1 · 2026-11-14 · Reduced sound, music as refrain (Sculpting in Time)
- because: book distillation (technique-harvest), R-20261114-1
- files: references/sound-layers.md, music-spotting.md
- One real source for a quiet sequence; a cue returns an earned feeling and never rescues a weak scene. Book rules, unverified.

### C-20261113-2 · 2026-11-13 · Speech-to-music tags per layer, same-tag warning, film-level density (Murch)
- because: book distillation (Walter Murch, Suddenly Something Clicked, 2025, leftovers after C-20261106-1), R-20261113-2
- files: references/sound-layers.md
- Each layer tagged speech, middle or music; flag a moment whose two loudest layers share a tag; plan density over the whole film. Book rules, unverified; no sound-plan script exists, so the warning is a manual check.

### C-20261106-1 · 2026-11-06 · Rule of two and a half, worldizing (Murch)
- because: book distillation (Murch, *Suddenly Something Clicked*, 2025), pre-approved
- files: references/sound-layers.md, references/mix-and-loudness.md
- Layers followed per moment, group footsteps, reverb to push music back. Book rules, unverified on generated audio.

### C-20261106-2 · 2026-11-06 · Sfxwright, when installed
- because: user request
- files: SKILL.md (sfxwright note)
- Hand sound effects to sfxwright when present and read its sounds.json; this plugin's own steps stay as the fallback.

### C-20261015-1 · 2026-10-15 · Sound, music and sync checks
- because: cinewright-qc:R-20261015-1 (audio, human-practice and practitioner tracks)
- files: references/audio-qc.md
- MovieLabs audio fault words, lip-sync tolerances, per-stem quality scores, tempo checks, every effect needs a visible cause, sync metrics and spectrograms as flags only.

### C-20261006-1 · 2026-10-06 · Conform effects and foley to a cue's tempo
- because: R-20261006-1
- files: references/conform-to-tempo.md, references/INDEX.md, SKILL.md
- New entry conform-to-tempo (tempo match, then warp, then cut; Rubber Band ratios 0.75-1.35; beats, eighths and triplets; quiet edit points; stereo correlation before mono; active RMS; report unheard until auditioned). SKILL.md Step 2 gains one line pointing to it. Description unchanged (the evals cover triggering).

### C-20261004-2 · 2026-10-04 · Description tuned (S6)
- because: T-20261004-2, L-003
- files: SKILL.md
- Description tuned for triggering: the description says a film's clips and ends the Use clause with "not podcasts or making music"

### C-20261004-1 · 2026-10-04 · Created as an evergreen unit (cinewright S5)
- because: user request, R-20261004-1, L-001, L-002
- files: SKILL.md, references/, needs.json, RESEARCH.md, LEARNINGS.md, TESTS.md, evals/evals.json, evergreen.json, MAINTENANCE.md
- Initial version. Tier `moderate`, interval 30d. Lessons L-001 and L-002 recorded at creation from the S5 exit check. First test run is logged in TESTS.md.
