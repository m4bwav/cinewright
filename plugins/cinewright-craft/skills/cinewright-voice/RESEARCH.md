# Research: cinewright-voice

Findings that back [SKILL.md](SKILL.md). Changes they caused are logged in [CHANGELOG.md](CHANGELOG.md); procedural lessons live in [LEARNINGS.md](LEARNINGS.md); test runs and their evidence in [TESTS.md](TESTS.md); dependencies in [SETUP.md](SETUP.md); schedule and state in `evergreen.json`. Protocol: [MAINTENANCE.md](MAINTENANCE.md).

Topic: Consistent character voices for AI video: voice sheets, voice design and cloning (open and hosted TTS), reference clips from generated takes, voice conversion, voice samples for video models, video made to a finished voice track, lip-sync, measuring drift, rights and consent; local routes through ComfyUI and Ollama. Tier `fast`, verified at every use. Last full refresh 2026-12-22.

## Current understanding

- Settled (craft): a voice sheet plus a replayable reference clip plus a pronunciation list is how animation, games and audiobooks keep a voice (GDC Vault 2010, 2016; CMOS Shop Talk 2019).
- Settled (engines, 2026-12-22): design-then-clone is the documented open recipe (Qwen3-TTS, Apache-2.0); hosted ElevenLabs locks a voice by voice_id + model + settings + seed. Licences differ per engine and change, so they come from the model's own page (table in references/voice-engines.md; R-20261222-5).
- Settled (order, 2026-12-22): the surest route is the line first, then a picture made to the finished track (R-20261222-2). The film carries the approved file.
- Settled (video models, 2026-12-22): Kling 3.0 and 4.0, Muse Video 2, Seedance 2.5 and 2.6, HappyWan and MiniMax H3's reference mode take a voice sample; none guarantees the voice (R-20261222-3). Veo 3.1 and Gemini Omni have words only and drift. The fix is voice conversion (keep timing) or a new line plus lip-sync.
- Settled (local, 2026-12-22): ComfyUI core has no local speech model; TTS Audio Suite is the maintained pack. Ollama speaks with fixed voices only. gemma4 with the audio capability transcribes roughly and misjudges speaker gender (tested 2026-10-07).
- Settled (measure, tested 2026-10-07): stdlib YIN pitch separates male and female clips by about 12 semitones; music under a line corrupts it. Identity needs an ear or a speaker-embedding model.
- Settled (identity, 2026-12-22): ask whose voice is nearest among the cast; no fixed limit holds across models, clips or acting (R-20261222-4).
- Unverified: Flow Voice Ingredients for Veo (one blog), per-engine VRAM beyond Qwen3-TTS, how well any video model follows a finished track (nothing was run here).

## Open questions

- How well do LTX-2.5, Muse Video 2 and HappyWan follow a finished line (lips on B, P and M, two speakers, a turned head)? One short clip per route would tell.
- Does an embedding check with audio.cpp or ECAPA tell our own characters apart, whispered and shouted lines included?
- Does VoxCPM2 hold a designed voice better than Qwen3-TTS over twenty lines? DRAMA-Eval has VoxCPM2 from a clip at 0.69, but Qwen3-TTS only with a new voice per line (0.40), so it does not answer this. Both run in the same pack.
- Is the 40 ms echo of Qwen3-TTS 12Hz audible in a mix, and is it the same fault as L-004 `tts-tone-notch`?
- MuseTalk: what do the owners of HDTF say about commercial use? Their own README names CC BY 4.0.
- Answered 2026-12-22: engines do save a voice of their own (Qwen3-TTS `.pt`, Chatterbox conditionals, ZONOS3-Mini voice file), but only the clip with its words moves between engines. There is no similarity floor for emotional takes; compare with a clip of the same emotion. TTS Audio Suite's code is MIT. Ollama documents audio input with `gemma4:e2b`.

## Search plan

Four tracks; every refresh runs at least one query on each, scoped to the time since the last refresh.

Subject:

- Hugging Face API lists first, by likes and by trending: `text-to-speech`, `audio-to-video`; then each model's own card for the licence
- GitHub API `repos/QwenLM/Qwen3-TTS`, `repos/index-tts/index-tts`, `repos/resemble-ai/chatterbox` (releases, licence, open issues)
- ElevenLabs changelog and the pages in `elevenlabs.io/docs/llms.txt`; `Veo voice reference <month> <year>`
- What the video vendors say about voices: `kling.ai/document-api/llms.txt`, `dev.meta.ai/docs/skills/muse-video-2-guide.md`, `docs.ltx.io/llms.txt`, HappyWan's and Seedance's prompt guides

