# Learnings: cinewright-curate

Procedural lessons for [SKILL.md](SKILL.md). Research findings live in [RESEARCH.md](RESEARCH.md); every change is logged in [CHANGELOG.md](CHANGELOG.md); test runs in [TESTS.md](TESTS.md); state in `evergreen.json`. Format and write-time gate: MAINTENANCE.md (LEARNINGS-FORMAT). Retired entries go to LEARNINGS-ARCHIVE.md with a reason.

Write an entry the moment a real signal happens: a user correction, the same error twice, a discovered workaround, an environment fact, a stated preference, a failed test or a failure in use. Check existing entries first, by meaning (`evergreen.py search "<the lesson>" --kinds learnings` finds near-duplicates in every registered unit): add / update / retire / none. Trigger and Hypothesis are required. Promote after three confirmations; retire when harmful > helpful.

## Active

### L-001 · 2026-10-06 · `optional-flag-copied`: a bracketed optional flag in a command table gets copied
- Trigger: T-20261006-1, outcome-1 on Sonnet 0 of 3: every run retired a model that was "shut down for good" with `--status deprecated`, copied from the table row `kb retire <slug> --reason R [--status deprecated]`.
- Hypothesis: the model reads the bracketed option as part of the command to run, and the row named both cases at once.
- Rule: one table row per case, each with the exact command it needs; name the default in words, never as a bracketed flag.
- Evidence: C-20261006-2; T-20261006-2 rerun after the edit: Sonnet outcome-1 3 of 3, confirmed 2026-10-06
- Scope: skill
- Status: active · helpful 0 · harmful 0 · last_confirmed 2026-10-06

### L-002 · 2026-12-22 · `licence-from-the-models-own-file`: half-read licences sat in five entries
- Trigger: the refresh of 2026-12-22 read the licence files themselves and found five entries wrong or half right: Qwen-Image-2.1 as Apache-2.0 (its file allows research and evaluation only), LTX-2.x as "commercial use free" (free below 10 million USD revenue a year), the MiniMax H3 card with the excluded countries only in its frontmatter, Viggle Remake without them, and the speech engine OmniVoice as free for commercial use (its weights are CC BY-NC).
- Hypothesis: the licence came from an earlier model of the family, from a workflow page or from a node pack's list, and no step asked for the file.
- Rule: take a licence from the licence file in the model's own repository, and write what it refuses: commercial use, revenue above a limit, countries, the results as well as the weights.
- Evidence: C-20261222-1; cinewright-continuity C-20261222-1, cinewright-genvideo C-20261222-4 and C-20261222-5, cinewright-voice C-20261222-5
- Scope: skill
- Status: active · helpful 0 · harmful 0 · last_confirmed 2026-12-22
