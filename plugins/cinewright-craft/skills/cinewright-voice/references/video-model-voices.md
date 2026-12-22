---
title: Voices from video models
slug: video-model-voices
summary: Keep a voice when the video model speaks the line itself: which models take a voice sample and the words that bind it, which have only your description, and the repair when a voice drifts.
tags: [voice, video-model, voice-reference, kling, muse, seedance, happywan, veo]
last_checked: 2026-12-22
sources: ["https://kling.ai/document-api/api/usage-guide/kling-4-0.md (voices, elements)", "https://kling.ai/document-api/api/video/4-0/voice-customization.md (sample)", "https://kling.ai/blog/kling-3-subject-binding-character-consistency (talking video)", "https://dev.meta.ai/docs/skills/muse-video-2-guide.md (sample, wording, two speakers)", "https://dev.meta.ai/docs/muse-video.md (voices can change)", "https://docs.byteplus.com/en/docs/modelark/seedance-2-5-prompt-guide (wording)", "https://www.alibabacloud.com/help/en/model-studio/happywan-video-generation-prompt-guide (wording)", "https://platform.minimax.io/docs/guides/video-generation.md (H3 samples)", "https://platform.minimax.io/docs/api-reference/video-generation-v2-create (H3 wording)", "DRAMA-Eval, arXiv 2610.31796, 2026-10, table 3 (sameness between lines)", "ComfyUI-MiniMaxH3Mod README v0.2.6, 2026-11 (wrong gender)"]
volatile_claims: ["Kling 3.0 and 4.0 bind a voice to an Element from 5-30 s of speech; 4.0 takes up to 3 voices a task", "which models take a voice sample, and how many", "Veo 3.1 and Gemini Omni take no voice sample"]
---

# Voices from video models

## Rules

- A line that matters: do not let the video model speak. Make it from the locked voice and the picture to it (entry picture-to-voice).
- If the model speaks, give it the locked reference: one clean speaker, no music. Name the person, the sample and the exact line together.

| model | sample | words that bind it |
|---|---|---|
| Kling 4.0, 3.0 | 5-30 s, or a 3-8 s talking video | make a custom voice and bind it to the character's Element; 4.0 also takes up to 3 voices directly, in nine languages |
| Muse Video 2 | 10-12 s, up to 5 clips | `Maya from @Image1 speaks with the voice of @Audio1 and says, "Welcome back."` |
| Seedance 2.5, 2.6 | up to 10 clips | `Image 1 depicts John and uses the voice timbre from Audio 1.` |
| HappyWan | up to 10 clips, 45 s together | `Use @Audio1 for the female lead's speaking voice. Do not use the original dialogue, music, or other sounds.` |
| MiniMax H3, reference mode | up to 3 clips of 2-15 s, 15 s together | `Voice timbre follows reference audio 1.` |

- With a sample attached, leave out words for the voice ("deep", "bright"): Muse follows the adjectives instead of the sample (Meta).
- Always write the line. Without one the model may say the words of the sample (Meta).
- A sample is a hint, not a lock: "a voice can change from one clip to the next" (Meta). Score every clip (entry voice-measure).
- One speaker per clip. Similar voices blend into one, and often the wrong mouth speaks (cinewright-genvideo, `model-choice`).
- Another speaker in the next clip of a chain: take the sound off the previous clip first, or its voice carries over (Meta).
- Words only (Veo 3.1, Gemini Omni): keep the `voice` string the same to the letter in every shot. The compiler does. Expect drift and plan a repair.
- Words are no lock. Made line by line from the same description, MiniMax H3's lines for one character scored 0.44 for sameness in English; the best speech engine, from a reference clip, 0.77 (DRAMA-Eval).
- MiniMax H3 with a sample: a man's voice came back as a woman's in one toolmaker's test. Its licence bars the USA, the EU, the UK and South Korea without a permit (cinewright-genvideo, `minimax-h3`).
- Repair. Lips and acting are right: convert the take's speech to the reference voice (entry voice-conversion). Words or timing change: new line, then lip sync (entry picture-to-voice).
- A line you will replace: ask for clean dialogue, no music, low ambience; cinewright-sound rebuilds the bed.

## Pitfalls

- Extending a clip loses the voice unless speech runs into its last second (Veo).
- A refine or upscale pass (H3 two-stage and similar) can drop the cloned voice: keep the stage-1 audio and mux it back (one maker's report, untested).
- One take's voice as the reference for the next: drift adds up. Always sample from the locked bank.
