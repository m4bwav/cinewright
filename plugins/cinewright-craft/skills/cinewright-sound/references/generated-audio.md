---
title: Generated audio
slug: generated-audio
summary: Treat a video model's audio as a guide track: resample to 48 kHz, keep usable dialogue, replace or cover its effects and ambience, hide generation seams under room tone.
tags: [sound, ai-video, generated-audio, dialogue, resample]
last_checked: 2026-12-22
sources: ["Tomlinson Holman, Sound for Film and Television, 3rd ed., 2010", "cinewright S2 render, 2026-10-03 (practice)", "StemCue, arXiv:2612.17710, 2026-12-10", "https://huggingface.co/tencent/HunyuanVideo-Foley", "https://docs.dev.runwayml.com/api (mirelo_sfx_2_1)", "https://elevenlabs.io/docs/changelog", "https://huggingface.co/inworld/voice-isolator"]
volatile_claims: ["Kling, LTX and Omni pages state no sample rate for generated clips", "ElevenLabs SFX v2 is removed 2027-03-01"]
---

# Generated audio

## Rules

- Probe first: `ffprobe -show_streams` gives the codec, sample rate and channels. Generated audio is often AAC at a low rate (32 kHz seen in a local model's output, 2026-10-03); resample to 48 kHz with a good resampler before mixing (`aresample=48000:resampler=soxr` when ffmpeg has soxr, else plain `aresample=48000`). The makers' pages for Kling, LTX and Omni give no sample rate (2026-12-22), so probe every clip.
- Split the model's track by use: dialogue you keep goes to the dialogue track; its effects and ambience are replaced by your own layers or kept low under them.
- When speech and sound sit on one track: Inworld Voice Isolator (open weights, Apache-2.0, 48 kHz; untested here). `voice-isolate take.wav voice.wav` writes the voice and, beside it, everything else; the two add up to the input folded to mono, so keep the stereo original. It does not pick one speaker out of several, and it does not repair a bad voice. The voice file also serves as the dialogue stem for the loudness gap in entry mix-and-loudness.
- Generated dialogue: keep it if lip sync and the line are right; else replace the line with a generated or recorded voice and keep the picture (cinewright-script, entry dialogue-for-generated-voices).
- Seams: each generation has its own noise floor and room. Lay continuous ambience and room tone across the whole scene, crossfade model audio over 2-4 frames at each cut (cinewright-edit, entry j-and-l-cuts).
- Sound made from the silent picture by a video-to-audio model: ask for ambience, effects and foley as separate takes, never one finished track. Each can then be moved or redone. In one study stems made apart also came closer to the real mix than one baked track.
- Tools for that when sfxwright is absent: HunyuanVideo-Foley (open weights; its licence excludes the EU, the UK and South Korea), or Mirelo SFX 2.1 (hosted, stereo, can keep the speech). From words alone: ElevenLabs SFX v3 (hosted; set `model_id` to `eleven_text_to_sound_v3`, because the API still defaults to v2, which is removed on 2027-03-01). None tested here.
- Effects in sync: models place impacts loosely. Put hard effects on the frame of contact (synchresis, entry chion-terms).
- Levels: model audio arrives far below delivery level (-29.6 LUFS integrated in the S2 render). Do not normalise each clip; mix, then set the loudness of the whole mix once (entry mix-and-loudness).
- Rights: music a model generates or a library provides needs its terms checked before public release; write the source in `sound/plan.md`.

## Numbers

- Delivery: 48 kHz, 24-bit PCM masters; AAC 48 kHz at 192 kb/s or more for web files only at the end.

## Pitfalls

- Normalising each shot to the target, then joining: the levels jump at every cut and the sum overshoots.
- Mixing at 32 kHz: the top octave is gone and resampling at export adds artifacts.

## Verify

- `ffprobe -v error -select_streams a -show_entries stream=sample_rate,channels mix.wav` reads 48000 and the planned channels.