Tooling:

- `api.github.com/repos/diodiogod/TTS-Audio-Suite` (pushed_at, releases); `search/repositories?q=comfyui+tts&sort=updated`
- `github.com/ollama/ollama/releases` grep audio; `path:SKILL.md "voice" "reference audio"`
- https://elevenlabs.io/docs/changelog, https://docs.comfy.org/changelog, `repos/0xShug0/audio.cpp/releases`

Practice:

- `AI film consistent character voice <month> <year>`; HN Algolia "voice changer veo"
- `NO FAKES Act House markup`; `AI Act Article 50 code of practice`
- Official forums and discussion pages: https://github.com/diodiogod/TTS-Audio-Suite/discussions, https://github.com/ollama/ollama/issues, https://forum.comfy.org/, https://discuss.huggingface.co/

Testing:

- `site:arxiv.org speaker similarity zero-shot TTS <year>`; seed-tts-eval releases; `speaker consistency multi-turn dialogue benchmark <year>`; audio.cpp `docs/models/speaker_encoders.md`

## Findings

### R-20261222-6 · 2026-12-22 · ElevenLabs pages read again; a short direction shapes a line · m 0.3
- Tracks: subject, practice
- An API call that names no model still gets an old one: `eleven_multilingual_v2` for speech, `eleven_multilingual_ttv_v2` for design, `eleven_english_sts_v2` for the voice changer. Current are `eleven_v4`, `eleven_ttv_v4` (the default in the app) and `eleven_voice_changer_v2`. Eleven v4 has two settings, stability and similarity; its behavior "may shift over time". It copies EQ, volume jumps and plosives of the sample and can turn a foreign accent into native speech. Voice Changer v2 changes the length once `cadence_strength` is above 0. "Over 250 characters is steadier" stands on none of the pages today; what they say is that a longer preview text is.
- PromptDub: directions of at most 45 words (scene, delivery, how the feeling changes along the line) were given to two other engines without retraining and cut their error on the emotional curve by 41 % and 29 %.
- Quiet: no newer ElevenLabs model than v4, no voice sample for Veo, no open weights of Voxtral 3. Two web searches on practice brought vendor pages that say the same thing: record the dialogue first, then generate. The conference and style-guide pages behind `voice-sheet` still say what the entry cites. The ACX requirements page came back empty twice and is no longer cited.
- Sources: https://elevenlabs.io/docs/overview/capabilities/text-to-speech/eleven-v4.md, https://elevenlabs.io/docs/eleven-creative/voices/voice-design.md, https://elevenlabs.io/docs/api-reference/text-to-voice/design.md, https://elevenlabs.io/docs/api-reference/text-to-speech/convert.md, https://elevenlabs.io/docs/overview/capabilities/voice-changer.md, https://elevenlabs.io/docs/eleven-creative/voices/voice-cloning/instant-voice-cloning.md, https://arxiv.org/abs/2612.29967
- Led to: C-20261222-6

### R-20261222-5 · 2026-12-22 · Licences from the models' own pages: OmniVoice is non-commercial · m 0.5
- Tracks: subject, tooling
- The engine note of version 0.6.41 named OmniVoice among engines that allow commercial use. It had taken that from the licence list of TTS Audio Suite. OmniVoice's own card says: "Our code is released under the Apache 2.0 License. The pre-trained model is licensed under the CC-BY-NC due to constraints from its training data". Fourteen other engines were read on their own pages: Qwen3-TTS, CosyVoice3, VoxCPM2, Kokoro, ZONOS3-Mini, Dots TTS and Audio8 TTS 0.6B are Apache-2.0; Chatterbox and LongCat-AudioDiT2 are MIT; F5, Breeze-TTS-2 and Fish S2 Pro allow no commercial use, Higgs TTS 3 only what its creator grant names; IndexTTS-2.5 has bilibili's own licence.
- New: Fish Drama 3 (2026-10-01; 35B, up to 16 characters in one text). Its licence grants commercial use "only while Your Annual Revenue is less than USD 500,000" (section III a), affiliates included.
- Saved voices: Qwen3-TTS keeps its clone prompt in a `.pt` file, Chatterbox its conditionals, ZONOS3-Mini codes and an embedding. Each file serves its own engine, so the clip and its words stay the master.
- One user measured an echo at 40 ms in Qwen3-TTS 12Hz output, half a codec frame, and in no other engine; the makers have not answered. TTS Audio Suite is still at 6.3.1.
- Inworld Voice Isolator (Apache-2.0, 48 kHz) splits a clip into voice and background. Its card says that it is not "a speaker selector or a restoration model".
- Sources: https://huggingface.co/k2-fsa/OmniVoice, https://huggingface.co/fishaudio/drama-3/blob/main/LICENSE, https://huggingface.co/Zyphra/ZONOS3-Mini, https://huggingface.co/meituan-longcat/LongCat-AudioDiT2-NAR-3.5B, https://huggingface.co/Edge0/Audio8-TTS-Preview-0.6b, https://huggingface.co/dots-studio/dots.tts-soar, https://github.com/QwenLM/Qwen3-TTS/issues/386, https://huggingface.co/inworld/voice-isolator, https://github.com/diodiogod/TTS-Audio-Suite/blob/main/LICENSE
- Led to: C-20261222-5, L-009

