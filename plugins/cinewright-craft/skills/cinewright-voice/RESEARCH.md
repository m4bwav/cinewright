# Research: cinewright-voice

Findings that back [SKILL.md](SKILL.md). Changes they caused are logged in [CHANGELOG.md](CHANGELOG.md); procedural lessons live in [LEARNINGS.md](LEARNINGS.md); test runs and their evidence in [TESTS.md](TESTS.md); dependencies in [SETUP.md](SETUP.md); schedule and state in `evergreen.json`. Protocol: [MAINTENANCE.md](MAINTENANCE.md).

Topic: Consistent character voices for AI video: voice sheets, voice design and cloning (open and hosted TTS), reference clips from generated takes, voice conversion, video-model voices and lip-sync, measuring drift, rights and consent; local routes through ComfyUI and Ollama. Tier `fast`. Last refresh 2026-10-07; claims re-checked 2026-12-22; next due in `evergreen.json`.

## Current understanding

- Settled (craft): a voice sheet plus a replayable reference clip plus a pronunciation list is how animation, games and audiobooks keep a voice (GDC Vault 2010, 2016; ACX; CMOS Shop Talk 2019).
- Settled (engines, 2026-10-07): design-then-clone is the documented open recipe (Qwen3-TTS, Apache-2.0); hosted ElevenLabs locks a voice by voice_id + model + settings + seed. Licences differ per engine (table in references/voice-engines.md).
- Settled (video models, 2026-12-22): only Kling (3.0 and 4.0) binds a custom voice across shots; prompt-only models drift; the fix is voice conversion (keep timing) or regenerate plus lip-sync.
- Settled (local, 2026-12-22): ComfyUI core has no local speech model; TTS Audio Suite is the maintained pack. Ollama speaks with fixed voices only. gemma4 with the audio capability transcribes roughly and misjudges speaker gender (tested 2026-10-07).
- Settled (measure, tested 2026-10-07): stdlib YIN pitch separates male and female clips by about 12 semitones; music under a line corrupts it. Identity needs an ear or a speaker-embedding model with a per-character baseline.
- Unverified: Flow Voice Ingredients for Veo (one blog), per-engine VRAM beyond Qwen3-TTS, whether Seedance's audio references hold a voice across shots.

## Open questions

- TTS Audio Suite's licence: resolved 2026-12-22. The code is MIT; GitHub cannot name it because the file also lists each engine's own licence.
- Does any engine persist a speaker embedding the suite exposes (Qwen3 x-vector, Chatterbox conds)?
- SIM floors across emotional takes of the same character: no source sets one.
- Will Ollama document audio input outside MLX? Resolved 2026-12-22: yes, with `gemma4:e2b` and a transcription endpoint.
- Does VoxCPM2 hold a designed voice better than Qwen3-TTS over twenty lines? Both run in the same pack.

## Search plan

Four tracks; every refresh runs at least one query on each, scoped to the time since the last refresh.

Subject:

- GitHub API `repos/QwenLM/Qwen3-TTS`, `repos/index-tts/index-tts`, `repos/resemble-ai/chatterbox` (releases, licence)
- ElevenLabs changelog; `kling.ai/blog voice`; `Veo voice reference <month> <year>`

Tooling:

- `api.github.com/repos/diodiogod/TTS-Audio-Suite` (pushed_at, releases); `search/repositories?q=comfyui+tts&sort=updated`
- `github.com/ollama/ollama/releases` grep audio; `path:SKILL.md "voice" "reference audio"`
- https://elevenlabs.io/docs/changelog, https://docs.comfy.org/changelog, `repos/0xShug0/audio.cpp/releases`

Practice:

- `AI film consistent character voice <month> <year>`; HN Algolia "voice changer veo"
- `NO FAKES Act House markup`; `AI Act Article 50 code of practice`
- Official forums and discussion pages: https://github.com/diodiogod/TTS-Audio-Suite/discussions, https://github.com/ollama/ollama/issues, https://forum.comfy.org/, https://discuss.huggingface.co/

