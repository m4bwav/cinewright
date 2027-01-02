---
title: Sound perspective
slug: sound-perspective
summary: Distance by level and reverb, dialogue held level across shot sizes, phone and radio futz, source music in the next room, and sync held unless marked.
tags: [sound, perspective, reverb, futz, diegetic, sync]
last_checked: 2027-01-02
sources: ["David Bordwell and Kristin Thompson, Film Art: An Introduction, 12th ed., 2019, ch. 7", "Jay Rose, Producing Great Sound for Film and Video, 4th ed., 2014, ch. 16-17", "Gareth Fry, Sound Design for the Stage, 2019, ch. 4"]
---

# Sound perspective

## Rules

- Distance is heard as level and as the ratio of direct to reflected sound: a far source is quieter and more reverberant, a big empty space echoes where a small room does not (*Film Art* p. 294). Card fields `sound_space: dry | room | hall | exterior` and `distance: near | mid | far`.
- Dialogue level and clarity hold steady when the cut goes from long shot to close-up, and an overlapped line keeps its perspective over the listener. The distance rule applies to effects and source music, not to dialogue (p. 294).
- Phone or radio voice is band-limited, coarser and dry of ambience (futzed); the on-screen speaker stays clear with room tone (pp. 271-272, 295). Mark the line `voice_treatment: phone | radio | speaker`.
- Source music heard from the next room gets less level and a reverb send when the cut moves to listeners there (p. 294).
- Two people talking at once: choose the line the audience must follow and push the other back. Cutting its top at 2 kHz (`lowpass=f=2000:p=2`) is worth about 3 dB of turning it down, whoever the two are. Bring both lines to the same loudness first (the rear one after its filter), then turn the rear one down: a bare `volume=-9dB` on the recording is right only when the two were equally loud. Leave its low end in: cutting below 300 Hz, the usual advice, gained nothing and once cost words. Every step down still helps, to 12 dB and more.
- A sound the script names but the picture never shows (a car pulling up): ask what it is for. If the scene holds no other sound of that world, give it company or drop it; the characters may react to something the audience does not hear (Fry; book rule, unverified).
- A non-diegetic effects layer (a pulse, a stinger no one in the scene hears) is optional and named as such in the cue sheet, so it is not mixed as a room sound.
- Sound out of sync with its picture is an error (`ASYNC`) unless the card says `async: intended` (p. 296); tolerances are in audio-qc.

## Numbers

- Phone band-pass about 300-3400 Hz (the standard telephone band). Next-room music -6 to -10 dB plus reverb: an assumption, set by ear.
- A radio or TV set in the room (`speaker`): `highpass=f=200:p=2,lowpass=f=7000:p=2,acompressor=threshold=-32dB:ratio=8:attack=3:release=80,aecho=0.9:0.6:9|17|29:0.3|0.22|0.15` (the band after Rose). Phone: the same with 300 and 3400 and without the echo. Set the level after the chain. Neither costs words: a recogniser missed no more than on the clean line.
- Two voices, words of the front line lost to a recogniser in two tests (alone 3 and 10%): rear voice 3 dB under 26 and 47%, 6 dB 16 and 31%, 9 dB 8 and 23%, 12 dB 5 and 17%; with its top cut, 6 dB under 9 and 24%.
- Through a wall: a cut at 1.5 kHz (one 12 dB filter) keeps the line readable, at 700 Hz (two of them) a third to half of the words are gone once it is 10 dB down with a quiet room's noise over it (1.5 kHz: 9%). For a line the plot needs, put the cut at 1.5 kHz or higher; lower makes it a murmur, and the card says so.

## Verify

- A far card in the same space as a near one has lower level or more reverb on effects; dialogue level does not jump at the cut.
- Where two lines overlap, the one to follow is named on the card and the other sits 12 dB under it, or 9 dB with its top cut.

Related: see also [sound-layers](sound-layers.md), [audio-qc](audio-qc.md).
