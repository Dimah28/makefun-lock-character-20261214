"""Write the reusable AI-video character-lock formula to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "1 LOCK: One sheet (front/side/back, 6 expressions, 4 poses). Paste anchors verbatim in every prompt: "
    "'Milo, 9, round face, amber eyes, black bob, red clip, teal hoodie, mustard shorts, white sneakers, "
    "3-head proportions, flat cel, thick outline, teal/mustard/cream.' "
    "2 SHOT: '[anchors] + [one action, place], [shot size], 35mm, soft window light, same style. "
    "Negative: new face/hair/outfit, extra fingers, text, morphing.' "
    "3 CONTINUITY: sheet as character reference (0.8), fixed seed family, LoRA/adapter if supported; "
    "lock wardrobe, props, background; each shot starts on the previous last frame; keep eyeline/screen direction. "
    "4 SOUND: dialogue first, one voice ('bright child, slight lisp, calm', 140 wpm, marked pauses); "
    "lip-sync to phonemes, check at 200% zoom; room tone, music -18dB under voice, SFX on actions. "
    "5 QC: face drift: raise reference, lower motion. Flicker: deflicker, 24fps interpolation. "
    "Bad hands: crop/regenerate. Upscale 2x last; export 1080x1920 H.264."
)


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
