# Changelog: cinewright-curate

Every change to [SKILL.md](SKILL.md) and its companions, newest first, each with the reason. Reasons cite findings in [RESEARCH.md](RESEARCH.md) (`R-`), lessons in [LEARNINGS.md](LEARNINGS.md) (`L-`), and test runs in [TESTS.md](TESTS.md) (`T-`). State in `evergreen.json`. Protocol: MAINTENANCE.md.

Entry shape: `### C-YYYYMMDD-n · date · one-line summary`, then `because:` (IDs or "user request"), `files:` (file and section), and a sentence on what changed. Cite section headings, not line numbers.

### C-20261222-1 · 2026-12-22 · A licence comes from the model's own licence file (0.6.42)
- because: L-002 `licence-from-the-models-own-file`
- files: SKILL.md (Step 2 table, one row), LEARNINGS.md (L-002; the template's example, which carried a second L-001, is removed)
- Five entries held a licence that was wrong or left out who may not use the model. The row says where to read it and what to write down.

### C-20261218-1 · 2026-12-18 · Research refresh (no skill change)
- because: R-20261218-1
- files: RESEARCH.md (Open questions, Findings log)
- Seedance open question updated; Omni 1.1 shutdown date passed to the genvideo card's next verify.

### C-20261105-1 · 2026-11-05 · Row for a model ended on one surface or rerouted by an alias
- because: R-20261105-1
- files: SKILL.md (Step 2 table), RESEARCH.md
- Veo 3.1 ended on the Gemini API while current on Vertex, and Omni 1.1 reroutes to 1.2 on 2026-12-03; the table had no answer for either.

### C-20261006-2 · 2026-10-06 · Retire row split: shut down (the default) and deprecated
- because: T-20261006-1, L-001
- files: SKILL.md (Step 2 table)
- The model-shutdown row now shows `kb retire <slug> --reason R` with the default status named in words; `--status deprecated` has its own row for a model still served.

### C-20261006-1 · 2026-10-06 · Created as an evergreen unit
- because: user request
- files: SKILL.md, RESEARCH.md, LEARNINGS.md, evergreen.json (skills: also TESTS.md and evals/evals.json)
- Initial version. Tier `moderate`, interval 30d. See R-20261006-1 for the research basis; the first test run, for a skill, is logged in TESTS.md.
