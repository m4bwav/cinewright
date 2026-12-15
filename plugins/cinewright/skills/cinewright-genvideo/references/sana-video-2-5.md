---
title: SANA-Video 2.5 model card
slug: sana-video-2-5
summary: NVIDIA SANA-Video 2.5 open weights (local): text only, 5, 10 or 15 s, 1344x768, 24 fps, joint stereo audio, H3's three labelled fields and [Shot N] cuts, few-step 8 or 4 steps, no refs.
tags: [model-card, sana, nvidia, local, open-weights, audio]
last_checked: 2026-12-14
sources: ["https://huggingface.co/Efficient-Large-Model/SANA-Video_2.5", "https://github.com/NVlabs/Sana/blob/main/docs/sana_video25.md", "https://github.com/NVlabs/Sana/tree/main/asset/samples", "https://github.com/NVlabs/Sana/issues/619", "https://huggingface.co/WolverBEan/SANA-Video-2.5-INT4-ComfyUI"]
model: sana-video-2-5
vendor: NVIDIA
version: "2.5"
status: current
volatile_claims: ["durations 5, 10 or 15 s only", "text only, no image or reference input", "few-step model and audio VAE under the MiniMax H3 Community License", "no native ComfyUI support"]
---
<!-- harvestwright: efficient-large-model-sana-video-2-5 https://huggingface.co/Efficient-Large-Model/SANA-Video_2.5 tier - 2026-12-14 -->

# SANA-Video 2.5 model card

## Numbers

- 16.9B: a 14.3B video stream and a 2.6B audio stream run as paired layers. Qwen3-VL-4B text encoder, up to 1,024 prompt tokens. Released 2026-11-30.
- Output 1344x768 at 24 fps, 5, 10 or 15 s, 32 kHz stereo with speech, effects and music. Height and width multiples of 32. Speech in English and Chinese.
- Text only: no start frame, no references, no voice clone. A card that needs a pinned look goes to H3 or LTX.
- Base model: 30 steps with CFG. Few-step model: 8 or 4 steps, no CFG, so no negative prompt.
- Vendor memory, BF16, no offload: about 46 GB for 5 s, 80 GB for 10-15 s. Unofficial ComfyUI nodes swap blocks to RAM (6.5 GB peak reported for 5 s at 1344x768); an INT4 port ran 5 s at 768x448 on 16 GB, untimed.
- Licences: the card says Apache 2.0, but NVIDIA's docs put the few-step model and the audio VAE under the MiniMax H3 Community License (US, EU, UK and Korea excluded, as for H3). Base model Apache 2.0; video VAE under the LTX-2.x licence.

## Rules

- The prompt is H3's text-to-video-with-audio form: `integrated_multimodal_description`, `overall_soundscape`, `non_diegetic_music` (`N/A` when empty); the compiler writes them. Short prompts are out of distribution.
- Shot 1 opens with the style; later shots `[Shot 2] At 00:05.000, the camera cuts to ...`. Cut times assume the clip length: the compiler snaps the plan up to 5, 10 or 15 s and warns.
- Dialogue: `the chef with a deep voice (S1) says: <d>[English] Line.</d>`, then `(S2)`. In 4 of 4 upstream samples with dialogue the description ends `Do not display spoken dialogue as subtitles or captions anywhere in the video. Text naturally present within the scene is allowed.` Add it by hand; the compiler does not yet.
- H3's lips-closed clause for silent people appears in 0 of 7 upstream samples; the compiler leaves it out. Untested either way.
- Camera as H3 words: `The camera holds a static shot`, or type with amplitude and speed.
- Each clip is its own render: no continuation from a previous take.

## Pitfalls

- An H3 compile fed to SANA carries `<Picture N>` tags and a 17k+5 frame length the model has no input for. Compile with this card instead.
- Base 30 steps at the vendor CFG doubled thin objects in one community test; video CFG 4, rescale 1.0, eta 0.15 cleared it.

## Compile

```json
{"model_id": "SANA-Video-2.5", "durations_s": [5, 10, 15], "aspect_ratios": ["16:9", "9:16"], "resolutions": ["448p", "768p"], "sizes": {"448p": {"16:9": "768x448", "9:16": "448x768"}, "768p": {"16:9": "1344x768", "9:16": "768x1344"}}, "max_words": 300, "order": ["style", "camera", "subject", "move", "action", "context", "light", "dialogue"], "prefix": "[Shot 1]", "layout": "integrated_multimodal_description: {main}\n\noverall_soundscape: {sound}\n\nnon_diegetic_music: {music}", "move_style": "sentence", "move_suffix": " with small amplitude at slow speed", "dialogue": "{name}{voice_clause} ({speaker}) says{tone_clause}: <d>[English] {line}</d>{silent_clause}", "dialogue_offscreen": "{name}{voice_clause}, off screen, ({speaker}) says in an off-screen voiceover{tone_clause}: <d>[English] {line}</d>{silent_clause}", "dialogue_silent": "", "audio": "{sound}", "timestamp": "", "timestamp_next": "[Shot {n}] At {start_ms}, the camera cuts to", "sequence_head": ["style", "people", "context", "sun"], "sequence_block": ["camera", "move", "staging", "action", "key", "dialogue"], "sequence_join": " ", "max_reference_images": 0, "seed": true, "param_names": {"duration": "duration", "aspect": null, "resolution": null, "refs": null}}
```
