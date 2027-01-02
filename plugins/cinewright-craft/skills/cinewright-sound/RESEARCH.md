# Research: cinewright-sound

Findings that back [SKILL.md](SKILL.md). Changes they caused are logged in [CHANGELOG.md](CHANGELOG.md); procedural lessons live in [LEARNINGS.md](LEARNINGS.md); test runs and their evidence in [TESTS.md](TESTS.md); schedule and state in `evergreen.json`. Protocol: [MAINTENANCE.md](MAINTENANCE.md).

Topic: Sound design and mixing for AI video: layers and stems, foley, ambience, music spotting, Chion's terms, generated audio, battle sound, mixing to loudness targets (EBU R128, ATSC A/85, Netflix, web). Tier `moderate`. Last refresh 2026-12-22; next due in `evergreen.json`.

## Current understanding

- Settled (craft): six layers and D/M/E stems (Holman 2010, Sonnenschein 2001), Chion's terms (Audio-Vision 2019), spotting (Karlin and Wright 2004).
- Settled (standards; EBU and Spotify checked 2026-12-22, the rest 2026-10-04): EBU R128 v5 (Nov 2023) -23.0 LUFS, -1 dBTP, ±1.0 LU only where the target is not practical; R128 s4 (Nov 2023), mix at most 5 LU above the dialogue for films sent to TV or streaming; R128 s2 (Nov 2023) -20 to -16 LUFS interim distribution; Tech 3344 -2 dBTP before lossy encoders; ATSC A/85:2026-07 -24 LKFS about ±2 dB, below -2 dBTP, dialogue-anchored; Netflix -27 LKFS ±2 LU dialogue-gated, -2 dBTP; Spotify -14 LUFS; BS.1770-5 (11/2023).
- Settled (runtime, 2026-10-04): `qc loud --preset web|ebu-r128|atsc-a85|netflix|music-streaming`, default web (-18 ± 2, -2 dBTP).
- Settled (one study, 2026-12): sound made as separate stems on an editor's timeline comes closer to a real mix than one baked track (StemCue).
- Unverified: YouTube -14 LUFS (not in YouTube Help), Apple Music -16, AES TD1008 (access refused); every video-to-audio tool and the voice isolator named in entry generated-audio, on our own cuts.

## Open questions

- A dialogue-gated meter in the standard library? ffmpeg's ebur128 has no dialogue gate, so ATSC and Netflix presets stay approximate.
- Do current video models deliver 48 kHz audio? The local model gave 32 kHz AAC. On 2026-12-22 no maker's page gave a rate for Kling 4.0, LTX-2.5 or Omni clips; probe the next hosted take and write the number down.
- Does SyncReward sort our own takes the way the reviewer does, and does it run on a 24 GB card? The makers name data-centre cards only.
- Is the integrated loudness of our dialogue stem close enough to a speech-gated reading for the 5 LU check? Compare on one mix with a gated meter.

## Search plan

Four tracks; every refresh runs at least one query on each, scoped to the time since the last refresh.

Subject:

- `EBU R128 revision loudness <year>`; the papers load straight from https://tech.ebu.ch/docs/r/ (r128.pdf is always the newest), while the publication pages refuse automated reads
- `ATSC A/85 revision <year>` and `Netflix sound mix specification loudness <year>`

Tooling:

- `path:SKILL.md "loudness"` on GitHub code search; skills.sh weekly installs for `audio mixing`
- `https://registry.modelcontextprotocol.io/v0/servers?search=audio`
- Pages that list changes: https://elevenlabs.io/docs/changelog, https://docs.dev.runwayml.com/changelog.md (sound endpoints), https://ffmpeg.org/index.html#news, Hugging Face model search for `foley`
- Most liked models made since the last refresh, per task (audio-to-audio, text-to-audio): `https://huggingface.co/api/models?filter=<task>&sort=likes&direction=-1&limit=100`, then keep the new ones by `createdAt`

Practice:

