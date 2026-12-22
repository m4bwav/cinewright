---
title: Show a finished example in the prompt
slug: worked-examples
summary: When words cannot pin a look in an edit on Gemini Omni or Seedance, add one finished frame as its own file; what to write, which mode to use, how much to expect. Read, not rendered here.
tags: [prompts, references, video-to-video, omni, seedance, untested]
last_checked: 2026-12-22
sources: ["https://arxiv.org/abs/2611.40122 (Table 1, Appendices B, C, E, F)", "https://video-in-context-learning.github.io/"]
volatile_claims: ["tested on Gemini Omni 1.1 Flash, since replaced by 1.2, and Seedance 2.5"]
---

<!-- harvestwright: 2611.40122 https://arxiv.org/abs/2611.40122 tier - 2026-12-22 -->

# Show a finished example in the prompt

From a paper by the maker of Gemini Omni. Untested here. For an edit that keeps missing a look words cannot pin: a grade, an ink, a map or diagram style.

## Rules

- Add one finished frame of another shot to the refs, and keep the look written out in words as well. A finished frame alone works nearly as well as a before and after pair.
- Say what each file is, then what to edit: `Here is an example of the finished look: <ref>. Edit <clip> to match it.` Then the look in words and `Keep everything else the same.`
- Give each example its own file: clearly the best layout for a still, and as good as any on video within a few points.
- Ask for an edit of the clip. Do not have the model fill a blank region beside or after the examples: on video that mostly ended worse than no example, worst of all in a grid.
- Start with one. More examples help a hard look on a still, but parts of one example can turn up in the result: check every take for them.
- Render several takes and pick. Examples improve the best takes; the worst stay as bad.

## Numbers

Points of error against the same prompt with no example (100 is the untouched clip). Our means over the paper's Table 1, one hard colour change on Omni 1.1:

| Asked to | Examples passed as | Still, 1 / 4 examples | Video, 1 / 4 examples |
|---|---|---|---|
| edit | separate files | -14.6 / -20.8 | -3.7 / -4.3 |
| edit | one clip, in sequence | -3.2 / -7.7 | -2.2 / -2.8 |
| edit | a grid | -3.5 / -8.2 | -6.0 / -7.0 |
| fill a blank region | separate files | -10.7 / -19.4 | +1.4 / +2.1 |
| fill a blank region | a grid | -5.0 / -2.0 | +14.0 / +33.8 |

## Pitfalls

- A grid also shrinks the clip to one cell, so its small lead on edited video costs resolution.
- The gain on video is a few points, so an example is a nudge and not a fix. A look with exact colours belongs in the grade.
- Seedance edits need a clip of 4 s or more (hold the last frame, trim it after) and can come back with a different frame count: `python scripts/remake.py fit` puts the length back.
- The result is for the two hosted models. An open edit model may paint the example's scene into the shot: try one frame first.

## Verify

- Same clip, two takes each: words only against words plus one finished frame. Compare the look, and look for objects from the example.
