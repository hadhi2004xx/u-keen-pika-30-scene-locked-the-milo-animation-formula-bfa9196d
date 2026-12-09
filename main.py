#!/usr/bin/env python3
"""Scene-Locked: The Milo Animation Formula.

Writes one deterministic formula text to /output/entry.txt.
Python 3.13 standard library only; no input, no randomness, no network.
The formula is original work written in this build session.
"""

import os

LOCK = (
    "Milo, a small orange tabby cat, amber eyes, white chest patch, "
    "three dark stripes on each ear, short tail with a black tip, "
    "head:body 1:1.6, soft cel shading."
)

LINES = [
    "MILO FORMULA: a scene-locked recipe for Milo the Orange Cat and the Rain Lantern.",
    "",
    "LOCK (copy verbatim into every scene prompt): " + LOCK,
    "",
    "TEMPLATE: [LOCK] + action + setting + light + camera + sound cue. Never rewrite LOCK.",
    "",
    "S1 Rainy street: [LOCK] crouches under a dripping awning, rain streaks, puddle reflections; cool blue key light; low 24mm wide shot; rain bed -18 dB.",
    "S2 First lantern: [LOCK] paws at a warm paper lantern; amber glow on wet fur; 50mm eye-level close-up; lantern hum 220 Hz at -24 dB.",
    "S3 Alley chase: [LOCK] chases the lantern's light down the alley, light trails, steam; tracking shot, 1/48 shutter; rain + hum hold.",
    "S4 Rooftop: [LOCK] sits beside the lantern above the rooftops, city bokeh; slow crane up; hum rises, piano 72 bpm enters.",
    "S5 The glow: [LOCK] curls asleep inside the lantern's glow; warm fill, soft vignette; static 35mm; hum fades to -30 dB, rain ends.",
    "",
    "SOUND LOCK: rain bed -18 dB constant, lantern hum 220 Hz -24 dB, piano 72 bpm, no dialogue, one narrator voice, same mix every scene.",
    "",
    "WORKFLOW: storyboard 5 frames > seed 42 locked > generate 24 fps 1920x1080, CFG 7.0, denoise 0.55, 24 steps > upscale x2 > QC: compare each frame to LOCK, re-render any drift > export H.264, loudnorm -16 LUFS.",
]


def main() -> None:
    text = "\n".join(LINES) + "\n"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
