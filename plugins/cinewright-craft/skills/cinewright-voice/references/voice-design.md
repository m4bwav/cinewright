---
title: Designing a new voice
slug: voice-design
summary: From sheet to locked voice: a design prompt, 3-5 candidates on one test line, pick, then lock the reference clip, engine, model, voice id, seed and settings.
tags: [voice, design, tts, elevenlabs, qwen3-tts]
last_checked: 2026-12-22
sources: ["https://github.com/QwenLM/Qwen3-TTS (design, then clone)", "https://elevenlabs.io/docs/eleven-creative/voices/voice-design.md (words to avoid, preview text)", "https://elevenlabs.io/docs/overview/capabilities/voices.md (length of the description)", "https://elevenlabs.io/docs/api-reference/text-to-voice/design.md (design models, preview length)", "https://elevenlabs.io/docs/api-reference/text-to-speech/convert.md (default model and settings, seed)", "https://elevenlabs.io/docs/overview/capabilities/text-to-speech/eleven-v4.md (settings, changes over time)", "PromptDub, arXiv 2612.29967, 2026-12 (directions)", "Judith Weston, Directing Actors, 25th anniversary ed., 2021"]
volatile_claims: ["an ElevenLabs API call that names no model uses an old one", "Eleven v4 has two settings: stability and similarity"]
---

# Designing a new voice

## Rules

- Design prompt, one paragraph: age and gender, pitch, pace, timbre, accent, energy, recording quality ("dry studio recording, close mic, no music"). No effect words (reverb, echo, phone, tape): they hurt the result (ElevenLabs).
- Test line: one sentence of 8-15 s that fits the character and holds a question, a name from `pronounce`, and a number. Same line for every candidate.
- Make 3-5 candidates, play them to the user, keep one. Do not keep two "nearly right" voices.
- Lock immediately, before any film line: save the chosen candidate's audio as `voices/<id>/neutral.wav` with its exact words, and write engine name, model, version, voice id, seed and every setting into voices.json.
- Then generate every line from that reference (clone), never from the design prompt again. Qwen3-TTS documents exactly this: VoiceDesign makes the clip, `create_voice_clone_prompt` turns it into a reusable prompt, `generate_voice_clone` speaks each line.
- Hosted (ElevenLabs): the voice is voice_id + model_id + voice_settings + seed together; changing the model changes the voice. Name the model in every API call (`eleven_ttv_v4` to design, `eleven_v4` to speak); without it the API takes an old one.
- Eleven v4's behavior "may shift over time", says ElevenLabs. Before a late pickup, make an old line again and compare it with the one in the film.
- Emotion clips: generate the same sentence angry, quiet and loud from the locked reference, keep the ones that still sound like the person.
- Range by meaning too: render one line with two different subtexts ("shut the door, and keep him out" against "shut the door, and stay with me") and keep the reading the scene needs. Engines that take free-text direction get the line's `intent` verb ("pleading with her to stay"), not an emotion tag (Weston ch. 1, ch. 4).
- In the same direction, name the scene, the delivery and where in the line the feeling turns, in 45 words at most. Given to two engines in place of plain prompts, such directions cut the error on the emotional curve by 41 % and 29 % (PromptDub).

## Numbers

- ElevenLabs settings default: stability 0.5, similarity_boost 0.75; raise stability for consistency, lower it for more acting. Eleven v4 has only these two: no style, no speed, no SSML.
- ElevenLabs design: a description of 20-1,000 characters and a preview text of 100-1,000; a longer preview is steadier.
- Qwen3-TTS clone wants about 3 s or more and the reference's transcript (`ref_text`).

## Pitfalls

- Re-designing per scene: each design call is a new person.
- Seeds are best effort on hosted engines; the reference clip is the real lock.
