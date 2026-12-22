---
title: Remake a source clip shot by shot
slug: shot-remake
summary: Restyle or recast a clip the user has rights to, keeping camera, blocking and timing: beat or per-shot first/last-frame route, mannequin, pad-and-crop, fit takes to source frames, consent.
tags: [remake, restyle, recast, first-last-frame, h3, retime, consent]
last_checked: 2026-12-04
sources: ["limin112/min-skill video-remake and copy-kakasi skills (MIT), author's practice, no published numbers", "own test 2026-12-04: remake.py fit on synthetic clips"]
---

<!-- harvestwright: ms-video-remake https://github.com/limin112/min-skill/tree/main/skills/video-remake tier - 2026-12-04 -->
<!-- harvestwright: ms-copy-kakasi https://github.com/limin112/min-skill/tree/main/skills/copy-kakasi tier - 2026-12-04 -->

# Remake a source clip shot by shot

Ideas from min-skill (MIT), reworded; scripts our own. Whole-clip v2v swap: `kb show recast`.

## Rules

- Ask first, never fill in: each cast entry gets `consent: self | consented | fictional`, and the clip gets `source_rights: own | licensed | public-domain | study-only`. Study-only is never published. No minors, no public figures or look-alikes, no logo or watermark removal. Label the result as AI when published.
- Pick the route. Continuous camera move to restyle (world, look, whole character): beat route. A cut sequence to recast or restage: shot route.
- Beat route: agree a beat table with the user (start, end, what changes). Repaint one keyframe per beat. Each segment is generated pinned first and last to its two keyframes; neighbours share the keyframe between them, so the seam is one image.
- Shot route: cut-detect into a numbered shot sheet (scene threshold 0.3, rescan dark stretches at 0.2). Per shot pull a first and last frame from the source, repaint them, and run H3 in first/last-frame mode (country limits: `kb show h3-variants`). Not Ref2VA: it rewrites the set and can swap the person.
- Mannequin step, on by default: before repainting, turn people in the source frame into a plain grey statue. Pose and facing survive; the real identity never reaches the image model.
- Aspect: the image model holds 3:2, 2:3 and 1:1 well. Mirror-pad the source frame to the nearest of those, repaint, crop the pad back off.  Never let the model pick the aspect; it recomposes.
- Fit every take back to its source shot: `python scripts/remake.py fit TAKE --source SRC --start S --end E --match auto`. It drops a frozen tail, resamples to the exact frame count and prints the implied speed. Then `remake.py compare SRC FIT` stacks source over remake for one look at timing.
- Shots under 124 frames are still generated at 124 and fitted down. Prefer source shots of 1.5 s or more; split shots over 362 frames at a still point. `remake.py lint PROJECT` checks cards with `remake_source`.
- Too fast after fitting: `--speed 1.5` uses the first N x 1.5 frames of the take instead of squeezing the whole take; no re-render.
- Mid-shot segments (beat route): write that motion is at full speed from frame one and does not ease out at the end. This overrides the held-still ending of `kb show h3-long-takes`, which suits chains with no source.
- `--keep-tail` when the source beat is itself still or a control video drove the motion.
- Approval: one askwright page per checkpoint (shot sheet, keyframes, fitted cut with the compare). Rerun only named shots; keep old takes.

## Numbers

- Fit speed (take frames per output frame): warn outside 0.5-2.5x, stop and regenerate above 3x.
- Frozen tail: mean luma step under 0.5 (0-255) between frames.
- Colour match: only at a mean dE of 3 or more between take and source shot; per-channel mean and spread moved at strength 0.7; `--match auto` drops the match if it raises dE. Real joins sit under 2 dE (cinewright-qc seam research).
- Own test 2026-12-04, 60-frame take with 10 frozen frames to a 72-frame shot: plain stretch left a 12-frame frozen tail; fit gave 72 frames, tail 0.

## Pitfalls

| User says | Change |
|---|---|
| Mouth opens when it should not | Silent sound line; "mouth stays closed" first in the description; more steps; use the first half of the take |
| Face turns to mush | More steps; then the face-mush row of `kb show failures-picture` |
| Story reads wrong | Watch the whole source shot with 2 s either side before writing the description |
| Continuity breaks between shots | Write what the previous shot's result shows into the next description |
| Black flash inside a fight | One or two black frames in the source; check luma per frame and drop them |

- A crossfade in the source becomes content in H3. Cut on hard cuts only.
- Depth control smears behind glass, in cars, extreme close-ups and motion blur; put a keyframe there instead.
