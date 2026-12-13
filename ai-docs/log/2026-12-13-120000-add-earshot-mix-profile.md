## [2026-12-13] add | earshot harvest: qc mix_profile.py (profile, leave-one-out, planted faults) and launch-film norms

- mix_profile.py is a skill-own cinewright-qc script, not a `qc profile` flag: as a cine.py subcommand it took shared/lib to 211 KB (red at 200). Same reason as words.py on 2026-12-04.
- Metrics are model-free (ffmpeg ebur128, PCM windows): earshot's music share needs a model and is left out.
- Measure: profile from three finished films, held-out fourth film: before only `qc loud` (web FAIL at -16.7 LUFS), after 10 ok, 1 near (high band -7.3 dB), 1 miss (7.9 s fade tail). Selftest on the held-out film: 7 of 7 planted faults caught. Leave-one-out over three films: 6 misses, mostly one film with a 15 s tail and 89 s of near-silence; three references are too few for a tight profile.
- Checks: 187 tests OK; kb lint 0 errors; budget YELLOW (shared/lib 200 KB, unchanged); plugin validate passed on root and every plugins/* folder; scrub has no hits in the changed files.
- mix-and-loudness.md gained a Notes bullet on short promo and launch films (seven films, an observation, not a standard).
