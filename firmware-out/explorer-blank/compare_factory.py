"""Compare the keyboard's live Vial definition and the pre-change keymap backup against the
source tree at commit 389bacfa (the build believed to match the shipped firmware)."""
import json, lzma, os, re, struct, sys
os.add_dll_directory(r"C:\Program Files\QMK_MSYS\mingw64\bin")
import hid

TREE = sys.argv[1]
BACKUP = sys.argv[2]
KB = os.path.join(TREE, "keyboards", "explorerkb", "blank")

# --- 1. Vial definition served by the keyboard vs vial.json in the tree
raw = [d for d in hid.enumerate(0xFEED, 0x0000) if d.get("usage_page") == 0xFF60]
if raw:
    dev = hid.Device(path=raw[0]["path"])
    def x(*p):
        dev.write(b"\x00" + bytes(p) + bytes(32 - len(p)))
        return bytes(dev.read(32, 1500))
    size = struct.unpack("<I", x(0xFE, 0x01)[0:4])[0]
    blob, blk = b"", 0
    while len(blob) < size:
        blob += x(0xFE, 0x02, blk & 0xFF, blk >> 8, 0, 0); blk += 1
    live = json.loads(lzma.decompress(blob[:size]))
    tree = json.load(open(os.path.join(KB, "keymaps", "vial", "vial.json"), encoding="utf-8"))
    print("Vial definition: keyboard == source tree vial.json ->", live == tree,
          "(compressed size on keyboard %d bytes)" % size)
    r = x(0xFE, 0x00); print("Vial UID on keyboard:", r[4:12].hex())
    dev.close()
else:
    print("Vial definition: keyboard not connected, skipped")

# --- 2. factory default keymap in the tree vs the backup taken before any change
# keyboard.json is hjson (trailing commas), so pull the matrix positions out with a regex
order = [(int(r), int(c)) for r, c in re.findall(r'"matrix"\s*:\s*\[\s*(\d+)\s*,\s*(\d+)\s*\]',
         open(os.path.join(KB, "mcu", "rp2040", "keyboard.json"), encoding="utf-8").read())]
src = open(os.path.join(KB, "keymaps", "vial", "keymap.c"), encoding="utf-8").read()
ns = {"XXXXXXX": 0, "KC_TRNS": 1, "_______": 1, "NK_TOGG": 0x7013, "MOD_LALT": 0x04}
basic = {"ENT": 0x28, "ESC": 0x29, "BSPC": 0x2A, "TAB": 0x2B, "SPC": 0x2C, "MINS": 0x2D, "EQL": 0x2E, "LBRC": 0x2F,
         "RBRC": 0x30, "BSLS": 0x31, "SCLN": 0x33, "QUOT": 0x34, "GRV": 0x35, "COMM": 0x36, "DOT": 0x37, "SLSH": 0x38,
         "CAPS": 0x39, "PSCR": 0x46, "SCRL": 0x47, "PAUS": 0x48, "INS": 0x49, "HOME": 0x4A, "PGUP": 0x4B, "DEL": 0x4C,
         "END": 0x4D, "PGDN": 0x4E, "RGHT": 0x4F, "LEFT": 0x50, "DOWN": 0x51, "UP": 0x52, "PSLS": 0x54, "PAST": 0x55,
         "LCTL": 0xE0, "LSFT": 0xE1, "LALT": 0xE2, "LGUI": 0xE3, "RSFT": 0xE5}
for k, v in basic.items(): ns["KC_" + k] = v
for i in range(26): ns["KC_" + chr(65 + i)] = 4 + i
for i in range(1, 10): ns["KC_%d" % i] = 0x1D + i
ns["KC_0"] = 0x27
for i in range(1, 13): ns["KC_F%d" % i] = 0x39 + i
S = lambda k: 0x0200 | k
ns.update({"KC_TILD": S(0x35), "KC_EXLM": S(0x1E), "KC_AT": S(0x1F), "KC_HASH": S(0x20), "KC_DLR": S(0x21),
           "KC_PERC": S(0x22), "KC_CIRC": S(0x23), "KC_AMPR": S(0x24), "KC_ASTR": S(0x25), "KC_LPRN": S(0x26),
           "KC_RPRN": S(0x27), "KC_UNDS": S(0x2D), "KC_PLUS": S(0x2E),
           "LALT": lambda k: 0x0400 | k, "MO": lambda n: 0x5220 | n, "TO": lambda n: 0x5200 | n,
           "OSM": lambda m: 0x52A0 | m})
exp = {}
for m in re.finditer(r"\[(\d)\]\s*=\s*LAYOUT\((.*?)\n\s*\)", src, re.S):
    layer = int(m.group(1))
    vals = eval("[" + m.group(2) + "]", {"__builtins__": {}}, ns)
    assert len(vals) == len(order), (layer, len(vals), len(order))
    for pos, v in zip(order, vals): exp[(layer,) + pos] = v
bk = json.load(open(BACKUP))["keymap"]
diff = [(p, exp[p], bk[p[0]][p[1]][p[2]]) for p in sorted(exp) if bk[p[0]][p[1]][p[2]] != exp[p]]
print("Factory keymap: %d positions defined in source, %d differ from the pre-change backup" % (len(exp), len(diff)))
for p, e, b in diff: print("   layer %d row %d col %d: source %04X, keyboard had %04X" % (p + (e, b)))
