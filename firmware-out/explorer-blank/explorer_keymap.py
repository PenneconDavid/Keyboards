"""Explorer Keyboard Blank (DreaM117er, Vial) keymap tool.

    python explorer_keymap.py backup <file.json>   save keymap, encoders, tap dances, layout options
    python explorer_keymap.py apply                write the 2026-12-15 layout (Base/Symbols/Fn/WoW/Game/More)
    python explorer_keymap.py verify               compare the keyboard against the layout below
    python explorer_keymap.py restore <file.json>  write a backup back to the keyboard

Plug USB into the trackpad (right) half: the keymap lives in that half's storage.
Layout mirrors the Eyelash Corne keymap v4.1 (ZmkConfig/config/eyelash_corne.keymap).
Needs the 2026-12-06 firmware (explorer_tap-drag-steer_2026-12-07.uf2, keymap `dave` in
Hardware/vial-qmk-explorer): on older firmware the Steer lock and Drag lock keys do nothing.
Cross-keyboard rules this layout follows: Keyboards/LAYOUT-PREFERENCES.md. The four-layer version of this tool is fallback/explorer_keymap_4layer_2026-11-24.py.
"""
import json
import os
import struct
import sys
import time

os.add_dll_directory(r"C:\Program Files\QMK_MSYS\mingw64\bin")
import hid  # noqa: E402

VID, PID = 0xFEED, 0x0000
ROWS, COLS, LAYERS = 10, 7, 6
LAYOUT_OPTIONS = 0x20  # Vial layout option: left encoder with switch (as shipped)
KNOB = 0  # encoder index of the left-half knob

# ---- keycodes (QMK keycodes v6, checked against DreaM117er/vial-qmk quantum/keycodes.h) ----
K = {"--": 0x0000, "__": 0x0001,
     "ENT": 0x28, "ESC": 0x29, "BSPC": 0x2A, "TAB": 0x2B, "SPC": 0x2C, "-": 0x2D, "=": 0x2E,
     "[": 0x2F, "]": 0x30, "\\": 0x31, ";": 0x33, "'": 0x34, "`": 0x35, ",": 0x36, ".": 0x37,
     "/": 0x38, "CAPS": 0x39, "PSCR": 0x46, "INS": 0x49, "HOME": 0x4A, "PGUP": 0x4B, "DEL": 0x4C,
     "END": 0x4D, "PGDN": 0x4E, "RGHT": 0x4F, "LEFT": 0x50, "DOWN": 0x51, "UP": 0x52, "NUM": 0x53,
     "MUTE": 0xA8, "VOLU": 0xA9, "VOLD": 0xAA, "MNXT": 0xAB, "MPRV": 0xAC, "MPLY": 0xAE,
     "BTN1": 0xD1, "BTN2": 0xD2, "WH_U": 0xD9, "WH_D": 0xDA,
     "LCTL": 0xE0, "LSFT": 0xE1, "LALT": 0xE2, "LGUI": 0xE3}
for i in range(26):
    K[chr(ord("A") + i)] = 0x04 + i
for i in range(1, 10):
    K[str(i)] = 0x1D + i
K["0"] = 0x27
for i in range(1, 13):
    K["F%d" % i] = 0x39 + i


def S(name):  # shifted
    return 0x0200 | K[name]


K.update({"~": S("`"), "!": S("1"), "@": S("2"), "#": S("3"), "$": S("4"), "%": S("5"),
          "^": S("6"), "&": S("7"), "*": S("8"), "(": S("9"), ")": S("0"), "_": S("-"),
          "+": S("="), "{": S("["), "}": S("]"), "|": S("\\"), ":": S(";"), "S-TAB": S("TAB"),
          "A-=": 0x0400 | K["="],
          "FN/BSPC": 0x4000 | (2 << 8) | K["BSPC"],   # LT(2, Backspace)
          "SYM/SPC": 0x4000 | (1 << 8) | K["SPC"],    # LT(1, Space)
          "SFT/CAPS": 0x5700,                          # TD(0): Shift, double tap = Caps Lock
          "TO0": 0x5200, "TO3": 0x5203, "TO4": 0x5204,
          "MO5": 0x5225,                               # MO(5): More, held in the Game layer
          # custom keycodes of keymap `dave` (QK_KB_0 = 0x7E00): trackpad tuning, Steer lock, Drag lock
          "TP_FAST": 0x7E00, "TP_SLOW": 0x7E01, "TP_SNIPE": 0x7E02, "TP_TAPT": 0x7E03,
          "TP_TCHU": 0x7E04, "TP_TCHD": 0x7E05, "STLK": 0x7E06, "DRAG": 0x7E07,
          "TP_CRNR": 0x7E08,  # moves the trackpad's right-click corner (firmware of 2026-12-09 on)
          "STEER": K["BTN2"]})  # Steer is Right click held; named apart only for the picture
