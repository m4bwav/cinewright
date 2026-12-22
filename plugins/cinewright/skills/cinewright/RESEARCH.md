# Research: cinewright

Findings that back [SKILL.md](SKILL.md). Changes they caused are logged in [CHANGELOG.md](CHANGELOG.md); procedural lessons live in [LEARNINGS.md](LEARNINGS.md); test runs and their evidence in [TESTS.md](TESTS.md); schedule and state in `evergreen.json`. Protocol: [MAINTENANCE.md](MAINTENANCE.md).

Topic: AI filmmaking pipeline: directing, producing and routing an idea to a delivered AI-generated film. Tier `moderate`. Last refresh 2026-12-22; next due in `evergreen.json`.

## Current understanding

- Settled: generated clips drift because each is generated alone; a written pipeline where each stage writes a file the next stage reads is the fix every serious tool converges on (PLAN.md research brief, 2026-10-03).
- Settled: shots of 3-8 s with one subject, one action and one camera move are the unit hosted and local models follow best. A generation can be longer (30 s on Kling 4.0 and Seedance 2.6, 60 s on PixVerse V7, 2026-12) and hold several such shots.
- Settled (one benchmark, 2026-12): agents measure an edit well and judge it badly. None tested plays its own cut back.
- Settled (two papers, 2026-11 and 2026-12): checking the plan before the render, and planning on from what the footage shows, both keep a story together better than following the plan blindly.
- Settled: several shots inside one generation (timestamp blocks) hide seams better than separate clips cut together.
- Moving: hosted models change monthly (Sora 2 API closed 2026-09-24; Veo left the Gemini API 2026-10-22; Kling 4.0 and Seedance 2.6 arrived by December). The router must not hard-code a model; genvideo owns model cards.
- Contested: how much a planning layer improves a finished film. Sixteen public video skills and a run with no skill passed the same mechanical checks in one comparison (2026-10), so only a blind A/B by viewers can show it. Until one is run the claim is unproven.

## Open questions

- Does the router trigger on casual requests ("make me a video about X") without stealing plain video-editing requests? Test in S6.
- Is a brief.md stage worth its tokens, or should beats live in the style bible?
- Would a list of story facts (who has the key, who knows about the letter, with the scene where each became true) catch errors that `continuity diff` misses? Try it on a film of ten scenes or more.

## Search plan

Four tracks; every refresh runs at least one query on each, scoped to the time since the last refresh.

Subject:

- `AI short film workflow shot list consistency <year>`
- `AI filmmaking pipeline storyboard to video model <month> <year>`

Tooling:

- `path:SKILL.md "film director"` on GitHub code search, sorted by recently updated; skills.sh weekly installs for `film director`
- `https://registry.modelcontextprotocol.io/v0/servers?search=video`
- Supersession sweep: `"film director" skill deprecated OR archived <year>`; archive flag on DirectorSKILL and smixs/visual-skills

Practice:

- `"how I made" AI short film Veo OR Kling workflow <year>`
- `AI short film making of consistency workflow <month> <year>`
- Official forums and discussion pages: https://discuss.ai.google.dev/c/gemini-api/4, https://forum.comfy.org/, https://github.com/Comfy-Org/ComfyUI/discussions. Reddit refuses automated reads (403): open r/aivideo in a browser.
- Lists that grade public video skills: https://github.com/zhuyansen/awesome-claude-video-skills

Testing:

- `AI video planning evaluation shot list benchmark <year>`; https://agenticvbench.com
- `path:SKILL.md video evals`

Best sources (primary first): Google Veo prompt guide, vendor docs per model, Katz and Murch for craft. Noisy: listicles of "best AI video tools".

## Findings log

Newest first. `Track` is subject, tooling, practice, or testing.

