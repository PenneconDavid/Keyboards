"""Draw layers.png (dark background, every layer in one image) for the wired Corne.

    python render_layers.py [out.png]

Reads keyboards/crkbd/keymaps/keebv2/keymap.c, so the picture is whatever that file compiles to.
It cannot see edits made on the board in VIA.
"""
import os
import re
import subprocess
import sys

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", "..", ".."))
KEYMAP = os.path.join(ROOT, "keyboards", "crkbd", "keymaps", "keebv2", "keymap.c")
FIRMWARE = "crkbd_rev1_keebv2_v4-6_2026-12-15.hex"

# Layer shown underneath a transparent key. More is held on top of a game layer (drawn over
# Game WASD; its left half is whichever game layer is on); everything else sits on Base.
UNDER = {"_GAME_MORE": "_GAME_WASD"}
TITLES = {
    "_BASE": ("Base", "always on"),
    "_SYM": ("Symbols", "hold left Space"),
    "_FN": ("Fn", "hold Bksp"),
    "_GAME_WASD": ("Game WASD", "Fn + WASD key, stays on"),
    "_GAME_ESDF": ("Game ESDF", "Fn + ESDF key, stays on  ·  keys send WASD"),
    "_GAME_MORE": ("More", "in a game: hold the right outer thumb  ·  only the right half changes"),
}
# One column, top to bottom (David, 2026-12-14): everyday layers first, then the game layers.
COLUMNS = [["_BASE", "_SYM", "_FN", "_GAME_WASD", "_GAME_ESDF", "_GAME_MORE", None]]  # None = the notes block

KC = {"ESC": "Esc", "BSPC": "Bksp", "TAB": "Tab", "SPC": "Space", "ENT": "Enter", "DEL": "Del",
      "CAPS": "Caps", "PSCR": "PrtSc", "INS": "Ins", "HOME": "Home", "END": "End", "PGUP": "PgUp",
      "PGDN": "PgDn", "LEFT": "←", "DOWN": "↓", "UP": "↑", "RGHT": "→", "MUTE": "Mute",
      "VOLU": "Vol+", "VOLD": "Vol−", "LCTL": "Ctrl", "LSFT": "Shift", "LALT": "Alt",
      "RALT": "RAlt", "LGUI": "Win", "SCLN": ";", "QUOT": "'", "COMM": ",", "DOT": ".",
      "SLSH": "/", "EXLM": "!", "AT": "@", "HASH": "#", "DLR": "$", "PERC": "%", "ASTR": "*",
      "GRV": "`", "LBRC": "[", "RBRC": "]", "LPRN": "(", "RPRN": ")", "BSLS": "\\", "TILD": "~",
      "LCBR": "{", "RCBR": "}", "PIPE": "|", "MINS": "-", "PLUS": "+", "EQL": "=", "UNDS": "_",
      "CIRC": "^", "AMPR": "&"}
SPECIAL = {"SFT_CAP": ("Shift\n2×Caps", "key"),
           "LT(_FN,KC_BSPC)": ("Bksp\nhold Fn", "accent"),
           "LT(_SYM,KC_SPC)": ("Space\nhold Sym", "accent"),
           "TO(_BASE)": ("Exit", "accent"), "TO(_GAME_WASD)": ("WASD", "accent"),
           "TO(_GAME_ESDF)": ("ESDF", "accent"), "MO(_GAME_MORE)": ("More\nhold", "accent"),
           "RM_TOGG": ("RGB\non/off", "key"),
           "RM_NEXT": ("RGB\neffect", "key"), "S(KC_TAB)": ("Shift\nTab", "key"),
           "A(KC_EQL)": ("Alt+=", "key"), "KC_TRNS": ("", "trans"), "KC_NO": ("", "none")}

BG, KEY, KEY_EDGE, TEXT, DIM = "#14161a", "#23272e", "#353b45", "#e8eaed", "#7d8590"
ACC_BG, ACC_EDGE, ACC_TX = "#17324d", "#2b5a86", "#7cc0ff"
KW, KH, GAP, SPLIT, PAD, COLGAP = 92, 62, 8, 56, 40, 72
HALF_W = 6 * KW + 5 * GAP
BLOCK_W = 2 * HALF_W + SPLIT
BLOCK_H = 48 + 4 * (KH + GAP) + 6 + 34


def label(code):
    code = code.replace(" ", "")
    if code in SPECIAL:
        return SPECIAL[code]
    if code.startswith("KC_"):
        name = code[3:]
        if name in KC:
            return KC[name], "key"
        if re.fullmatch(r"[A-Z0-9]|F\d\d?", name):
            return name, "key"
    print("warning: no label for %s" % code, file=sys.stderr)
    return code.replace("KC_", ""), "key"


def split_args(text):
    out, depth, cur = [], 0, ""
    for ch in text:
        depth += ch == "("
        depth -= ch == ")"
        if ch == "," and depth == 0:
            out.append(cur.strip())
            cur = ""
        else:
            cur += ch
    if cur.strip():
        out.append(cur.strip())
    return out


def parse_keymap(path):
    """Return {layer name: 42 keycodes} in LAYOUT_split_3x6_3 order."""
    text = open(path, encoding="utf-8").read()
    text = re.sub(r"/\*.*?\*/", "", text, flags=re.S)
    text = re.sub(r"//[^\n]*", "", text)
    layers = {}
    for m in re.finditer(r"\[(_\w+)\]\s*=\s*LAYOUT_split_3x6_3\(", text):
        depth, i = 1, m.end()
        while depth:
            depth += text[i] == "("
            depth -= text[i] == ")"
            i += 1
        codes = split_args(text[m.end():i - 1])
        assert len(codes) == 42, (m.group(1), len(codes))
        layers[m.group(1)] = codes
    return layers


