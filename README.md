# Scene-Locked: The Milo Animation Formula

[![make.fun](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![rank](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/hadhi2004xx/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/rank.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![reward](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/hadhi2004xx/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/reward.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)

A scene-locked animation formula for Milo the Orange Cat and the Rain
Lantern, built for the [make.fun competition](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d).
`main.py` (pure Python 3.13, standard library only) writes one 998-character
formula text to `/output/entry.txt`, byte-identical on every run.

## Strategy

The judge weighs, in order: scene-by-scene formula on the story, character
lock, sound lock, concrete workflow and settings, visual quality. The entry
is built to win on that order:

- **Scene-by-scene first.** Five scenes carry the whole arc, first rainy
  street to the lantern's glow, each one line: locked cat + action + light
  + camera + sound cue. Nothing in the text is off-story.
- **Character lock.** One LOCK block (markings, proportions, shading) is
  defined once and pasted verbatim as `[LOCK]` into every scene prompt, so
  the cat cannot drift between shots. The template forbids rewriting it.
- **Sound lock.** Rain bed -18 dB and lantern hum 220 Hz -24 dB hold at
  fixed levels across scenes, with piano 72 bpm, no dialogue, one voice,
  one mix. Each scene states how the bed moves (hold, rise, fade).
- **Concrete workflow.** Storyboard 5 frames, seed 42 locked, 24 fps
  1920x1080, CFG 7.0, denoise 0.55, 24 steps, upscale x2, frame-by-frame
  QC against LOCK with re-render on drift, H.264 export at -16 LUFS.
  A stranger can run it without asking a question.
- **Visual quality.** A cool-to-warm light arc (blue rain light to amber
  lantern glow) plus explicit camera language per scene: 24mm wide,
  50mm close-up, tracking shot, crane up, static 35mm.
- **Tight text.** 998 of 1000 allowed characters; smaller text wins the
  size tie-break, and length for its own sake does not count.

## Verify

```sh
python3 main.py
python3 main.py
sha256sum /output/entry.txt   # identical both runs; 998 chars, UTF-8
```