Testing:

- `site:arxiv.org speaker similarity zero-shot TTS <year>`; seed-tts-eval releases

## Findings

### R-20261222-1 · 2026-12-22 · Claims re-check: Ollama speaks, Kling 4.0 binds voices, Seed-VC is archived · m 0.6
- Tracks: subject, tooling (claims only; the other tracks were not searched)
- Wrong before this check: "Ollama has no TTS". Version 0.40.9 added speech (`phonon`, English, fixed voices, 24 kHz mono; `lfm3-audio` in 18 languages) and an endpoint; no cloning is documented. Changed: TTS Audio Suite 5.9.2 to 6.3.1 (2026-12-18), 24 engines, MIT code; ComfyUI core still has no local speech model but reaches hosted voices through partner nodes; Kling 4.0 (API 2026-10-28) makes a voice from 5-30 s of one clean speaker, binds it to an Element and takes up to three a task; Seed-VC archived, its method runs on in audio.cpp; ElevenLabs Voice Changer v2 (2026-12-14); VoxCPM2 is Apache-2.0; CosyVoice moved to the QwenAudio organisation.
- Unchanged: Eleven v4 is the newest ElevenLabs model (launch discount over, $0.08 per 1,000 characters), Qwen3-TTS Apache-2.0 with voice design and cloning, IndexTTS-2.5 newest, no custom voice input found for Veo 3.1. NO FAKES Act: on the Senate calendar since 2026-06-24, not law. EU marking duty: the grace period for older systems ended 2026-12-02.
- Judges of naturalness, weaker than the entry said: SpeechJudge's 77-79% falls to 58% on pairs from other engines, and it often follows the order of the two clips; between two takes of one engine no judge passed 60%. A panel of five score predictors ranked 12 of 13 same-voice engine upgrades against the listeners. UTMOST (weights CC BY-NC 4.0) scores how well a line meets the asked emotion; its authors know of no earlier predictor that does.
- Sources: https://docs.ollama.com/capabilities/speech, https://docs.ollama.com/capabilities/audio, https://github.com/ollama/ollama/releases, https://github.com/diodiogod/TTS-Audio-Suite, https://docs.comfy.org/changelog, https://kling.ai/document-api/usage-guide/kling-4-0.md, https://github.com/Plachtaa/seed-vc, https://github.com/0xShug0/audio.cpp, https://elevenlabs.io/docs/changelog, https://elevenlabs.io/pricing/api, https://github.com/OpenBMB/VoxCPM, https://arxiv.org/abs/2612.18832, https://arxiv.org/abs/2612.08475, https://github.com/sarulab-speech/UTMOST, https://digital.nemko.com/news/eu-ai-act-article-502-marking-deadline-hits-legacy-ai-systems, congress.gov API (S. 4591, H.R. 8915)
- Led to: C-20261222-1

### R-20261029-1 · 2026-10-29 · Voxtral 3 from Mistral: hosted TTS, not a local route yet · m 0.1
- Tracks: subject, tooling
- Mistral released Voxtral 3 on 2026-10-20: Mini TTS 3 (35+ languages, $13 per 1M characters), Small Transcribe 3 (50+ languages, diarization, $0.004/min; vendor chart puts it near 4% WER on FLEURS, ahead of Whisper), Mini Transcribe 3 (4B) and a sub-500 ms realtime transcriber, plus a LiveKit voice-agent SDK. The page names no open weights or licence; self-hosting is "contact sales". So it is not a candidate for the local voice route; at most a hosted option for temp lines and for transcribing takes to check lip-sync text. Re-check for open weights at the next refresh.
- Sources: https://mistral.ai/news/voxtral-3/
- Led to: nothing yet

### R-20261007-1 · 2026-10-07 · Baseline research for a new unit · m 0.6
- Tracks: subject, tooling, practice, testing
- Two research passes and a local test; full notes with sources in the repository's ai-docs/research/2026-10-07-voice-consistency.md.
- Led to: C-20261007-1