NAME = {v: k for k, v in K.items() if k != "STEER"}

# ---- layout, written as you see it. Right-half rows read left to right (inner column first). ----
# Each layer: 4 left rows, 4 right rows, knob click.
LAYOUT = {
    0: dict(  # Base
        left=["ESC      Q    W    E    R       T",
              "SFT/CAPS A    S    D    F       G",
              "LCTL     Z    X    C    V       B",
              "BTN2     BTN1 LALT LGUI FN/BSPC SYM/SPC"],
        right=["Y   U   I    O    P  BSPC",
               "H   J   K    L    ;  '",
               "N   M   ,    .    /  TAB",
               "SPC ENT LEFT DOWN UP RGHT"],
        knob_click="MUTE"),
    1: dict(  # Symbols + numpad (hold left Space)
        left=["~    !  @  #  $  %",
              "`    [  ]  (  )  \\",
              "LCTL {  }  ^  &  |",
              "__   __ __ __ __ __"],
        right=["7   8   9     /  *  DEL",
               "4   5   6     -  +  =",
               "1   2   3     0  .  _",
               "TAB ENT S-TAB ,  :  BSPC"],
        knob_click="__"),
    2: dict(  # Fn + navigation (hold Backspace; while held the trackpad scrolls)
        left=["F1   F2   F3   F4   F5   TO3",              # WoW on Fn + T, as on the HPD
              "F7   F8   F9   F10  F11  F12",
              "MPRV MPLY MNXT MUTE VOLD VOLU",
              "__   DRAG __   __   __   __"],              # Drag lock on the Left click key
        right=["HOME PGDN PGUP  END  PSCR BSPC",
               "LEFT DOWN UP    RGHT DEL  CAPS",
               "INS  A-=  TO4   F6      TP_TCHD TP_TCHU",   # Game, F6, touch sensitivity -/+
               "TAB  __   S-TAB TP_SLOW TP_FAST TP_CRNR"],  # pointer speed -/+ on Down/Up, right-click corner
        knob_click="__"),
    3: dict(  # WoW (Fn + T; both top corners together = back to Base)
        left=["ESC  1  2  3  4    5",
              "TAB  Q  W  E  R    T",
              "LSFT A  S  D  F    G",
              "LCTL Z  X  STLK STEER SPC"],               # Steer lock, Steer (hold), Space as on the HPD
        right=["__  __  __ __ __  __",
               "__  __  __ __ __  __",
               "`   __  __ __ __  __",                      # ` = David's auto-run key in WoW (2026-12-09)
               "C   ENT B  V  NUM PSCR"],
        knob_click="__"),
    4: dict(  # Game (Fn + comma; both top corners together = back to Base). Called ARC until
        # 2026-12-14. Left half = the Cornes' Game WASD layer, plus Alt on the outer bottom key.
        # Right half = the Cornes' game right half: letters on their Base keys, T on H, 1-5 below.
        left=["ESC  Q  W  E  M  H",
              "LSFT A  S  D  F  G",
              "LCTL Z  X  C  V  B",
              "LALT -- -- R  TAB SPC"],
        right=["Y   U   I   O  P  ESC",
               "T   J   K   L  `  =",
               "N   1   2   3  4  5",
               "--  ENT MO5 -- -- --"],                     # More (hold) on the third key, as on the Cornes
        knob_click="__"),
    5: dict(  # More (in Game, hold the third key of the right bottom row). Only the right half changes.
        left=["__ __ __ __ __ __",
              "__ __ __ __ __ __",
              "__ __ __ __ __ __",
              "__ __ __ __ __ __"],
        right=["F1  F2  F3  F4  F5  F6",
               "F7  F8  F9  F10 F11 F12",                   # F12 = Steam screenshot
               "-   6   7   8   9   0",
               "__  __  __  __  __  __"],
        knob_click="__"),
}  # every layer is written (layer 5 was an empty spare until 2026-12-14)
# In the picture a transparent key shows this layer instead of Base.
UNDER = {5: 4}
# Knob rotation per layer as (counter-clockwise slot, clockwise slot). Layer 0 is as the board
# shipped (volume, with Volume Up in the ccw slot). Scroll Down shares that slot, so turning the knob the
# way that raises volume scrolls down. Swap the pair to reverse the scroll direction.
ENCODERS = {0: ("VOLU", "VOLD"), 1: ("WH_D", "WH_U"), 2: ("WH_D", "WH_U"),
            3: ("WH_D", "WH_U"), 4: ("VOLU", "VOLD"), 5: ("VOLU", "VOLD")}
