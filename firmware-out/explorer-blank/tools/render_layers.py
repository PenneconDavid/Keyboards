"""Draw layers.png (dark background) from the LAYOUT in explorer_keymap.py.

    python render_layers.py [out.png]
"""
import importlib.util
import os
import sys

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("explorer_keymap", os.path.join(HERE, "..", "explorer_keymap.py"))
ek = importlib.util.module_from_spec(spec)
_argv, sys.argv = sys.argv, ["explorer_keymap"]
spec.loader.exec_module(ek)
sys.argv = _argv

LABEL = {"--": "","ESC": "Esc", "BSPC": "Bksp", "TAB": "Tab", "SPC": "Space", "ENT": "Enter",
         "DEL": "Del", "CAPS": "Caps", "PSCR": "PrtSc", "INS": "Ins", "HOME": "Home", "END": "End",
         "PGUP": "PgUp", "PGDN": "PgDn", "LEFT": "←", "DOWN": "↓", "UP": "↑", "RGHT": "→", "NUM": "Num\nLock",
         "MUTE": "Mute", "VOLU": "Vol+", "VOLD": "Vol−", "MNXT": "Next", "MPRV": "Prev", "MPLY": "Play",
         "BTN1": "Left\nclick", "BTN2": "Right\nclick", "LCTL": "Ctrl", "LSFT": "Shift", "LALT": "Alt",
         "LGUI": "Win", "SFT/CAPS": "Shift\n2×Caps", "FN/BSPC": "Bksp\nhold Fn", "SYM/SPC": "Space\nhold Sym",
         "S-TAB": "Shift\nTab", "A-=": "Alt+=", "TO0": "Exit", "TO3": "WoW", "TO4": "Game", "MO5": "More\nhold",
         "TP_FAST": "Speed+", "TP_SLOW": "Speed−", "TP_TCHU": "Touch+", "TP_TCHD": "Touch−",
         "WH_U": "scroll up", "WH_D": "scroll down",
         "STLK": "Steer\nlock", "STEER": "Steer\n(hold)", "DRAG": "Drag\nlock", "TP_CRNR": "R-click\ncorner"}
ACCENT = {"TO0", "TO3", "TO4", "MO5", "TP_FAST", "TP_SLOW", "TP_TCHU", "TP_TCHD", "TP_CRNR", "FN/BSPC", "SYM/SPC", "STLK", "STEER", "DRAG"}
TITLES = {0: ("Layer 0 · Base", "always on · sliding along the right edge of the trackpad scrolls"), 1: ("Layer 1 · Symbols", "hold left Space"),
          2: ("Layer 2 · Fn", "hold Bksp · while held, the trackpad scrolls"),
          3: ("Layer 3 · WoW", "Fn + T, stays on · leave: both top corners together"),
          4: ("Layer 4 · Game", "Fn + comma, stays on · leave: both top corners together"),
          5: ("Layer 5 · More", "in Game: hold the More key · only the right half changes")}

# A proposal script may set these before calling main(): a different header, keys to outline in
# yellow as {(layer, row, index 0-11)}, and note lines under the last layer.
HEADER = "Explorer Keyboard Blank · layout of 2026-12-14 · firmware of 2026-12-09"
SUBHEADER = ("dim = key from the layer underneath   ·   blank = unused   ·   "
             "trackpad: tap = click, top-right corner tap = right click, tap then slide = drag")
CHANGED = set()
FOOTER = []
CHG = "#e3b341"

BG, KEY, KEY_EDGE, TEXT, DIM, ACC_BG, ACC_TX = "#14161a", "#23272e", "#353b45", "#e8eaed", "#7d8590", "#17324d", "#7cc0ff"
KW, KH, GAP, SPLIT, PAD = 92, 62, 8, 56, 40


def font(size, bold=False):
    for name in (("segoeuib.ttf" if bold else "segoeui.ttf"), "arial.ttf"):
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            pass
    return ImageFont.load_default()


