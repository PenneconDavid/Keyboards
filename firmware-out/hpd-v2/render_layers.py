"""Assemble the all-layers picture (dark background, every used layer in one image) for the HPD v2.

    python render_layers.py          -> layers.png             pc_tv_v4, on the keyboard since 2026-12-04
    python render_layers.py v3       -> pc-tv-v3/layers.png    pc_tv_v3, the rollback keymap
    python render_layers.py v5       -> pc-tv-v5/layers.png    pc_tv_v5, built 2026-12-04

It does not redraw anything: it pastes the approved per-layer sheets from review/proposal-v3/
(drawn by review/propose_v3.py) and, for v4, the two sheets that changed from
review/proposal-v4/ (review/propose_v4.py); v5 uses its own seven sheets from
review/proposal-v5/ (review/propose_v5.py). The v3 sheets' footer line, which still said
"not hardware-tested or flashed", is replaced. Unused layers are left out. Live edits made in
Vial are not shown. The default is whichever keymap README.md says is on the keyboard.
"""
import os
import sys

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
V3 = os.path.join(HERE, "review", "proposal-v3")
V4 = os.path.join(HERE, "review", "proposal-v4")
V5 = os.path.join(HERE, "review", "proposal-v5")
W, H, HEAD = 1700, 880, 120
BG, INK, MUTED = "#111820", "#edf2f7", "#afbdca"
VARIANTS = {
    "v3": {
        "out": os.path.join(HERE, "pc-tv-v3", "layers.png"),
        # everyday, number/nav, symbols, function, game WASD, game ESDF
        "sheets": [(0, V3), (1, V3), (2, V3), (7, V3), (5, V3), (6, V3)],
        "title": "Ergohaven HPD v2 (knob left, trackball right) · keymap pc_tv_v3, 6 layers in use",
        "sub": "Firmware: hpd_v2_pc_tv_v3, the rollback keymap (see ../README.md for what is on the board)",
        "footer": "pc_tv_v3 mapping, approved 2026-10-25  ·  knob = volume on every layer  ·  small r,c = Vial matrix address",
    },
    "v4": {
        "out": os.path.join(HERE, "layers.png"),
        # everyday, function, number/nav, symbols, game WoW, game WASD, game ESDF
        "sheets": [(0, V3), (7, V4), (1, V3), (2, V3), (3, V4), (5, V3), (6, V3)],
        "title": "Ergohaven HPD v2 (knob left, trackball right) · keymap pc_tv_v4, 7 layers in use",
        "sub": "Firmware: pc-tv-v4/hpd_v2_pc_tv_v4.uf2, built 2026-12-04 (see README.md beside this picture). Yellow outline = changed from v3",
        "footer": "unchanged from pc_tv_v3 (approved 2026-10-25)  ·  knob = volume on every layer  ·  small r,c = Vial matrix address",
    },
    "v5": {
        "out": os.path.join(HERE, "pc-tv-v5", "layers.png"),
        # everyday, function, number/nav, symbols, game WoW, game WASD, game ESDF
        "sheets": [(0, V5), (7, V5), (1, V5), (2, V5), (3, V5), (5, V5), (6, V5)],
        "title": "Ergohaven HPD v2 (knob left, trackball right) · keymap pc_tv_v5, 7 layers in use",
        "sub": "Firmware: hpd_v2_pc_tv_v5.uf2, built 2026-12-04 (see ../README.md for whether it is on the board). Yellow outline = changed from v4",
        "footer": "",
    },
}


def font(size, bold=False):
    return ImageFont.truetype("C:/Windows/Fonts/segoeuib.ttf" if bold else "C:/Windows/Fonts/segoeui.ttf", size)


def main(variant, out=None):
    v = VARIANTS[variant]
    out = out or v["out"]
    rows = (len(v["sheets"]) + 1) // 2
    img = Image.new("RGB", (2 * W, HEAD + rows * H), BG)
    d = ImageDraw.Draw(img)
    d.text((45, 24), v["title"], font=font(40, True), fill=INK)
    d.text((45, 80), v["sub"], font=font(22), fill=MUTED)
    for i, (layer, folder) in enumerate(v["sheets"]):
        sheet = Image.open(os.path.join(folder, "layer-%02d.png" % layer)).convert("RGB")
        assert sheet.size == (W, H), sheet.size
        if folder == V3:
            s = ImageDraw.Draw(sheet)
            s.rectangle((0, 817, W, H - 1), fill=BG)
            s.text((45, 824), v["footer"], font=font(18), fill=MUTED)
        img.paste(sheet, ((i % 2) * W, HEAD + (i // 2) * H))
    img.save(out)
    print("wrote %s (%dx%d), layers %s" % (out, img.width, img.height, [l for l, _ in v["sheets"]]))


if __name__ == "__main__":
    args = sys.argv[1:]
    variant = args.pop(0) if args and args[0] in VARIANTS else "v4"
    main(variant, args[0] if args else None)
