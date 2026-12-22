---
title: The picture follows the voice
slug: picture-to-voice
summary: Make the line first from the locked voice, then let a video model make the picture to that finished track (LTX-2.5, Muse Video 2), or lip-sync a finished clip to it.
tags: [voice, audio-to-video, lip-sync, dubbing, ltx, muse, longcat]
last_checked: 2026-12-22
sources: ["https://docs.ltx.io/open-source-model/usage-guides/audio-to-video.md (track held fixed)", "https://docs.ltx.io/api-documentation/api-reference/async-video-generation/submit-audio-to-video.md (length)", "https://docs.ltx.io/pricing.md (prices)", "https://dev.meta.ai/docs/skills/muse-video-2-guide.md (copy sentence, off-screen speech)", "https://www.alibabacloud.com/help/en/model-studio/happywan-video-generation-prompt-guide (audio-driven)", "https://huggingface.co/meituan-longcat/LongCat-Video-Avatar-1.5 (licence, inputs)", "https://github.com/MeiGen-AI/InfiniteTalk (licence, inputs, length)", "https://github.com/TMElyralab/MuseTalk#commercial-use-faq (training set)", "https://docs.platform.pixverse.ai/lipsync-43051219e0.md", "https://kling.ai/document-api/api/video/lip-sync.md (one face, length)", "r/StableDiffusion 1xnui9u, 2026-11 (dubbing chain)"]
volatile_claims: ["LTX-2.5 audio-to-video by API: 2-20 s on fast, 2-10 s on pro", "USD 0.09 and 0.12 per second of audio at 720p", "Muse Video 2 copies a track on new clips and edits, not on continuations", "MuseTalk's makers send commercial users to the owners of HDTF"]
---

# The picture follows the voice

## Rules

- The surest way to keep a voice: make the line first, from the locked reference, and let the picture follow it. The film then carries your own file, and no video model can change the voice.
- Approve the line before you pay for a picture: words, reading, length. The clip lasts as long as the track. Trim it to the shot. One speaker, dry, no music: the picture moves to everything it hears.
- Default: LTX-2.5 audio-to-video, in ComfyUI or by API. It holds the track fixed, makes the picture to it, takes a start picture and gives your track back unchanged. The prompt describes the picture only. The clip can end a few frames off the track: leave a little silence at its end. The licence allows a film for sale below 10 million USD of yearly revenue (cinewright-genvideo, `ltx-2`).
- Hosted: Muse Video 2. Attach the line and end the prompt with this sentence on its own line: `Copy the audio from @Audio1 as is.` It works on new clips and on edits, not on continuations. Lay your WAV over the result.
- HappyWan makes a picture to a dialogue track too, says its guide.
- One or two people who only talk: LongCat-Video-Avatar 1.5 (MIT) works from the track, a text and a start picture.
- The clip exists and only the line changes: lip-sync it. Open: InfiniteTalk (Apache-2.0); it redraws lips, head and body to the new track. Hosted: Kling Lip Sync (one face, a sound file of 2-60 s) and PixVerse Lipsync take finished speech.
- MuseTalk 1.5 in a film for sale: settle one question first. Its makers allow monetized videos under MIT, but the same page says that commercial use of the weights "needs to be confirmed with HDTF", the owners of a training set (2026-12-17).
- Or keep the mouth off screen: the listener, the back of the head, a wide shot.
- A static portrait that talks (a speaking painting, a preview before a paid render): Ampixa talkinghead (Apache-2.0) from one frontal photo with the mouth closed. Head only, no camera move, not for film shots. A CPU took 31 times real time here.
- Dubbing a clip (one user's report, not tried here): take the voice off the noisy track with SAM-Audio Large, fit each translated line to the length of the original before TTS, then lip-sync.

## Numbers

- LTX-2.5 by API, up to 1080p: 2-20 s of audio on `ltx-2-5-fast`, 2-10 s on `ltx-2-5-pro`. USD per second of audio: 0.09 and 0.12 at 720p, 0.13 and 0.17 at 1080p. Name the model: the default is still `ltx-2-3-pro`.
- InfiniteTalk: 480p or 720p, 40 s unless you set more.

## Pitfalls

- Only the talking portrait was tried here. Watch the first clip at full speed: the lips must close on B, P and M.
- Off-screen speech in the track lands on the mouth in the frame (Meta, on Muse). Leave it out and add it in the mix.

## Verify

- The track in the finished clip is your approved file, or that file laid back over it.
