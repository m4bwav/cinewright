---
title: Loudness targets
slug: loudness-targets
summary: Delivery loudness targets checked 2026-12-22 (EBU R128 v5, s2 and s4, ATSC A/85:2026, Netflix, Spotify) with tolerance, true peak, how each is measured, and the matching qc loud preset.
tags: [vocab, sound, loudness, delivery, lufs, true-peak]
last_checked: 2026-12-22
sources: ["https://tech.ebu.ch/docs/r/r128.pdf", "https://tech.ebu.ch/docs/r/r128s2.pdf", "https://tech.ebu.ch/docs/r/r128s4.pdf", "https://tech.ebu.ch/docs/tech/tech3344.pdf", "https://www.atsc.org/wp-content/uploads/2026/07/A85-2026-07.pdf", "https://studiopartner.netflix.net/studio/branded-sound-mix-spec-and-best-practices", "https://support.spotify.com/us/artists/article/loudness-normalization/", "https://www.itu.int/rec/R-REC-BS.1770"]
---
<!-- copied from shared/vocab/loudness-targets.md sha256:bb689f05b28993c0fce12a84b4bdcb9a0772623c84e88c3dd7f7acc917559bc5; edit the source -->

# Loudness targets

## Vocabulary

| Delivery | Integrated | Tolerance | Max true peak | Measured | `qc loud --preset` |
|---|---|---|---|---|---|
| web video (default) | -20 to -16 LUFS | the range | -2 dBTP before a lossy encoder (Tech 3344) | whole programme | `web` (-18 ± 2) |
| EBU broadcast (R128 v5, Nov 2023) | -23.0 LUFS | on target; ±1.0 LU only where not practical (live) | -1 dBTP | whole programme, BS.1770 gating | `ebu-r128` (± 0.2, meter tolerance) |
| US broadcast (ATSC A/85:2026-07) | -24 LKFS | about ±2 dB | below -2 dBTP | dialogue (the anchor element) | `atsc-a85` (approximate) |
| Netflix | -27 LKFS | ±2 LU | -2 dBTP | dialogue-gated, BS.1770-1, full programme | `netflix` (approximate) |
| music streaming (Spotify) | -14 LUFS (normalisation level) | | -1 dBTP; -2 when louder than -14 | whole track | `music-streaming` |

- LUFS and LKFS are the same unit (BS.1770); LU is a difference in loudness. Current BS.1770 is revision 5 (11/2023).
- EBU R128 s2 (Nov 2023) prefers streaming at -23 unchanged and gives -20 to -16 LUFS as an interim distribution range; ATSC A/85:2026 recommends -23 to -27 LKFS for streaming.
- Films and drama sent to TV or streaming (EBU R128 s4, Nov 2023): the whole mix may sit at most 5 LU above its dialogue. Inside 5 LU leave the dynamics alone, and never lift the dialogue until it equals the mix. Then bring the mix to -23 LUFS, or the dialogue to at most -23 LUFS, which puts the mix at -18 or lower. It is not advice for cinema mixes.

## Rules

- State one target before mixing and quote the `qc loud` result against it. No target given: web.
- `qc loud` measures the whole programme with ffmpeg's ebur128 meter. Dialogue-gated specs (ATSC, Netflix) need a dialogue-gated meter for sign-off; the preset is a first check.

## Notes

- 2026-12-22: the EBU papers and Spotify's page were read again; version 5 of R128 changed no target. Netflix's page needs a browser and was last read on 2026-10-04; a trade table agrees with it (production-expert.com, 2026-11-14).
- 2026-10-04: checked from the primary pages above. Unverified: a YouTube -14 LUFS figure (not in YouTube Help), Apple Music -16, AES TD1008 (page refused access). The Netflix help-centre links now redirect to studiopartner.netflix.net.