### R-20261222-4 · 2026-12-22 · Identity is a comparison, not a limit · m 0.4
- Tracks: testing, tooling
- SpeakerSleuth: speaker embeddings name the nearest of three voices in 83-99 % of the cases, but reach only 52-65 % when they must say yes or no at a limit. The best of 12 audio-language models: 82 % and 65 %, and worse with the words in front of it.
- DRAMA-Eval (1,038 cases) measures sameness between the lines of one character. The same description for every line, no clip: 0.40-0.47 in English (Qwen3-TTS, MiniMax-H3, FireRedTTS3). One clip and a direction per line: VoxCPM2 0.69, MiMo-Audio 0.45. Dialogue engines from clips: MOSS-TTSD 0.77, SoulX-Podcast 0.76. Two recordings of one person: 0.73 (CosyVoice's table, Human row).
- arXiv 2607.15694 was revised on 2026-12-19. A general English encoder misses 78 % of the strongest clones when it knows the actors from other recordings than the cloned ones, not "about a third". Among 1,167 voice actors, ECAPA names the right one for 87 % of the clips, ReDimNet for 93 %, `wavlm-base-plus-sv` for 27 %. It quotes a study of ten voice actors: 2.6 % errors inside one acting style, 25 % across styles.
- LoopTTS: an emotional line scores lower against a neutral clip, and against clips with the same emotion the order of three engines turns round.
- audio.cpp v0.9.9 has a step that scores a folder of lines against a reference on the CPU. At 1 s the error is 3-8 %, at 4 s 0-0.1 % (40 readers, clean English).
- Sources: https://arxiv.org/abs/2601.04029, https://arxiv.org/abs/2610.31796, https://arxiv.org/abs/2607.15694, https://arxiv.org/abs/2608.28970, https://github.com/0xShug0/audio.cpp/blob/main/docs/models/speaker_encoders.md, https://github.com/FunAudioLLM/CosyVoice
- Led to: C-20261222-4, L-010

### R-20261222-3 · 2026-12-22 · Five video models take a voice sample; none of them guarantees the voice · m 0.4
- Tracks: subject, practice
- Wrong before this check: "only Kling binds a custom voice". Muse Video 2 (10-12 s, up to 5 clips), Seedance 2.5 and 2.6 (10 clips), HappyWan (10 clips, 45 s together) and MiniMax H3's reference mode (3 clips of 2-15 s) take samples too, and each vendor gives a sentence that binds the sample to a person. Kling 4.0 takes 5-30 s of speech.
- Meta's guide is the most open: a sample is no lock ("a voice can change from one clip to the next"), adjectives beat the sample, similar voices blend, a clip without written words may repeat the sample's words.
- PixVerse V7 takes audio clips as well; its page does not say what they do for a voice, so it is left out. Veo 3.1 and Gemini Omni have words only.
- Sources: https://dev.meta.ai/docs/skills/muse-video-2-guide.md, https://dev.meta.ai/docs/muse-video.md, https://docs.byteplus.com/en/docs/modelark/seedance-2-5-prompt-guide, https://www.alibabacloud.com/help/en/model-studio/happywan-video-generation-prompt-guide, https://platform.minimax.io/docs/guides/video-generation.md, https://platform.minimax.io/docs/api-reference/video-generation-v2-create, https://kling.ai/document-api/api/video/4-0/voice-customization.md
- Led to: C-20261222-3

### R-20261222-2 · 2026-12-22 · The picture can be made to a finished voice track · m 0.6
- Tracks: subject, tooling
- LTX-2.5 has an audio-to-video mode. The guide: the workflow "holds it fixed while generating video whose motion and pacing follow the sound"; the clip lasts as long as the track, and the original audio is saved with it "unchanged". By API it takes 2-20 s on `ltx-2-5-fast` and 2-10 s on `ltx-2-5-pro`. LTX-2.5 is the most liked model of this kind on Hugging Face. Muse Video 2 copies a track when the prompt ends with a copy sentence, on new clips and edits only. HappyWan's guide lists audio-driven generation. LongCat-Video-Avatar 1.5 (MIT, 2026-05-21) animates one or two speakers.
- So the order can turn round: the locked line first, the picture second. The unit knew only "let the video model speak and repair", and lip sync afterwards.
- Lip sync onto an existing clip: InfiniteTalk (Apache-2.0) redraws lips, head and body; Kling Lip Sync takes one face and 2-60 s of sound; PixVerse Lipsync takes finished speech.
- MuseTalk's page answers the commercial question twice since 2026-12-17: monetized videos are fine under MIT, and "the commercial use of the weights needs to be confirmed with HDTF", a training set. The entry quotes the second and sends the reader there.
- Not run here: any of these routes. No independent measurement of lip accuracy was found.
- Sources: https://docs.ltx.io/open-source-model/usage-guides/audio-to-video.md, https://docs.ltx.io/api-documentation/api-reference/async-video-generation/submit-audio-to-video.md, https://docs.ltx.io/pricing.md, https://dev.meta.ai/docs/skills/muse-video-2-guide.md, https://www.alibabacloud.com/help/en/model-studio/happywan-video-generation-prompt-guide, https://huggingface.co/meituan-longcat/LongCat-Video-Avatar-1.5, https://github.com/MeiGen-AI/InfiniteTalk, https://github.com/TMElyralab/MuseTalk, https://kling.ai/document-api/api/video/lip-sync.md, https://docs.platform.pixverse.ai/lipsync-43051219e0.md
- Led to: C-20261222-2

### R-20261222-1 · 2026-12-22 · Claims re-check: Ollama speaks, Kling 4.0 binds voices, Seed-VC is archived · m 0.6
- Tracks: subject, tooling (claims only; the other tracks were not searched)
- Wrong before this check: "Ollama has no TTS". Version 0.40.9 added speech (`phonon`, English, fixed voices, 24 kHz mono; `lfm3-audio` in 18 languages) and an endpoint; no cloning is documented. Changed: TTS Audio Suite 5.9.2 to 6.3.1 (2026-12-18), 24 engines, MIT code; ComfyUI core still has no local speech model but reaches hosted voices through partner nodes; Kling 4.0 (API 2026-10-28) makes a voice from 5-30 s of one clean speaker, binds it to an Element and takes up to three a task; Seed-VC archived, its method runs on in audio.cpp; ElevenLabs Voice Changer v2 (2026-12-14); VoxCPM2 is Apache-2.0; CosyVoice moved to the QwenAudio organisation.
- Unchanged: Eleven v4 is the newest ElevenLabs model (launch discount over, $0.08 per 1,000 characters), Qwen3-TTS Apache-2.0 with voice design and cloning, IndexTTS-2.5 newest, no custom voice input found for Veo 3.1. NO FAKES Act: on the Senate calendar since 2026-06-24, not law. EU marking duty: the grace period for older systems ended 2026-12-02.
- Judges of naturalness, weaker than the entry said: SpeechJudge's 77-79% falls to 58% on pairs from other engines, and it often follows the order of the two clips; between two takes of one engine no judge passed 60%. A panel of five score predictors ranked 12 of 13 same-voice engine upgrades against the listeners. UTMOST (weights CC BY-NC 4.0) scores how well a line meets the asked emotion; its authors know of no earlier predictor that does.
- Sources: https://docs.ollama.com/capabilities/speech, https://docs.ollama.com/capabilities/audio, https://github.com/ollama/ollama/releases, https://github.com/diodiogod/TTS-Audio-Suite, https://docs.comfy.org/changelog, https://kling.ai/document-api/api/usage-guide/kling-4-0.md, https://github.com/Plachtaa/seed-vc, https://github.com/0xShug0/audio.cpp, https://elevenlabs.io/docs/changelog, https://elevenlabs.io/pricing/api, https://github.com/OpenBMB/VoxCPM, https://arxiv.org/abs/2612.18832, https://arxiv.org/abs/2612.08475, https://github.com/sarulab-speech/UTMOST, https://digital.nemko.com/news/eu-ai-act-article-502-marking-deadline-hits-legacy-ai-systems, congress.gov API (S. 4591, H.R. 8915)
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