### R-20261222-1 · 2026-12-22 · Agents measure an edit but do not watch it
- Summary: AgenticVBench Pro gave 12 coding agents and three video agents 53 complete post-production jobs in real editing apps, graded against the edit the client released (1.0). The best averaged 0.39. They scored well on what a brief states and a meter confirms, and worst on where each cut lands, because no harness plays the edit back. A command line beside the app added about 0.1 for two of three agents; video-specific harnesses showed no advantage over coding ones. In a separate comparison, 16 public video skills and a run with no skill all passed the same four mechanical checks. The pipeline had no rule that a person must watch the cut.
- Track: testing, practice
- Sources: https://arxiv.org/abs/2612.14340, https://agenticvbench.com, https://github.com/zhuyansen/awesome-claude-video-skills
- Magnitude: 0.25
- Applied: C-20261222-1

### R-20261222-2 · 2026-12-22 · Check the plan before the render, then plan on from the footage
- Summary: Continuo keeps typed story facts in a ledger and checks each planned shot against it before any frame is made. On 823 questions about pairs of scenes its plans answered 0.80 correctly, other planners 0.66 at most. It measures the plan, not the finished film; the authors expect that much of what is lost between scenes is lost there. CineDirector counts an event as done only when the clip shows it and plans the rest from that: finished events rose from 0.70 to 0.94 and correct state changes from 0.52 to 0.66. Both support the order used here (bibles, cards, continuity diff, render, observed end state into the next card).
- Track: subject
- Sources: https://arxiv.org/abs/2611.37030, https://arxiv.org/abs/2612.33548
- Magnitude: 0.2
- Applied: C-20261222-1; open question on a list of story facts

### R-20261222-3 · 2026-12-22 · Comparable tools and the length of one generation
- Summary: New since October: film-director-skill-plugin (Apache-2.0, 2026-11-22), script to film in four steps with a Blender proxy as reference and check, a table of states per shot (who holds what, which doors are open) that the agent fills and compares by reading, and two exchange formats for job sheets and shot lists. visual-skills (CC-BY-4.0) and DirectorSKILL (MIT) are still maintained. The MCP registry's video servers are mostly paid hosted generators. Longest single generations on sale: 30 s (Kling 4.0, Seedance 2.6, Muse Video 2), 45 s (Kling 4.5 Preview, HappyWan), 60 s (PixVerse V7). No first-person account of a finished short from December was found. Leads not used: CamPilot (camera planning learned from 14,000 films), Film World Model (a 3D simulation of the story as the reference for every shot).
- Track: tooling, subject
- Sources: https://github.com/memoryoffish/film-director-skill-plugin, https://github.com/smixs/visual-skills, https://docs.dev.runwayml.com/changelog.md, https://kling.ai/document-api/updates/api.md, https://arxiv.org/abs/2609.10943, https://arxiv.org/abs/2612.24488
- Magnitude: 0.2
- Applied: C-20261222-1 (the note on shot length)

### R-20261221-1 · 2026-12-21 · Directions for a dubbed or voiced line: scene, delivery, then how the feeling moves inside the line
- Summary: PromptDub writes director notes for a text-to-speech model from the original clip: a vision model describes the scene and the character's state, an audio model describes the delivery, and a language model merges both into one global mood plus the change within the line. Listeners preferred it in 91% of blind comparisons over expressive speech baselines, and emotion similarity rose from 0.87 to 0.90. For a voice brief: give the scene, the delivery, and where in the line the feeling turns, not one emotion word. Self-reported; no code used here.
- Track: subject
- Sources: https://arxiv.org/abs/2612.29967
- Magnitude: minor
- Applied: none (kept as a note)

### R-20261221-2 · 2026-12-21 · ComfyUI-SYSTMS-Pose: face and body rigs driven by audio or video
- Summary: Nodes that build pose and face control for Wan VACE from Sapiens2. Not tried: it needs Sapiens2 weights and Wan 2.1 VACE, and the local route here is MiniMax H3, which takes neither. Look again if a shot needs lip-synced control on Wan.
- Track: subject
- Sources: https://github.com/systms-ai/ComfyUI-SYSTMS-Pose
- Magnitude: minor
- Applied: none (kept as a note)

### R-20261220-1 · 2026-12-20 · ShotFix: Agentic Tree Search for Multi-Shot Video Generation
- Summary: When a shot fails the script (missing objects, unfinished actions, character drift), searches over which input to revise (prompt, reference images or keyframe) instead of resampling. For cinewright: a per-shot diagnosis order for failed takes.
- Track: subject
- Sources: https://arxiv.org/abs/2612.16083
- Magnitude: minor
- Applied: none (kept as a note)

