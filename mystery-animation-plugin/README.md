# Mystery Animation Claude Code plugin

This is the maintained plugin source. It includes the `mystery-animation` skill, its reference guides, character artwork, render scripts, and example projects. The older `mystery-animation-v2.1.skill` at the repository root is the original upload; use this plugin folder for new installs.

## Test with Claude Code

Install the plugin's runtime dependencies first: Python, Playwright with Chromium, NumPy, and FFmpeg. Three.js is bundled. Then load this directory in a Claude Code session:

```sh
claude --plugin-dir /path/to/mystery-animation-plugin
```

The plugin exposes the skill instructions; rendering still runs locally and requires the included scripts and dependencies. For scripts, resolve the plugin root (the directory containing `.claude-plugin`) and run commands from the story project's directory. Keep story JSON, audio, and rendered output in that project directory.

This is a Claude Code plugin layout, not a promise that every Claude app accepts the folder as an upload. Other Claude clients may support uploading a skill separately, but the renderer will only work if that client can access the complete project files and run the local dependencies.

## Standalone skill archive

The repository root also contains `mystery-animation-v2.2.skill`, a standalone bundle with `SKILL.md` at the expected skill-folder root and its referenced resources alongside it. Rebuild it after editing the skill or bundled files with:

```sh
python scripts/package_skill.py
```

## Workflow notes

- The final renderer is `scripts/fpv_continuous.py`; the 30 fps background and character pipeline is not interchangeable with the legacy 15 fps background renderer.
- The bundled 3D builder currently supports `house_front`, `gulayan`, and `ilaw`. Other or multi-location stories need a tested world builder.
- The bundled environment is toon-shaded. Semi-realistic materials are a desired art direction, but are not implemented by the current renderer.
- `examples/project_fpv_gulayan.json` shows the continuous-renderer schema; replace its `voice.mp3` placeholder with the approved recording before rendering. `project3d_example.json` is a legacy example, not the final pipeline.
- See `skills/mystery-animation/SKILL.md` for the complete workflow and limitations.