TAP_DANCE = {0: dict(on_tap="LSFT", on_hold="LSFT", on_double_tap="CAPS", on_tap_hold="LSFT", term=200)}


def target():
    """-> {(layer, row, col): keycode} for every physical key."""
    t = {}
    for layer, d in LAYOUT.items():
        for r, line in enumerate(d["left"]):
            names = line.split()
            assert len(names) == 6, (layer, "left", r, names)
            for c, n in enumerate(names):
                t[(layer, 1 + r, c)] = K[n]
        for r, line in enumerate(d["right"]):
            names = line.split()
            assert len(names) == 6, (layer, "right", r, names)
            for i, n in enumerate(names):
                t[(layer, 6 + r, 5 - i)] = K[n]
        t[(layer, 4, 6)] = K[d["knob_click"]]
    return t


class Kb:
    def __init__(self):
        raw = [d for d in hid.enumerate(VID, PID) if d.get("usage_page") == 0xFF60]
        if not raw:
            sys.exit("Keyboard not found. Plug USB into the trackpad half and close Vial.")
        self.dev = hid.Device(path=raw[0]["path"])

    def x(self, *p):
        self.dev.write(b"\x00" + bytes(p) + bytes(32 - len(p)))
        r = self.dev.read(32, 1500)
        if not r:
            raise TimeoutError("no reply to %s" % bytes(p[:4]).hex())
        return bytes(r)

    def keymap(self):
        total = LAYERS * ROWS * COLS * 2
        buf = b""
        while len(buf) < total:
            n = min(28, total - len(buf))
            buf += self.x(0x12, len(buf) >> 8, len(buf) & 0xFF, n)[4:4 + n]
        kcs = struct.unpack(">%dH" % (total // 2), buf)
        return {(l, r, c): kcs[(l * ROWS + r) * COLS + c]
                for l in range(LAYERS) for r in range(ROWS) for c in range(COLS)}

    def set_key(self, l, r, c, kc):
        self.x(0x05, l, r, c, kc >> 8, kc & 0xFF)

    def encoder(self, layer, idx):
        r = self.x(0xFE, 0x03, layer, idx)
        return struct.unpack(">HH", r[0:4])  # (ccw, cw)

    def set_encoder(self, layer, idx, clockwise, kc):
        self.x(0xFE, 0x04, layer, idx, clockwise, kc >> 8, kc & 0xFF)

    def tap_dance(self, idx):
        r = self.x(0xFE, 0x0D, 0x01, idx)
        return struct.unpack("<5H", r[1:11])

    def set_tap_dance(self, idx, vals):
        r = self.x(0xFE, 0x0D, 0x02, idx, *struct.pack("<5H", *vals))
        return r[0]

    def layout_options(self):
        return struct.unpack(">I", self.x(0x02, 0x02)[2:6])[0]

    def set_layout_options(self, v):
        self.x(0x03, 0x02, *struct.pack(">I", v))

    def layer_count(self):
        return self.x(0x11)[1]


def need_layers(kb):
    n = kb.layer_count()
    if n != LAYERS:
        sys.exit("This firmware has %d layers, the layout needs %d. Flash the six-layer firmware first "
                 "(or use explorer_keymap_4layer_2026-11-24.py)." % (n, LAYERS))


def show(km, layer):
    def n(kc):
        return NAME.get(kc, "%04X" % kc)
    for r in range(4):
        left = " ".join("%-8s" % n(km[(layer, 1 + r, c)]) for c in range(6))
        right = " ".join("%-6s" % n(km[(layer, 6 + r, 5 - i)]) for i in range(6))
        print("   " + left + " || " + right)


def cmd_backup(path):
    kb = Kb()
    need_layers(kb)
    km = kb.keymap()
    data = {"taken": time.strftime("%Y-%m-%d %H:%M:%S"),
            "layout_options": kb.layout_options(),
            "keymap": [[[km[(l, r, c)] for c in range(COLS)] for r in range(ROWS)] for l in range(LAYERS)],
            "encoders": [[list(kb.encoder(l, i)) for i in range(2)] for l in range(LAYERS)],
            "tap_dance": [list(kb.tap_dance(i)) for i in range(32)]}
    with open(path, "w") as f:
        json.dump(data, f)
    used = sum(1 for v in km.values() if v not in (0, 1))
    print("Backup written: %s (%d assigned positions, %d tap dances in use)"
          % (path, used, sum(1 for t in data["tap_dance"] if any(t[:4]))))


def cmd_apply():
    kb = Kb()
    need_layers(kb)
    d0 = TAP_DANCE[0]
    want0 = (K[d0["on_tap"]], K[d0["on_hold"]], K[d0["on_double_tap"]], K[d0["on_tap_hold"]], d0["term"])
    td0 = kb.tap_dance(0)
    if any(td0[:4]) and td0 != want0:
        sys.exit("Tap dance slot 0 is already in use (%s); not overwriting." % (td0,))
    if kb.layout_options() != LAYOUT_OPTIONS:
        kb.set_layout_options(LAYOUT_OPTIONS)
    km = kb.keymap()
    t = target()
    changed = 0
    for pos, kc in sorted(t.items()):
        if km[pos] != kc:
            kb.set_key(*pos, kc)
            changed += 1
    for layer, (ccw, cw) in ENCODERS.items():
        kb.set_encoder(layer, KNOB, 0, K[ccw])
        kb.set_encoder(layer, KNOB, 1, K[cw])
    for idx, d in TAP_DANCE.items():
        st = kb.set_tap_dance(idx, (K[d["on_tap"]], K[d["on_hold"]], K[d["on_double_tap"]],
                                    K[d["on_tap_hold"]], d["term"]))
        if st != 0:
            sys.exit("tap dance %d write failed (status %d)" % (idx, st))
    print("Wrote %d key changes, %d knob layers, %d tap dance." % (changed, len(ENCODERS), len(TAP_DANCE)))
    return cmd_verify(kb)


def cmd_verify(kb=None):
    kb = kb or Kb()
    need_layers(kb)
    km = kb.keymap()
    t = target()
    bad = [(p, km[p], kc) for p, kc in sorted(t.items()) if km[p] != kc]
    for layer in range(LAYERS):
        print("Layer %d" % layer)
        show(km, layer)
        ccw, cw = kb.encoder(layer, KNOB)
        print("   knob: ccw=%s cw=%s click=%s" % (NAME.get(ccw, hex(ccw)), NAME.get(cw, hex(cw)),
                                                  NAME.get(km[(layer, 4, 6)], hex(km[(layer, 4, 6)]))))
    enc_bad = [(l, kb.encoder(l, KNOB)) for l, (a, b) in ENCODERS.items()
               if kb.encoder(l, KNOB) != (K[a], K[b])]
    td_bad = [i for i, d in TAP_DANCE.items()
              if kb.tap_dance(i) != (K[d["on_tap"]], K[d["on_hold"]], K[d["on_double_tap"]],
                                     K[d["on_tap_hold"]], d["term"])]
    print("Tap dance 0: %s" % (kb.tap_dance(0),))
    lo = kb.layout_options()
    print("VERIFY: %d/%d keys match, knob mismatches %d, tap dance mismatches %d, layout options %#x (%s)"
          % (len(t) - len(bad), len(t), len(enc_bad), len(td_bad), lo, "ok" if lo == LAYOUT_OPTIONS else "WRONG"))
    for p, got, want in bad:
        print("   MISMATCH layer %d row %d col %d: has %04X, want %04X" % (p + (got, want)))
    return 0 if not (bad or enc_bad or td_bad or lo != LAYOUT_OPTIONS) else 1


def cmd_restore(path):
    kb = Kb()
    with open(path) as f:
        data = json.load(f)
    need_layers(kb)
    km = kb.keymap()
    n = 0
    for l in range(min(LAYERS, len(data["keymap"]))):  # a four-layer backup restores layers 0-3
        for r in range(ROWS):
            for c in range(COLS):
                kc = data["keymap"][l][r][c]
                if km[(l, r, c)] != kc:
                    kb.set_key(l, r, c, kc)
                    n += 1
        for i in range(2):
            ccw, cw = data["encoders"][l][i]
            kb.set_encoder(l, i, 0, ccw)
            kb.set_encoder(l, i, 1, cw)
    for i, td in enumerate(data["tap_dance"]):
        if tuple(td) != kb.tap_dance(i):
            kb.set_tap_dance(i, td)
    if "layout_options" in data:
        kb.set_layout_options(data["layout_options"])
    print("Restored %d keys, encoders and tap dances from %s" % (n, path))


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["backup"] and len(a) == 2:
        cmd_backup(a[1])
    elif a == ["apply"]:
        sys.exit(cmd_apply())
    elif a == ["verify"]:
        sys.exit(cmd_verify())
    elif a[:1] == ["restore"] and len(a) == 2:
        cmd_restore(a[1])
    else:
        sys.exit(__doc__)
