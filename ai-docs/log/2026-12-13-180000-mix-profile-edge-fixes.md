## [2026-12-13] fix | mix_profile.py edge cases from an independent verifier (0.6.38)

- Silent (integrated at or under -60 LUFS, or no window over -70 dB) and under 1 s input now get status "silent" or "too short" and exit 1 instead of scoring mostly ok.
- dead_air_s counts any 100 ms window under max(body - 35 dB, -60 dB), so near-silence is measured even when the body level is low.
- Missing --profile and missing mix files give one clean line naming the file; score --loo REF1 REF2 REF3 works without --profile.
- Checks: 193 tests OK; kb lint 0 errors; budget YELLOW (repo ZIP, unchanged); plugin validate passed on root and every plugins/* folder; scrub has no hits in the changed files.