- `AI video generated audio mix foley <month> <year>`
- `streaming platform loudness normalization LUFS <year>`
- Official forums and lists: https://trac.ffmpeg.org/, https://lists.ffmpeg.org/pipermail/ffmpeg-user/, https://discuss.ai.google.dev/c/gemini-api/4 (Omni audio), https://forum.comfy.org/. Gearspace refuses automated reads (403): open it in a browser.

Testing:

- `loudness meter BS.1770 test signals compliance <year>`; `video to audio benchmark stems <year>`
- `path:SKILL.md audio evals`

Best sources (primary first): EBU R128 and its supplements (tech.ebu.ch); ATSC A/85 (atsc.org); Netflix partner pages (studiopartner.netflix.net, JavaScript only: read in a browser); ITU-R BS.1770; Chion, Audio-Vision; Holman; Sonnenschein. Noisy: forum posts quoting platform LUFS numbers without a source.

## Findings log

Newest first. `Track` is subject, tooling, practice, or testing.

### R-20270102-1 · 2027-01-02 · What keeps a line understood: another voice, a small speaker, a wall, blurred music
- Summary: measured with a speech recogniser (Whisper) as the listener, all versions at equal loudness unless a level is named. Two voices, LibriSpeech, 80 lines: at 6 dB under, a rear voice with its top cut at 2 kHz cost 9% of the front words against 16% for the plain voice, the same as the plain voice at 9 dB (8%). Held-out (FLEURS, other voices, a smaller model, 75 lines): 24 against 31%, plain at 9 dB 23%. Rose's recipe of a cut below 300 Hz gained nothing in the first test (16 and 16%) and lost 1 to 6 points in the second; a little room on top seemed to help in the first (12%), within chance. Phone and set chains, 50 lines: 2.9 and 3.8% lost against 3.3% clean. Wall at 700 Hz twice: 12% at full level, 49% at 10 dB down over pink noise 20 dB under the line; at 1.5 kHz once 4 and 9%. Room reverb on music, 50 lines: 6.1 (some), 5.6 (all wet) and 6.4% (a hall) against 6.2% dry at equal loudness; music 3 dB lower 5.0%. The faint cue and the lone effect are book rules without a test. Checked with other code on 50 fresh LibriSpeech lines: 13.0% lost at 6 dB under, 8.3% with the top cut, 8.8% plain at 9 dB; cuts at 1 and 3 kHz did as well (6.2 and 8.8%), a cut below 300 Hz nothing (14.0%); with the same speaker in both parts 13.7 against 9.6%. The printed filters on 25 more lines (clean 6.6%): set 6.1, phone 6.1, wall at 10 dB down 35.4% at 700 Hz twice (no echo in it), 10.7% at 1.5 kHz, 7.7% at 2.5 kHz.
- Limits: a recogniser is not an ear. It counts words, not how natural or how tiring it sounds, and the recordings end at 8 kHz, so a cut above that was not tested. Distance and quality of the rear voice were not judged by a listener.
- Track: subject, practice
- Sources: Jay Rose, Producing Great Sound for Film and Video, 4th ed., 2014; Gareth Fry, Sound Design for the Stage, 2019 (both paraphrased); speech from LibriSpeech and FLEURS (CC BY 4.0)
- Magnitude: 0.2
- Applied: C-20270102-1

### R-20270101-1 · 2027-01-01 · Cuts and the beat
- Summary: audio-qc told every cut to snap to the downbeat; pacing (cinewright-edit) and mix-and-loudness say on the beat only when music leads, and hits on picture cuts are no more frequent than chance in professional films. Bordwell on Eisenstein: strong picture accents against weak musical ones, both strong only at the peak (p. 187). Book rule, unverified.
- Track: subject
- Sources: David Bordwell, The Cinema of Eisenstein, 1993 (paraphrased; no text copied)
- Magnitude: 0.1
- Applied: C-20270101-1