def font(size, bold=False):
    for name in (("segoeuib.ttf" if bold else "segoeui.ttf"), "arial.ttf"):
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            pass
    return ImageFont.load_default()


F_KEY, F_SMALL, F_BIG, F_TITLE, F_SUB = font(19), font(15), font(26), font(26, True), font(18)


def resolve(layers, name, pos):
    """(text, kind) for a position; transparent keys show the layer underneath, dimmed."""
    text, kind = label(layers[name][pos])
    if kind != "trans":
        return text, kind
    under = name
    while kind == "trans" and under != "_BASE":
        under = UNDER.get(under, "_BASE")
        text, kind = label(layers[under][pos])
    return text, ("none" if kind in ("none", "trans") else "dim")


def draw_key(d, x, y, w, h, text, kind):
    if kind == "none":
        d.rounded_rectangle((x, y, x + w, y + h), 9, fill="#191c21")
        return
    fill = {"accent": ACC_BG, "dim": "#1a1d22"}.get(kind, KEY)
    edge = {"accent": ACC_EDGE, "dim": "#262b33"}.get(kind, KEY_EDGE)
    colour = {"accent": ACC_TX, "dim": "#59616c"}.get(kind, TEXT)
    d.rounded_rectangle((x, y, x + w, y + h), 9, fill=fill, outline=edge)
    if "\n" in text or len(text) > 6:
        f = F_SMALL
    elif len(text) == 1 and not text.isalnum():
        f = F_BIG
    else:
        f = F_KEY
    if "\n" not in text:  # baseline-true placement, so _ sits low and ' sits high
        d.text((x + w / 2, y + h / 2), text, font=f, fill=colour, anchor="mm")
        return
    box = d.multiline_textbbox((0, 0), text, font=f, align="center", spacing=2)
    d.multiline_text((x + (w - (box[2] - box[0])) / 2 - box[0], y + (h - (box[3] - box[1])) / 2 - box[1]),
                     text, font=f, fill=colour, align="center", spacing=2)


def draw_layer(d, layers, name, index, x0, y):
    title, sub = TITLES[name]
    title = "Layer %d · %s" % (index, title)
    d.text((x0, y), title, font=F_TITLE, fill=TEXT)
    d.text((x0 + d.textlength(title, font=F_TITLE) + 16, y + 8), sub, font=F_SUB, fill=DIM)
    y0 = y + 48
    for r in range(3):
        for c in range(12):
            x = x0 + c * (KW + GAP) + (SPLIT - GAP if c >= 6 else 0)
            draw_key(d, x, y0 + r * (KH + GAP), KW, KH, *resolve(layers, name, r * 12 + c))
    ty = y0 + 3 * (KH + GAP) + 6
    for t in range(6):  # thumbs: three under the inner columns of each half
        c = (3 + t) if t < 3 else (6 + t - 3)
        x = x0 + c * (KW + GAP) + (SPLIT - GAP if c >= 6 else 0)
        draw_key(d, x, ty, KW, KH, *resolve(layers, name, 36 + t))


def source_rev():
    try:
        return subprocess.run(["git", "-C", ROOT, "log", "-1", "--format=%h %cs", "--", KEYMAP],
                              capture_output=True, text=True, check=True).stdout.strip()
    except Exception:
        return ""


def main(out):
    layers = parse_keymap(KEYMAP)
    order = list(layers)  # file order = layer numbers (enum custom_layers)
    rows = max(len(col) for col in COLUMNS)
    width = PAD * 2 + len(COLUMNS) * BLOCK_W + (len(COLUMNS) - 1) * COLGAP
    height = PAD + 96 + rows * BLOCK_H + PAD - 34
    img = Image.new("RGB", (width, height), BG)
    d = ImageDraw.Draw(img)
    d.text((PAD, PAD - 8), "Wired Corne (Keebmaker, 42 keys) · keymap keebv2, 6 layers", font=font(32, True), fill=TEXT)
    d.text((PAD, PAD + 34), "dim = key from the layer underneath   ·   blank = no action   ·   blue = layer keys",
           font=F_SUB, fill=DIM)
    for ci, col in enumerate(COLUMNS):
        x0 = PAD + ci * (BLOCK_W + COLGAP)
        for ri, name in enumerate(col):
            y = PAD + 96 + ri * BLOCK_H
            if name:
                draw_layer(d, layers, name, order.index(name), x0, y)
                continue
            notes = [
                ("How the layers connect", TEXT, F_TITLE),
                ("Hold Bksp = Fn.   Hold left Space = Symbols.", TEXT, F_SUB),
                ("Start a game: Fn + WASD / ESDF (right bottom row).   In a game: hold the right outer thumb = More.", TEXT, F_SUB),
                ("Leave a game: inner right thumb (Exit), or both top outer corner keys together.", TEXT, F_SUB),
                ("Volume and mute are on Fn (this board has no knob or stick).", TEXT, F_SUB),
                ("", TEXT, F_SUB),
                ("Firmware: " + FIRMWARE, DIM, F_SUB),
                ("Source: keyboards/crkbd/keymaps/keebv2/keymap.c  (" + source_rev() + ")", DIM, F_SUB),
                ("Edits made on the board in VIA override the firmware and are not shown here.", DIM, F_SUB),
            ]
            ny = y
            for text, colour, f in notes:
                d.text((x0, ny), text, font=f, fill=colour)
                ny += 44 if f is F_TITLE else 30
    img.save(out)
    print("wrote %s (%dx%d), %d layers" % (out, width, height, len(layers)))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "..", "layers.png"))
