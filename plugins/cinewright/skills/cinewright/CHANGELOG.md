# Changelog: cinewright

Every change to [SKILL.md](SKILL.md) and its companions, newest first, each with the reason. Reasons cite findings in [RESEARCH.md](RESEARCH.md) (`R-`), lessons in [LEARNINGS.md](LEARNINGS.md) (`L-`), and test runs in [TESTS.md](TESTS.md) (`T-`). State in `evergreen.json`. Protocol: [MAINTENANCE.md](MAINTENANCE.md).

Entry shape: `### C-YYYYMMDD-n · date · one-line summary`, then `because:`, `files:`, and a sentence on what changed.

### C-20261223-1 · 2026-12-23 · a caller's list stays whole: ffmpeg gets no standard input (0.6.45)
- because: ffmpeg reads key presses from the input it inherits. In a shell loop such as `while read f; do ... "$f"; done` it took file names out of the list (of five names two were left), and a `q` in there ended a file early with exit code 0: the cut finder saw 662 of 2,249 frames, and the sound checks read a quarter of a 20-minute file.
- files: ../../../../shared/lib/cine.py and cine_post.py (all copies), ../cinewright-analyze/scripts/cine_analyze.py, ../cinewright-genvideo/scripts/remake.py, ../cinewright-qc/scripts/ (cine_seam.py, mix_profile.py, words.py), ../../../../tests/test_child_stdin.py
- `spawn` in the shared library starts every program there, and `samples` turns its sound bytes into numbers; the library got 300 bytes smaller.

### C-20261222-1 · 2026-12-22 · Pipeline: check the plan before rendering, and a person watches the cut (0.6.41)
- because: R-20261222-1, R-20261222-2
- files: references/pipeline.md
- Two rules with their measured support, a note that 3-8 s is a shot and not a generation, and evidence for planning from the observed end state.

### C-20261110-1 · 2026-11-10 · harvest.json: technique-harvest targets for this unit
- because: user request 2026-11-10: plugins store their own technique-harvest targets (evergreen 1.1.0 harvest.json)
- files: harvest.json (new)
- Data file only; no skill text or version changed.

### C-20261004-3 · 2026-10-04 · Description tuned (S6)
- because: T-20261004-1, L-001
- files: SKILL.md
- Description tuned for triggering: the Use clause adds "plan an idea as shots"; "scene" left the film list for the budget

### C-20261004-2 · 2026-10-04 · Pipeline names the S5 skills (edit, finish, sound)
- because: user request (S5)
- files: SKILL.md
- The stage table's last row split into QC, Edit, Grade and deliver, Sound and mix, each naming its skill and evidence.

### C-20261004-1 · 2026-10-04 · Pipeline names the S3 skills; project layout adds script, design notes and the prop bible
- because: user request (cinewright S3)
- files: SKILL.md, references/project-layout.md
- The Step 2 table gains Script and Design rows and routes the shot list to cinewright-shots with cinewright-movement for actions; the layout lists `script.md`, `design.md` and the optional `bibles/props.json`.

### C-20261003-1 · 2026-10-03 · Created as an evergreen unit (cinewright S1)
- because: user request, R-20261003-1
- files: SKILL.md, references/, needs.json, RESEARCH.md, LEARNINGS.md, TESTS.md, evals/evals.json, evergreen.json, MAINTENANCE.md
- Initial version. Tier `moderate`, interval 30d. First test run is logged in TESTS.md.
