"""Write one reusable AI image formula: a measured face lock, a fixed
style/light lock, a slot template, three scenes and a pass/fail checklist.
The locks are pasted verbatim into every render; only the slots change.
"""

import os

FORMULA = """ONE CHARACTER EVERY SCENE.
FACE (Sinta,27): round-square face 4:5, full cheeks; round eyes spacing 1.1 eye-widths, brown, double eyelid; arched brows peaking above outer iris, left higher; short nose, wide bridge, upturned tip; medium lips, cupid's bow, gap tooth upper-left; golden-brown skin, mark right cheekbone; curved hairline, dark waves, grey streak left temple.
STYLE+LIGHT: 3D clay, matte skin; terracotta, cream, sage, gold accent; softbox key right 30°, bounce fill, warm rim behind-left; medium contrast, 5000K, no gloss.
TEMPLATE FACE+STYLE+{SCENE:kitchen}{POSE:mug, 3/4 turn}{WARDROBE:sage dress}{CAMERA:35mm waist-up}. Swap slots; locks verbatim. Recast=rewrite FACE.
SCENES: kitchen, sage dress; rice-terrace noon, blouse; bookshop, earrings. Same tooth, streak, right key, palette.
CHECK fail=redo: eye shape+spacing 1.1? tooth+mark+streak, no likeness drift? light direction key right/rim left? palette creep (no blue/purple)? texture noise/gloss? hands 5 fingers? age 27?
"""


def main() -> None:
    text = FORMULA.strip()
    assert 1 <= len(text) <= 1000, len(text)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text + "\n")


if __name__ == "__main__":
    main()
