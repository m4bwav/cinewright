---
title: Measuring voice consistency
slug: voice-measure
summary: What voice measure and voice check prove (pitch, range, pace) and what they do not (identity); score identity by comparing voices, not against one fixed limit; the ear test.
tags: [voice, qc, pitch, speaker-similarity, measure]
last_checked: 2026-12-22
sources: ["SpeakerSleuth, arXiv 2601.04029 v2, 2026-04, table 2 (compare or judge)", "DRAMA-Eval, arXiv 2610.31796, 2026-10, tables 2 and 3 (sameness between lines)", "LoopTTS, arXiv 2608.28970, 2026-08, appendix D.5 (emotion lowers the score)", "arXiv 2607.15694 v3, 2026-12-19 (encoders compared, missed clones, errors across styles)", "https://github.com/0xShug0/audio.cpp/blob/main/docs/models/speaker_encoders.md (tool, clip length)", "https://github.com/FunAudioLLM/CosyVoice (evaluation table, Human row)", "https://github.com/speechbrain/speechbrain/blob/develop/speechbrain/inference/speaker.py (default 0.25)"]
---

# Measuring voice consistency

## Rules

- `voice check <project> --character <id> --clip <line> --text "<line>"` compares the line's median pitch with the character's neutral refs (limit `tolerance_st`, default 2 semitones) and its pace (25%). DRIFT fails; UNSURE means the measurement was noisy.
- A gap of 5 semitones or more is another voice (wrong gender or age): regenerate, never fix it in the mix.
- Pitch and pace pass a wrong voice in the same register. Identity needs an ear or a speaker-embedding model.
- Embedding check: ask "whose voice is nearest?", not "is the score above X?". Score the line against its own character's clips and against the rest of the cast. It passes when its own character is nearest and the score lies in the range that this character's clips have among themselves.
- Score it against another clip of the character than the one it was cloned from. The source clip flatters the clone.
- Score an angry line against the angry clip. Against the neutral clip an emotional line scores lower and is still the same person.
- One model for the whole film, 4 s of speech or more per clip.
- Tools (not tried here): audio.cpp embeds clips with WeSpeaker or ReDimNet2+ on the CPU and sorts a folder of lines (`speaker_verification`). In Python: SpeechBrain ECAPA. Not `wavlm-base-plus-sv`: among 1,167 voice actors it named the right one for 27 % of the clips, ECAPA for 87 %, ReDimNet for 93 %.
- Do not ask an audio-language model whether two clips are the same person.
- Measure the line alone: music and effects under it corrupt pitch.
- Same voice, different sound (room, mic): EQ-match to the reference, then reverb, then one room tone under the scene (cinewright-sound).

## Numbers

- Adult median pitch (textbook): men about 85-155 Hz, women about 165-255 Hz.
- Naming the right voice among three: embedding models 83-99 %. Yes or no at a fixed limit: 52-65 %. The best of 12 audio-language models: 82 % and 65 %.
- Sameness between the lines of one character (WavLM, 1 is identical), English and Chinese. The same words for every line, no clip: 0.40-0.47 and 0.58-0.62 (Qwen3-TTS, MiniMax H3, FireRedTTS3). One reference clip and a direction for each line: 0.69 and 0.67 (VoxCPM2), but 0.45 and 0.55 with MiMo-Audio. The best dialogue engine, from clips: 0.77 and 0.78. Two real recordings of one person: 0.73 and 0.76.
- Acting moves the score. Ten voice actors: 2.6 % errors inside one style, 25 % across styles. Three engines on emotional lines: 0.67-0.72 against a neutral clip, 0.65-0.77 against clips with the same emotion, and the order of the engines turned round.
- Errors by clip length, clean English reading, 40 voices: 3-8 % at 1 s, 0-0.1 % at 4 s.
- A fixed limit on a general English model missed 78 % of good clones of Japanese voice actors when it knew the actors from other recordings than the cloned ones.
- ECAPA calls it the same speaker above a cosine of 0.25 (SpeechBrain default).
- Pace: conversational English about 150-160 words a minute; `voice measure` counts pauses inside the line.

## Verify

- A known male and female clip differ by about 12 semitones (89 Hz and 180 Hz in the 2026-10-07 test).