### R-20261219-1 · 2026-12-19 · Motion Without State: Probing Dynamical Consistency and Conditioning Bias in Video Models
- Summary: Nine image-to-video models: generated motion follows local visual cues and boundary control, not propagated physical state; geometry, wording and clip length bias it. For cinewright: physics-heavy shots need short clips and blocking, not prompt wording.
- Track: subject
- Sources: https://arxiv.org/abs/2610.05135
- Magnitude: minor
- Applied: none (kept as a note)

### R-20261219-2 · 2026-12-19 · Manga2Animate: An Agentic Framework for Faithful Manga Animation with Script and Storyboard Planning
- Summary: Splits adaptation into a grounded script and a storyboard before video generation, keeping characters and style faithful to the source panels. For cinewright: confirms script then storyboard intermediates when adapting comics or boards.
- Track: subject
- Sources: https://arxiv.org/abs/2610.26851
- Magnitude: minor
- Applied: none (kept as a note)

### R-20261218-1 · 2026-12-18 · RigidBench: Evaluating Rigid-Body Physics in Video Generation Models
- Summary: Comparing eight video models against simulator rollouts on ten separate measures, no model led on all, and higher SSIM went with larger 3D trajectory error (r=0.89); fine-tuning on simulator data cut trajectory error about 20% with no SSIM change. For cinewright: never pick takes for physical motion by frame-similarity scores; check object paths, contacts and identity separately.
- Track: subject
- Sources: https://arxiv.org/abs/2608.15555
- Magnitude: minor
- Applied: none (kept as a note)

### R-20261218-2 · 2026-12-18 · Beyond Coherence: Benchmarking Professional Editing-Technique Execution in Multi-Shot Audio-Video Generation
- Summary: CutCraft adds explicit editing specs (J-cuts, L-cuts, transition timing, montage) to multi-shot prompts and finds 13 current models produce coherent output without executing the requested techniques; an agentic baseline that plans, renders shot by shot and composes in post realizes them. For cinewright: do J/L cuts and transition timing in the edit, not in the generation prompt.
- Track: subject
- Sources: https://arxiv.org/abs/2609.08275
- Magnitude: minor
- Applied: none (kept as a note)

### R-20261217-1 · 2026-12-17 · Direct, Parallel, or Sequential? Training-free multi-subject image-to-video
- Summary: Systematic comparison of generating several subjects jointly vs decomposing them in parallel or in sequence with a pretrained I2V model. For multi-character shots: test decomposition when joint generation merges identities.
- Track: subject
- Sources: https://doi.org/10.1145/3841458.3841542
- Magnitude: minor
- Applied: none (kept as a note)

### R-20261217-2 · 2026-12-17 · Clips2Story: training-free storyboarding from a pool of clips
- Summary: Text descriptors per clip, retrieval by keyword, then an LLM orders the clips into a short story. Same shape as a rough-cut pass over a folder of takes.
- Track: subject
- Sources: https://arxiv.org/abs/2611.05992
- Magnitude: minor
- Applied: none (kept as a note)

### R-20261217-3 · 2026-12-17 · CineRecon: agentic cinematic reconstruction benchmark
- Summary: Agents rebuild reference film clips as editable dynamic 3D scenes with tools. Watch item for the blockout route.
- Track: subject
- Sources: https://arxiv.org/abs/2610.16577
- Magnitude: minor
- Applied: none (kept as a note)

### R-20261003-1 · 2026-10-03 · Initial research
- Summary: Built the router from PLAN.md and the 2026-10-03 research brief (subject), the packaging check (tooling: physical plugin folders, six frontmatter keys), the competitor study (practice: no competitor ships an executable compiler or continuity diff), and TESTING.md (testing: evidence outside the transcript).
- Track: subject
- Sources: https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-veo-3-1, https://code.claude.com/docs/en/plugins/marketplace-reference
- Magnitude: n/a (initial)
- Applied: C-20261003-1