def main(out):
    f_key, f_small, f_big, f_title, f_sub = font(19), font(15), font(26), font(26, True), font(18)
    base = ek.LAYOUT[0]
    layers = sorted(ek.LAYOUT)
    block_h = 52 + 4 * (KH + GAP) + 34
    width = PAD * 2 + 12 * KW + 10 * GAP + SPLIT
    height = PAD * 2 + 70 + len(layers) * block_h + (30 * len(FOOTER) + 10 if FOOTER else 0)
    img = Image.new("RGB", (width, height), BG)
    d = ImageDraw.Draw(img)
    d.text((PAD, PAD - 8), HEADER, font=font(32, True), fill=TEXT)
    d.text((PAD, PAD + 34), SUBHEADER, font=f_sub, fill=DIM)
    y = PAD + 80
    for layer in layers:
        spec_ = ek.LAYOUT[layer]
        title, sub = TITLES.get(layer, ("Layer %d" % layer, ""))
        d.text((PAD, y), title, font=f_title, fill=TEXT)
        d.text((PAD + d.textlength(title, font=f_title) + 16, y + 8), sub, font=f_sub, fill=DIM)
        pair = ek.ENCODERS.get(layer, ("__", "__"))
        knob = "Knob: %s, press = mute" % ("scroll wheel" if "WH_U" in pair else "volume")
        d.text((width - PAD - d.textlength(knob, font=f_sub), y + 8), knob, font=f_sub, fill=DIM)
        y0 = y + 48
        for r in range(4):
            names = spec_["left"][r].split() + spec_["right"][r].split()
            for i, n in enumerate(names):
                x = PAD + i * (KW + GAP) + (SPLIT - GAP if i >= 6 else 0)
                ky = y0 + r * (KH + GAP)
                passthrough = n == "__"
                if passthrough:  # show what the layer underneath gives at this position, dimmed
                    under = ek.LAYOUT[getattr(ek, "UNDER", {}).get(layer, 0)]
                    n = (under["left"][r].split() + under["right"][r].split())[i]
                    if n == "__":
                        n = (base["left"][r].split() + base["right"][r].split())[i]
                label = LABEL.get(n, n)
                chg = (layer, r, i) in CHANGED
                if n == "--":
                    d.rounded_rectangle((x, ky, x + KW, ky + KH), 9, fill="#191c21",
                                        outline=CHG if chg else None, width=3 if chg else 1)
                    continue
                acc = n in ACCENT and not passthrough
                d.rounded_rectangle((x, ky, x + KW, ky + KH), 9,
                                    fill=ACC_BG if acc else ("#1a1d22" if passthrough else KEY),
                                    outline=CHG if chg else ("#2b5a86" if acc else ("#262b33" if passthrough else KEY_EDGE)),
                                    width=3 if chg else 1)
                colour = "#59616c" if passthrough else (ACC_TX if acc else TEXT)
                if "\n" in label or len(label) > 6:
                    f = f_small
                elif len(label) == 1 and not label.isalnum():
                    f = f_big
                else:
                    f = f_key
                if "\n" not in label:  # baseline-true placement, so _ sits low and ' sits high
                    d.text((x + KW / 2, ky + KH / 2), label, font=f, fill=colour, anchor="mm")
                    continue
                box = d.multiline_textbbox((0, 0), label, font=f, align="center", spacing=2)
                d.multiline_text((x + (KW - (box[2] - box[0])) / 2 - box[0], ky + (KH - (box[3] - box[1])) / 2 - box[1]),
                                 label, font=f, fill=colour, align="center", spacing=2)
        y += block_h
    for line in FOOTER:
        d.text((PAD, y), line, font=f_sub, fill=TEXT)
        y += 30
    img.save(out)
    print("wrote %s (%dx%d)" % (out, width, height))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "..", "layers.png"))