### R-20261222-1 · 2026-12-22 · EBU R128 is at version 5, and supplement 4 covers films on TV and streaming
- Summary: The entry cited version 4 (August 2020). Version 5 (November 2023) keeps every target and adds references to supplements 3 and 4. Supplement 4 is new to this skill: for films and drama sent to TV or streaming the whole mix may sit at most 5 LU above the dialogue; within that no dynamics change is needed, and raising the dialogue to the level of the mix should be avoided. Cinema-style mixes can reach 15 LU or more. s2 and Spotify's page are unchanged.
- Track: subject
- Sources: https://tech.ebu.ch/docs/r/r128.pdf, https://tech.ebu.ch/docs/r/r128s4.pdf, https://tech.ebu.ch/docs/r/r128s2.pdf, https://support.spotify.com/us/artists/article/loudness-normalization/, https://www.production-expert.com/loudness-delivery-specs
- Magnitude: 0.3
- Applied: C-20261222-1

### R-20261222-2 · 2026-12-22 · Sound from a silent picture: make stems, not one track
- Summary: StemCue generates each stem apart on a timeline the editor draws; the sum of its stems lies closer to the real mix than a directly generated mix. No code was seen, but the order of work holds for any tool. Tools: ElevenLabs SFX v3 is open to every workspace since November and v2 is removed on 2027-03-01, while the API still defaults to v2. Mirelo SFX 2.1 takes up to 600 s of video. HunyuanVideo-Foley is still the most downloaded open model, and its licence excludes the EU, the UK and South Korea. Lightricks has a gated foley adapter for LTX-2.3.
- Track: practice, tooling
- Sources: https://arxiv.org/abs/2612.17710, https://elevenlabs.io/docs/changelog, https://docs.dev.runwayml.com/api, https://huggingface.co/tencent/HunyuanVideo-Foley, https://huggingface.co/Lightricks/LTX-2.3-22b-LoRA-Foley-V2A
- Magnitude: 0.3
- Applied: C-20261222-2; event 2027-03-01 (SFX v2 removed)

### R-20261222-3 · 2026-12-22 · Meters and filters: no change
- Summary: ffmpeg 9.1 came out on 2026-11-20 with a better built-in AAC encoder. loudnorm and ebur128 have had no commit since August, and the summary `qc loud` reads still has the same form (run on 9.0.1). No sound or mixing skill with real use was found on GitHub.
- Track: tooling, testing
- Sources: https://ffmpeg.org/index.html#news, https://github.com/FFmpeg/FFmpeg/commits/master/libavfilter/af_loudnorm.c
- Magnitude: 0
- Applied: none

### R-20261222-4 · 2026-12-22 · A sync score that follows people
- Summary: SyncReward was trained on 80,000 ratings of generated clips. On 1,000 other clips it picked the clip people preferred in 79 to 86% of pairs, by kind of sound; Synchformer, the metric the entry names, in 60 to 71%. Code, weights and ratings are open (Apache-2.0). The test is the makers' own, and their raters agree with each other only moderately (rank correlation 0.45 to 0.50), so it sorts takes and rejects none. No pass mark for Audiobox PQ was found; the entry uses it only to compare.
- Track: testing
- Sources: https://arxiv.org/abs/2610.16338, https://github.com/WeChatCV/SyncReward, https://arxiv.org/abs/2608.25157
- Magnitude: 0.2
- Applied: C-20261222-3

### R-20261222-6 · 2026-12-22 · Check the delivered sound against the lines, not the plan
- Summary: OrkasVideoStudio's delivery check looks for every declared narration line in the finished file: once, and to its end. Its makers added it after a recap film played one line, cut it off, then played it again in full, and every other check passed. Our loudness and picture checks pass such a film too. The new line check asks the same question with another method (matched filter, then the line's gain in the mix per 0.1 s; each line found is subtracted before the next is judged), also finds lines that `voice fit` sped up, and says when it cannot tell. Found through the Awesome-Video-Gen list.
- Track: practice
- Sources: https://github.com/Orkas-AI/Orkas-VideoStudio (MIT, commit 3bedf93), https://ffmpeg.org/ffmpeg-filters.html#afir, https://github.com/ishandutta2007/Awesome-Video-Gen
- Magnitude: 0.2
- Applied: C-20261222-5

