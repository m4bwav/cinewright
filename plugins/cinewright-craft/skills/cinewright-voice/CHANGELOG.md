# Changelog: cinewright-voice

Every change to [SKILL.md](SKILL.md) and its companions, newest first, each with the reason. Reasons cite findings in [RESEARCH.md](RESEARCH.md) (`R-`), lessons in [LEARNINGS.md](LEARNINGS.md) (`L-`), and test runs in [TESTS.md](TESTS.md) (`T-`). State in `evergreen.json`. Protocol: [MAINTENANCE.md](MAINTENANCE.md).

Entry shape: `### C-YYYYMMDD-n · date · one-line summary`, then `because:`, `files:`, and a sentence on what changed.

### C-20261222-6 · 2026-12-22 · Design, clips and conversion follow the vendors' current pages (0.6.42)
- because: R-20261222-6, R-20261222-5
- files: references/voice-design.md (words to avoid, model names, lengths, v4 may change, directions of 45 words), references/reference-clips.md (levels, one way of speaking, the clip and its words are the master, isolators), references/voice-conversion.md (keep the length for visible lips, 48 kHz, a second speaker stays in), references/voice-sheet.md (test an accent before it goes on the sheet)
- Removed: "over 250 characters is steadier on ElevenLabs", which stands on none of its pages.

### C-20261222-5 · 2026-12-22 · OmniVoice is not for a film for sale; two engines added (0.6.42)
- because: R-20261222-5, L-009
- files: references/voice-engines.md, references/comfyui-voice.md
- Corrects the note of 0.6.41, which listed OmniVoice among engines whose licence allows commercial use. Its weights are CC BY-NC. New rows: ZONOS3-Mini and Fish Drama 3. The default engines did not change.

### C-20261222-4 · 2026-12-22 · Voice identity: compare with the whole cast, no fixed limit (0.6.42)
- because: R-20261222-4
- files: references/voice-measure.md (rewritten rules and numbers), references/voice-qc.md, SKILL.md (Step 5)
- Before: a threshold per character. Now: its own character must be nearest, measured on another clip than the cloned one, with the same emotion and 4 s of speech or more.

### C-20261222-3 · 2026-12-22 · Voices from video models: who takes a sample, and the words that bind it (0.6.42)
- because: R-20261222-3
- files: references/video-model-voices.md (rewritten)
- Before: only Kling. The dated model Wan2.6-R2V is out; the lip-sync, portrait and dubbing lines moved to `picture-to-voice`.

### C-20261222-2 · 2026-12-22 · New entry picture-to-voice: the line first, then a picture made to it (0.6.42)
- because: R-20261222-2
- files: references/picture-to-voice.md (new), references/INDEX.md, SKILL.md (Step 1 asks how the voice meets the picture; Step 5; description names lip sync and video made to a finished track), evals/evals.json (trigger-3, not run yet)
- MuseTalk is no longer recommended without its open question about a training set.

### C-20261222-1 · 2026-12-22 · Engine, tool and law claims re-checked (0.6.41)
- because: R-20261222-1
- files: references/voice-engines.md, references/comfyui-voice.md, references/ollama-voice.md, references/video-model-voices.md, references/voice-conversion.md, references/voice-qc.md, references/voice-rights.md, SKILL.md (one word), evergreen.json (claims, event)
- Corrected: Ollama can speak now, with fixed voices; the ComfyUI pack is at 6.3.1 with 24 engines and MIT code; Kling 4.0 binds voices too; Seed-VC's repository is archived; VoxCPM2 is Apache-2.0; Sora 2 cameos are gone; naturalness scores and audio judges cannot choose between two good takes. The default engines did not change.

### C-20261109-3 · 2026-11-09 · H3 audio refs are not a voice clone; dubbing chain
- because: technique harvest 2026-11 batch 2 (community posts reviewed in a separate harvest workspace), each item single-source and untested here unless stated
- files: references/video-model-voices.md (RefMods note, SAM-Audio voice extraction and line-length fitting, single report)

### C-20261109-2 · 2026-11-09 · A refine pass can drop the cloned voice
- because: technique harvest 2026-11 (community posts reviewed in a separate harvest workspace), each item single-source and untested here
- files: references/video-model-voices.md (Pitfalls)

### C-20261109-1 · 2026-11-09 · Range by subtext and an intent verb for free-text engines, from Weston
- because: book notes round5 (books/plugin-learnings, track 21)
- files: references/voice-design.md
- One line rendered with two subtexts; the line's intent verb replaces an emotion tag where the engine takes text.

### C-20261015-1 · 2026-10-15 · Voice line checks
- because: cinewright-qc's research of 2026-10-15 (audio and practitioner tracks)
- files: references/voice-qc.md
- Round trip and forced alignment for word faults, per-character speaker-similarity thresholds, glitch measures, emotion labels not cosine, MOS predictors only between takes, audio-LLM judges only as pairwise tiebreakers.

### C-20261007-1 · 2026-10-07 · Created as an evergreen unit
- because: user request, R-20261007-1, L-001, L-002, L-003
- files: SKILL.md, references/, needs.json, SETUP.md, RESEARCH.md, LEARNINGS.md, TESTS.md, evals/, evergreen.json, MAINTENANCE.md; shared/lib/cine.py (`voice measure`, `voice ref`, `voice check`), shared/schemas/voice-bible.schema.json
- Initial version. Tier `fast`, interval 14d, verify at use for the engine claims. Ten reference entries; a voice bible (`bibles/voices.json`) checked by `cards validate` and `voice check`.

## 2026-11-04

Calls voicewright when installed; bible schema accepts its added fields, so one voices.json serves both plugins.
