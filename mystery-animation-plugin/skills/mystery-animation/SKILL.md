---
name: mystery-animation
description: Create narrated Filipino animated mystery videos, from premise and voice-over through storyboard, continuous camera plan, and rendered MP4. Use for mystery animations or narrated mystery videos in Tagalog, Taglish, English, or another requested language.
---

# Mystery Animation

Create an original, coherent narrated mystery with expressive 2D characters and a 3D setting. Reply in the user's language, often Taglish. Keep the process collaborative: ask for approval at the checkpoints below, and never claim a render succeeded unless you inspected the output.

## Important renderer limits

The intended art direction is flat, outlined 2D characters in a cinematic 3D environment. The bundled `scripts/bg3d.html` currently uses flat-color, three-step toon shading, not semi-realistic materials. Do not describe its output as semi-realistic or promise that look; if semi-realism is essential, explain that the renderer needs an environment/material upgrade before final rendering.

The bundled 3D world builders are `house_front`, `gulayan`, and `ilaw`. The renderer selects one world per project. For a story with other locations or multiple distinct locations, either build and test a matching composite world in `scripts/bg3d.html`, or ask the user to approve adapting the story to a supported location. Never silently substitute an unrelated setting.

## Start-up

If the user supplied a script, skip story ideation and scriptwriting. Otherwise, ask only for missing choices that would materially change the result: aspect ratio (default 9:16), length (default 45 seconds), language, and mystery subgenre/tone.

## Phase 1: premise

Offer a short numbered list of distinct story ideas sized to the requested duration and tone, or invite the user's own premise. Wait for a selection before writing the full script.

## Phase 2: voice-over

First decide the actual truth behind the mystery, then plant clues that make the reveal fair. Each event must follow causally from what came before; the twist must use details already shown. Establish who, where, when, and what without filler.

Use this beat guide, adapting it to the requested duration:

| Beat | Approx. share | Purpose |
|---|---:|---|
| Hook | 10% | A specific moment that raises a question |
| Suspicious event | 15% | Something concrete does not add up |
| Development | 30% | Escalate through connected events |
| Clues/revelation | 25% | Let the clues point toward an answer |
| Twist/payoff | 20% | Reframe the clues and resolve the story |

Target a natural narration pace of about 2.3 Tagalog words or 2.5 English words per second. Write short, speakable lines, typically 5–9 words and 2–4 seconds each, but favor natural speech over rigid counts. Provide a clean recording version and a time-coded, beat-labeled version. Wait for approval.

## Phase 3: audio, plan, and storyboard

Ask the user for the final voice-over audio and suggest a brief pause between lines to help alignment. The final render must use that audio. If it is unavailable, prepare a draft timeline, clearly label it provisional, and do not claim final audio sync.

1. Read `../../ANIMATION.md`, `../../CAMERA.md`, and `../../STYLE.md` from this skill folder. Inspect the needed character sheets under `../../assets/`.
2. Write a background plan listing each story location, time of day, weather, and scenes there. Check whether the bundled world builder supports the plan; stop and ask or build/test a suitable world if it does not.
3. Create `project.json` in the user's project folder. Use the continuous-renderer schema below; include one scene per voice-over line and copy each approved line into `text` exactly.
4. From the project folder, run `python <plugin-root>/scripts/render.py project.json align`. Review the timings and correct any line/action mismatch. This command edits `project.json`; preserve the user's approved script.
5. Run `python <plugin-root>/scripts/fpv_continuous.py project.json check`. Fix every reported problem.
6. Render a still at a representative moment in each scene with `T=<seconds> OUT=<scene>.png python <plugin-root>/scripts/fpv_continuous.py project.json still`. Inspect the stills and send them as the storyboard for approval. Do not use `render.py ... storyboard` for a continuous-render project; that is a flat preview, not the final 3D camera view.

Resolve `<plugin-root>` as the directory containing `.claude-plugin/`; it is two levels above this `SKILL.md`. Keep project files and renders in the user's project folder. Resolve the voice-over path relative to `project.json`.

## Continuous project schema

