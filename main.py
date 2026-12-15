#!/usr/bin/env python3
"""Write the reusable same-face image formula to entry.txt."""
import os

TEXT = """ONE FORMULA, SAME FACE: Mara Venn, 34
FACE (verbatim): long oval, jaw 0.72x cheekbones, tapered chin; eye-gap=1, L iris amber #B7791F, R hazel #6B7A3A; low straight brows, narrow bridge, upturned tip; full lower/flat upper lip; 4mm mole 4-o'clock below L mouth; copper center-part, peak L temple; freckles bridge only; matte pores, unsmoothed.
STYLE+LIGHT (verbatim): gouache-photo, fine paper grain; palette #1E2A32/#B45A32/#8FA58B/#F2E6D0 only; key45°L 4300K soft, rimR 6500K, fill 4:1, deep shadows, no neon.
TEMPLATE: [FACE], [ACTION=gaze camera], [WARDROBE=cream coat], [SCENE=sage studio], [POSE=waist-up 15°], [CAMERA=85mm eye-level f/2.8], [STYLE+LIGHT]. Slots only; recast FACE, keep light/palette.
SCENES: 1 Mara cream coat, sage studio, brass key. 2 ink raincoat, wet harbor dawn, key L. 3 copper dress, library reading, rim R.
QC any NO=reject: iris/mole sides? eye-gap/jaw ratio hold? shadows fall R? 4 hues only? grain/raw skin? 5 fingers, matched eyes? Redo failed slot only.
"""


def main():
    out = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
