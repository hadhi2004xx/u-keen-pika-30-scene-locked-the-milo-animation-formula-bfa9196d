#!/usr/bin/env python3
"""Scene-Locked: The Milo Animation Formula.

Writes one deterministic formula text to /output/entry.txt.
Python 3.13 standard library only; no input, no randomness, no network.
The formula is original work written in this build session.
"""

import os

LOCK = (
    "Milo, small orange tabby, amber eyes, white chest patch, "
    "3 stripes per ear, black-tipped tail, head:body 1:1.6, cel shading."
)

def build_entry() -> str:
    """Assemble the formula text; every scene reuses LOCK verbatim."""
    lines = [
        "MILO FORMULA: Milo the Orange Cat and the Rain Lantern",
        "LOCK (verbatim every scene): " + LOCK,
        "TEMPLATE: [LOCK]+action+light+camera+sound.",
        "S1 Rainy street: [LOCK] under a dripping awning; puddle reflections; cool blue light; low 24mm wide; rain -18dB.",
        "S2 First lantern: [LOCK] paws at a warm paper lantern; amber glow on wet fur; 50mm close-up; hum 220Hz -24dB.",
        "S3 Alley chase: [LOCK] chases the light; light trails, steam; tracking shot; rain+hum hold.",
        "S4 Rooftop: [LOCK] by the lantern above rooftops; city bokeh; slow crane up; hum rises, piano 72bpm.",
        "S5 The glow: [LOCK] asleep in the lantern glow; warm fill, vignette; static 35mm; hum -30dB, rain ends.",
        "SOUND: rain -18dB, hum 220Hz -24dB, piano 72bpm, no dialogue, one voice, same mix every scene.",
        "WORKFLOW: storyboard 5>seed 42>24fps 1920x1080, CFG 7.0, denoise 0.55, 24 steps>upscale x2>QC vs LOCK, fix drift>H.264, -16 LUFS.",
    ]
    return "\n".join(lines) + "\n"


def main() -> None:
    text = build_entry()
    # Gate mirror: the scorer accepts 1-1000 UTF-8 chars, not only whitespace.
    assert 1 <= len(text) <= 1000 and text.strip(), "entry out of gate range"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