### R-20261222-5 · 2026-12-22 · A dialogue stem from a take whose sound is one track
- Summary: Inworld Voice Isolator (open weights, Apache-2.0, November 2026) splits a 48 kHz recording into the voice and the rest, with levels kept; the two files add up to the mono input. Video models hand over one finished track, so this gives the dialogue stem that the 5 LU check of EBU R128 s4 needs. Its makers say it neither picks a speaker nor restores a voice, and that small GPUs are untested. Found through the list of most liked new audio models; not run here.
- Track: tooling
- Sources: https://huggingface.co/inworld/voice-isolator, https://github.com/inworld-ai/voice-isolator
- Magnitude: 0.2
- Applied: C-20261222-4

### R-20261114-1 · 2026-11-14 · Reduced sound, music as refrain (Sculpting in Time)
- Summary: One real source for a quiet sequence; a cue returns an earned feeling and never rescues a weak scene. Book rules, unverified.
- Track: subject
- Sources: Andrey Tarkovsky, Sculpting in Time, 1986, ch. I and V (paraphrased; no text copied)
- Magnitude: 0.1
- Applied: C-20261114-1

### R-20261113-2 · 2026-11-13 · Speech-to-music tags per layer, same-tag warning, film-level density (Murch)
- Summary: Each layer tagged speech, middle or music; flag a moment whose two loudest layers share a tag; plan density over the whole film. Book rules, unverified; no sound-plan script exists, so the warning is a manual check.
- Track: subject
- Sources: Walter Murch, Suddenly Something Clicked, 2025 (paraphrased; no text copied)
- Magnitude: 0.1
- Applied: C-20261113-2

### R-20261006-1 · 2026-10-06 · Recorded effects conformed to a music grid
- Summary: Field notes from recorded game sound effects fitted to a 90 BPM grid (2026-10-04 to 2026-10-06): text-to-audio clips could not hold a tempo and were all rejected; the lightest edit (one section re-tempoed, often at 1.0) was preferred over per-gap warps and cuts; Rubber Band with crisp transients and the percussive detector, ratios kept within 0.75-1.35; spacing fitted against beats, eighths and triplets (one recording: 16%, 7%, 0%); grace notes ride the main hit; edit points where the recording is already quiet; a mono average of channels correlated at 0.13 dropped the ambience about 3 dB; levels matched by active RMS. The options were checked against the ffmpeg filter documentation. Applies to film when effects or foley sit on a cue's beat.
- Track: practice
- Sources: https://ffmpeg.org/ffmpeg-filters.html#rubberband, field notes (practice, private source)
- Magnitude: 0.2 (new entry; no existing rule changed)
- Applied: C-20261006-1

### R-20261004-1 · 2026-10-04 · Initial research
- Summary: Built from the research brief §3 sound row (subject), loudness re-verified from primary pages this session by a research pass (EBU R128 v4 and s2, Tech 3344, ATSC A/85:2026-07, both Netflix pages in a browser, Spotify, ITU BS.1770) with the brief's ±0.5 LU R128 tolerance found wrong and A/85:2013 superseded, the ffmpeg loudnorm documentation (tooling: linear mode needs the four measured values and falls back to dynamic), the S5 exit check (practice: a -27.6 LUFS take mixed to -17.6 LUFS and -6.3 dBTP), and TESTING.md (testing: `qc loud` output is checkable evidence).
- Track: subject
- Sources: https://tech.ebu.ch/docs/r/r128v4_0.pdf, https://tech.ebu.ch/docs/r/r128s2.pdf, https://www.atsc.org/wp-content/uploads/2026/07/A85-2026-07.pdf, https://studiopartner.netflix.net/studio/branded-sound-mix-spec-and-best-practices, https://support.spotify.com/us/artists/article/loudness-normalization/, https://ffmpeg.org/ffmpeg-filters.html
- Magnitude: n/a (initial)
- Applied: C-20261004-1