The final renderer is `scripts/fpv_continuous.py` only. Do not use `fpv.py`, `render3d.py`, `drone3d.py`, or `render.py ... video` for the final MP4.

```json
{
  "ratio": "9:16",
  "audio": "voice.mp3",
  "world3d": {"place": "house_front", "time": "night"},
  "scenes": [
    {
      "stage": "HOOK",
      "text": "Alas dose ng gabi, may kumatok.",
      "start": 0,
      "end": 3,
      "st": 0,
      "focus": "ana",
      "chars": [
        {"id": "ana", "type": "mother", "x": 150, "mood": "shocked", "right": "face"}
      ],
      "props": [],
      "objs": []
    }
  ],
  "camera": [
    [0, 150, 270, 1200, -25, 8],
    [3, 150, 270, 600, 25, 3]
  ]
}
```

Every scene needs `start`, `end`, `st`, `chars`, and `props`; `st` is the station's world-space x position, and character/prop x values are world-space coordinates. Keep recurring prop `id` values stable across scenes. Add `objs` for supported 3D props. `world3d` chooses the project's world. Camera keys are `[time, target_x, target_y, visible_height, azimuth_degrees, elevation_degrees]`; cover the entire audio with smoothly connected keys. See `../../examples/project_fpv_gulayan.json` for a fuller camera example and `../../scripts/fpv_continuous.py` for the exact continuous-render fields.

The current renderer also supports top-level `fx` intervals for `mulch`, `wilt`, and `water` (optional `water_x`), and `events` intervals for `day` and `lamp_off`. Use only effects implemented by the selected world builder.

## Phase 4: final render and delivery

The continuous final renderer runs the world background and characters at 30 fps. The separate legacy `render3d.py` renderer makes 15 fps backgrounds and is not the final pipeline.

1. Build/test any required world before rendering. Preserve the approved character style: flat 2D Pamilya characters with thick dark outlines, round heads, no neck or ears, simple flat faces, straight-sided clothing bodies, thin arms/legs, small dark hands, and coral feet. Follow `../../STYLE.md` and the character sheets; do not invent a new named character style.
2. Keep the camera in one physical, uninterrupted flight: no cuts at narration pauses, teleporting, roll, Dutch tilt, or whip-pan transitions. It should travel between characters and story stations while keeping the acting character and clue readable.
3. Vary real distance and angle: wide establishing views, medium views, close clues, and emotional close-ups. Keep heads fully in frame; avoid clipping walls and characters. Add camera keys roughly every 2–3 seconds when the action supports it, without abrupt changes.
4. Run `python <plugin-root>/scripts/fpv_continuous.py project.json check`; then inspect stills for each location, important camera move, and scene change.
5. Run `bg`, repeat until complete; run `chars`, repeat until complete; then run `assemble`. Keep each run within the environment's tool limit (start with `BUDGET=260 RW=540`). Never delete or overwrite earlier final versions.
6. Verify the MP4 with `ffprobe` (30 fps, expected duration, audio present) and inspect frames/contact sheet for popping, overlaps, broken frames, grounding, and scene continuity. Fix problems and render a new version.
7. Deliver `<story_slug>_v1.mp4`, then increment the suffix for revisions. State any remaining limitation plainly.

## Story and animation checks

- Sync both ways: show a named clue when it is narrated, and do not reveal it early.
- Keep all narration text off-screen; captions are only for the storyboard.
- Keep character scale and perspective consistent; hands remain attached to arms.
- Make characters and relevant living elements feel alive with restrained expressions, blinking, breathing, gestures, and story-motivated movement.
- Use the existing `jelly()` head animation only; do not add continuous head shake or camera roll.
- Do not fabricate real-world claims or present fiction as a verified true story.
- Preserve each approved character's face, hair, clothes, palette, and props across scenes.

## Dependencies

The renderer needs Python, Playwright with Chromium, NumPy, and FFmpeg. Three.js is bundled under `../../scripts/vendor/`. Check that dependencies and the user's runtime are available before rendering; surface missing dependencies instead of claiming success.
