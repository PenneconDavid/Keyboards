"""Assemble the all-layers picture (dark background, every used layer in one image) for the HPD v2.

    python render_layers.py [out.png]      -> ../layers.png    the keymap on the keyboard (pc_tv_v5)

It does not redraw anything: it pastes the approved per-layer sheets from review/proposal-v5/
(drawn by review/propose_v5.py). Unused layers are left out. Live edits made in Vial are not shown.
When a new keymap goes on the board, point SHEETS at its proposal folder and update TITLE.
"""
import os
import sys

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
SHEET_DIR = os.path.join(HERE, "review", "proposal-v5")
OUT = os.path.join(HERE, "..", "layers.png")
W, H, HEAD = 1700, 880, 120
BG, INK, MUTED = "#111820", "#edf2f7", "#afbdca"
# everyday, function, number/nav, symbols, game WoW, game WASD, game ESDF
SHEETS = [0, 7, 1, 2, 3, 5, 6]
TITLE = "Ergohaven HPD v2 (knob left, trackball right) · keymap pc_tv_v5, 7 layers in use"
SUB = "Firmware: hpd_v2_pc_tv_v5.uf2 (built 2026-12-04, on the keyboard). Yellow outline = changed from v4"


def font(size, bold=False):
    return ImageFont.truetype("C:/Windows/Fonts/segoeuib.ttf" if bold else "C:/Windows/Fonts/segoeui.ttf", size)


def main(out):
    rows = len(SHEETS)  # one column, top to bottom (David, 2026-12-14)
    img = Image.new("RGB", (W, HEAD + rows * H), BG)
    d = ImageDraw.Draw(img)
    d.text((45, 24), TITLE, font=font(40, True), fill=INK)
    d.text((45, 80), SUB, font=font(22), fill=MUTED)
    for i, layer in enumerate(SHEETS):
        sheet = Image.open(os.path.join(SHEET_DIR, "layer-%02d.png" % layer)).convert("RGB")
        assert sheet.size == (W, H), sheet.size
        img.paste(sheet, (0, HEAD + i * H))
    img.save(out)
    print("wrote %s (%dx%d), layers %s" % (os.path.normpath(out), img.width, img.height, SHEETS))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else OUT)
