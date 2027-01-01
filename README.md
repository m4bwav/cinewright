# cinewright

![A cinema camera on a tripod aimed at a storyboard wall, with a strip of film across the desk](assets/banner.jpg)

Film craft for AI video. cinewright makes an agent plan a film like a crew and check it like a script supervisor, so separately generated shots keep the same people, wardrobe, props, eyelines, screen direction and light. Each shot is a generator-neutral shot card; a compiler turns a card plus the project's bibles into a given model's prompt.

Status: released and in upkeep; the version is on the [releases page](https://github.com/m4bwav/cinewright/releases). Install routes proved on Windows 11: Claude Code, GitHub Copilot CLI and `gh skill`.

## What is here

| Plugin | Skills | For |
|---|---|---|
| `cinewright` | `cinewright` (director and router), `cinewright-shots` (shot list and coverage), `cinewright-continuity` (script supervisor), `cinewright-genvideo` (prompt compiler for 14 models, and which one to take), `cinewright-qc` (take review with ffmpeg), `cinewright-analyze` (take an existing video apart into notation, measure its sets, rebuild; AI-made video tells) | everyone |
| `cinewright-craft` | `cinewright-script` (logline, beats, dialogue), `cinewright-design` (turnarounds, props, costume, color), `cinewright-sets` (set plans, wall strings, plates), `cinewright-movement` (weight, fights, battles, hard subjects), `cinewright-camera` (lens, light, format), `cinewright-history` (style cards), `cinewright-edit` (cutting, pacing), `cinewright-finish` (grade, crop, VFX, delivery), `cinewright-sound` (layers, mix, loudness), `cinewright-voice` (character voices that match shot to shot) | deeper craft |
| `cinewright-dev` | `cinewright-curate` (add, verify and retire knowledge-base entries; refresh model cards; works in a clone of this repository) | maintainers |

The [wiki](https://github.com/m4bwav/cinewright/wiki) has the pipeline step by step, every `cine.py` command with real output, the video models and an FAQ.

Beside the prompts, the scripts make an animatic from stills, check the join between two generated segments, match a clip's colour to a still, fit narration and write its captions, and take an existing film apart ([examples with pictures](https://github.com/m4bwav/cinewright/wiki/Post-Tools)).

A worked example lives in [examples/three-shot/](examples/three-shot/): a one-line idea taken through brief, script, shot list, bibles, design notes, a continuity diff that catches a planted error, and compiled Veo and MiniMax H3 prompts.

## Install

New to this? Start with [Getting started](https://github.com/m4bwav/cinewright/wiki/Getting-Started).

| Host | How |
|---|---|
| Claude Code | `/plugin marketplace add m4bwav/cinewright`, then `/plugin install cinewright@cinewright` (and `cinewright-craft@cinewright` for the craft skills) |
| Google Antigravity | `agy plugin install https://github.com/m4bwav/cinewright` |
| GitHub Copilot CLI | `copilot plugin marketplace add m4bwav/cinewright`, then `copilot plugin install cinewright@cinewright` |
| Any agent with the GitHub CLI | `gh skill install m4bwav/cinewright cinewright-continuity --agent claude-code` (plain skill names; `--agent` picks the host folder) |
| claude.ai | Customize > Skills > Upload skill, one ZIP per skill from the release assets |

Install the core plugin first: the craft skills compile through `cinewright-genvideo`'s model cards. Installing copies the skill folders; nothing runs until a skill is used.

## What it runs and fetches

Each skill ships `scripts/cine.py` (Python 3.9+, standard library only; [how to install](https://github.com/m4bwav/cinewright/wiki/Install-Python)). It reads and writes JSON and Markdown in your project folder. It makes no network calls and never renders: writing a prompt never starts a paid render. The qc commands call ffmpeg and ffprobe on clips you already have ([how to install](https://github.com/m4bwav/cinewright/wiki/Install-Ffmpeg)). The optional `qc judge` asks a local Ollama vision model ([how to install](https://github.com/m4bwav/cinewright/wiki/Install-Ollama)).

## Developing

```
python -m unittest discover -s tests     # tests
python scripts/cine.py kb lint           # schemas, links, copies, manifests
python scripts/cine.py budget            # size budgets (green, yellow, red)
python scripts/cine.py build             # copy shared/ into skills, rebuild indexes
python scripts/cine.py zip cinewright-continuity   # claude.ai upload ZIP in dist/
python scripts/cine.py kb due                      # entries past their re-check interval (cinewright-curate)
python scripts/cine.py scrub --names FILE          # private details in tracked files, before going public
```

Edit shared vocabulary, schemas and the library in `shared/`, never the copies inside skills; `build` copies them and `kb lint` fails on drift. The plan is [ai-docs/plans/PLAN.md](ai-docs/plans/PLAN.md).

## Works with

Each partner is optional. cinewright works alone, and the plugins share files, not code.

- [voicewright](https://github.com/m4bwav/voicewright): `cinewright-voice` hands it the cast, and each character keeps one voice from shot to shot, read from a shared `voices.json`.
- [sfxwright](https://github.com/m4bwav/sfxwright): the shot list becomes a sound list, and cinewright reads `sounds.json` back at the edit, so effects are planned per shot.
- [musicwright](https://github.com/m4bwav/musicwright): `musicwright-score` fits a score to the cut, landing hits on beats and ducking under dialogue. Sound design and dialogue stay here.
- [polywright](https://github.com/m4bwav/polywright): 3D blockouts, crowd and army passes, and MP4 encodes at an exact frame count for previs and battle shots. Shot planning stays here.
- [askwright](https://github.com/m4bwav/askwright): take picks and route choices go on a review page instead of into chat.
- [grindwright](https://github.com/m4bwav/grindwright): on a long film it keeps the video and edit lanes moving between other jobs.
- [readwright](https://github.com/m4bwav/readwright): when a film adapts a book, it finds the scene's passages without loading the whole book.
- [tokenwright](https://github.com/m4bwav/tokenwright): film sessions are long and full of reads, and tokenwright shows where the tokens went and how to cut them.
- [fractalwright](https://github.com/m4bwav/fractalwright): fractalwright renders fractal zooms and stills; cinewright encodes, cuts and delivers them as finished video.

More on the wiki's [Works with](https://github.com/m4bwav/cinewright/wiki/Works-With) page.

## Credits

Ideas (not text) from MIT-licensed skill repositories, including DirectorSKILL: response-size ceilings, the repair cost ladder, one owning reference per dimension, continuing from the previous take's observed end state, one change per reroll. Film craft from Arijon, Block, Bordwell and Thompson, Brown, Cousins, Field, Katz, Landis, LoBrutto, Mascelli, McKee, Miller, Murch, Riley, Rowlands, Snyder, Thomas and Johnston, and Weston, cited in each entry.

Banner image generated locally with Z-Image Turbo in ComfyUI, seed 18210612; prompt and workflow in [assets/banner-workflow.api.json](assets/banner-workflow.api.json). The social preview, [assets/social-preview.jpg](assets/social-preview.jpg), is the same image cropped to 1280 by 640 with the title added.

## License

MIT, see [LICENSE](LICENSE).
