# cinewright (core plugin)

Plan AI video like a film crew. Six skills:

- `cinewright`: the director. Takes an idea through brief, bibles, shot cards, continuity check, prompts, render, QC and edit, and says which skill handles each stage.
- `cinewright-shots`: the shot planner. Blocks each scene, picks the coverage the cut needs, writes one card per shot, prints the shot list (`cine.py cards list`) and groups shots into generations.
- `cinewright-continuity`: the script supervisor. Writes character, prop, location, scene-axis and style bibles, then diffs every shot card against them: identity strings, wardrobe, props in hand, the 180-degree rule, screen direction, eyelines, the 30-degree rule, time of day.
- `cinewright-genvideo`: the prompt compiler. Turns a checked card plus the bibles into one model's prompt and settings, with the cost of a hosted take. Models: Veo 3.1, Gemini Omni 1.2, Kling 4.0 and 3.0, Seedance 2.5 and 2.6, Muse Video 2, PixVerse V7, HappyWan, Runway Gen-4.5, Luma Ray3.2, MiniMax H3, Wan 2.2, LTX-2.5 and SANA-Video 2.5. It also helps to choose one: rights first, then size, length, references and price.
- `cinewright-qc`: the take reviewer. Contact sheets, spec and loudness checks (ffmpeg), a rubric built from the shot card, and failure codes routed to the cheapest fix.
- `cinewright-analyze`: takes an existing video apart into shots, sizes, moves and set measures, rebuilds it as shot cards, and lists the signs that a video was made by AI.

Each skill ships `scripts/cine.py` (Python 3.9+, standard library, no network). Writing a prompt never starts a render; hosted renders cost money and the skills ask first.

For deeper craft install `cinewright-craft`: script, design, sets, movement, camera, history styles, edit, finish, sound and voice. License: MIT.
