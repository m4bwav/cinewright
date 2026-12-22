---
title: Decision models as claim judges
slug: decision-models
summary: Models that answer yes/no claims about frames or a clip with a probability instead of prose: a cheap candidate for the claim judge, to be tried on your labelled takes before it counts.
tags: [qc, judge, claims, probability, ollama, gemini]
last_checked: 2026-12-22
sources: ["https://aistudio.google.com/docs/decisions-api", "https://aistudio.google.com/docs/models/gemini-decision-2", "https://docs.ollama.com/capabilities/decision", "https://ollama.com/library/clef-flash", "https://ollama.com/library/d3", "https://ollama.com/library/pplx-decider-flash", "field test 2026-10-14/15, entry vision-judge"]
volatile_claims: ["gemini-decision-2 costs 0.10 USD per million input tokens and nothing for output", "About ten Ollama decision models read still images, from 0.85 GB (d1-omni) to 34 GB (clef-2); none takes video"]
---

# Decision models as claim judges

Not run on our labelled takes yet. Until then its answers are notes, not verdicts.

## Rules

- What it is: one call takes the frames (or the clip) and a map of claims, and returns a probability of yes per claim. There is no text to parse and no reply to drift.
- Where it fits: beside `qc judge`, as the second opinion on a shot's claim list, and for sorting which claims a person looks at first. The ladder in entry vision-judge stays the same.
- The risk to test for: it answers without describing the frames first, and the claims cannot see each other. Our local judge got worse when each claim was asked alone (82% and 69% against 92% in one batch). So write each claim to stand alone: name the person by looks, give the side of the screen, and say in the criteria what counts as no.
- Ask for one visible fact per claim, and add a claim that is false on purpose. A judge that says yes to it is not looking.
- Try it before you rely on it: run the labelled set, compare kappa and the 95% lower bound with the current judge (entry judge-calibration), and choose the yes threshold from that run. Do it again for every new model version; Google says to recalibrate.
- Hosted runs send the footage to a third party and cost money: ask first.

## Numbers

- Hosted, `gemini-decision-2` (2026-12-15): up to 1,000 claims on one input of up to 262,144 tokens; text, images, audio and video; 0.10 USD per million input tokens, output free. A clip costs about 100 tokens a second at low resolution and 300 at high, so 10 s cost far less than a cent.
- Local, in Ollama: about ten decision models read still images. None takes video, so send frames or crops. By size: `d3.1-nano` (2.2B, 2.6 GB), `d1` (3B, 3.7 GB), `d3` and `pplx-decider-flash` (4B, 5.6 GB each), `d3:9b` (10 GB), `clef-flash` (9B, 11 GB), `pplx-decider` (27B, 17 GB), `clef` (27B, 18 GB). All are Apache-2.0 except `d1`, which is free only below 10 million USD of yearly revenue. `clef-2` (34 GB) runs locally only on a Mac for now.
- Size matters for pictures: in the d3 family the maker's image score climbs from 54.7 (2B) to 63.2 (4B), 66.9 (9B) and 71.3 (27B), measured on the original weights, not on Ollama's packages. Makers use different versions of the test, so do not rank families by these scores.
- Room: the `d3` packages hold 4,096 tokens for frames and claims together, so send a few frames at a time. They need Ollama 0.40.9; `clef-flash` needs 0.35.1.

## Verify

```
curl http://localhost:11434/v1/systemone -d '{"model": "clef-flash", "state": "Frames 1 to 4 of one shot, in order.", "images": ["<base64 png>"], "questions": {"c1": {"type": "noul", "instructions": "Does the woman in the red coat hold the letter in her hand?"}}}'
```

- The reply holds `answers.c1.noul`, a number from 0 to 1. The false-on-purpose claim comes back low.

Related: builds on [vision-judge](vision-judge.md), [judge-calibration](judge-calibration.md); see also [take-selection](take-selection.md).
