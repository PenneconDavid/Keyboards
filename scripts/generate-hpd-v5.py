"""Generate the HPD v2 pc_tv_v5 keymap and its Vial import.

v5 = v4 (WoW layer, safer pointer keys) with the left thumb keys moved one place outward, Left
click on the inner left thumb, Win on the right-hand bottom key of Base, and the knob as a
mouse wheel on every layer in use except Base and FN.

No device access. The v4 generator (generate-hpd-v4.py, in git at tag before-cleanup-2026-12-06)
reproduces the v4 firmware flashed on 2026-12-04. This one reads the mapping David approved later that
day ("Build as drawn").
"""
import argparse
import copy
import hashlib
import json
import re
import shutil
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PIN = '98bf33054c73619b590505853d8d8f3e0557f41e'
NAME = 'pc_tv_v5'
BUILD_DATE = '2026-12-04'
parser = argparse.ArgumentParser()
parser.add_argument('--upstream', type=Path, default=ROOT/'.build/hpd-v2/vial-qmk')
args = parser.parse_args()
upstream = args.upstream.resolve()
revision = subprocess.check_output(['git', '-C', str(upstream), 'rev-parse', 'HEAD'], text=True).strip()
if revision != PIN:
    raise SystemExit(f'Expected upstream {PIN}; got {revision}')

source = ROOT/'firmware-out/hpd-v2/tools/review/proposal-v5/mapping-proposal.json'
approved = json.loads(source.read_text(encoding='utf-8'))
original = json.loads((ROOT/'firmware-out/hpd-v2/tools/hpd_v2_gaming.vil').read_text(encoding='utf-8'))
keydir = ROOT/'keyboards/ergohaven/hpd/keymaps'/NAME
out = ROOT/'firmware-out/hpd-v2'
keydir.mkdir(parents=True, exist_ok=True)
out.mkdir(parents=True, exist_ok=True)

WOW, FN = 3, 7
# Vial slot -> (C name, Vial key label, Vial tooltip). 53..56 are Ergohaven's EH_RSRV4..7.
CUSTOM = {
    53: ('HPD_STEER_LOCK', 'Steer\\nlock', 'Tap: hold the right mouse button until tapped again'),
    54: ('HPD_PTR_RESET', 'Reset\\npointer', 'Release all mouse buttons and return the trackball to normal mode'),
    55: ('HPD_DPI_DOWN', 'Ball\\nslower', 'Trackball speed down one step (saved)'),
    56: ('HPD_DPI_UP', 'Ball\\nfaster', 'Trackball speed up one step (saved)'),
}

vial_aliases = {
    'KC_PSLASH': 'KC_KP_SLASH', 'KC_PASTERISK': 'KC_KP_ASTERISK',
    'KC_PPLUS': 'KC_KP_PLUS', 'KC_PMINS': 'KC_KP_MINUS',
}
c_aliases = {
    'KC_ESCAPE': 'KC_ESC', 'KC_BSPACE': 'KC_BSPC', 'KC_LSHIFT': 'KC_LSFT',
    'KC_RSHIFT': 'KC_RSFT', 'KC_LCTRL': 'KC_LCTL', 'KC_RCTRL': 'KC_RCTL',
    'KC_ENTER': 'KC_ENT', 'KC_DELETE': 'KC_DEL', 'KC_GRAVE': 'KC_GRV',
    'KC_BSLASH': 'KC_BSLS', 'KC_QUOTE': 'KC_QUOT', 'KC_SCOLON': 'KC_SCLN',
    'KC_SLASH': 'KC_SLSH', 'KC_COMMA': 'KC_COMM', 'KC_LBRACKET': 'KC_LBRC',
    'KC_RBRACKET': 'KC_RBRC', 'KC_PSCREEN': 'KC_PSCR', 'KC_PGDOWN': 'KC_PGDN',
    'KC_INSERT': 'KC_INS', 'KC_MINUS': 'KC_MINS', 'KC_EQUAL': 'KC_EQL',
    'KC_CAPSLOCK': 'KC_CAPS', 'KC_NUMLOCK': 'KC_NUM',
    'KC_KP_SLASH': 'KC_PSLS', 'KC_KP_ASTERISK': 'KC_PAST',
    'KC_KP_PLUS': 'KC_PPLS', 'KC_KP_MINUS': 'KC_PMNS',
    'USER59': 'EH_SCR',
}
c_aliases.update({f'USER{slot}': cname for slot, (cname, _, _) in CUSTOM.items()})
def substitute(code, aliases):
    return re.sub(r'\b[A-Z][A-Z0-9_]*\b', lambda m: aliases.get(m[0], m[0]), code)

mask = original['layout'][0]
layers = [[[('KC_TRNS' if mask[r][c] != -1 else -1) for c in range(7)] for r in range(12)] for _ in range(16)]
for layer in approved['layers']:
    layers[layer['index']] = copy.deepcopy(layer['matrix'])
for layer in layers:
    for row in layer:
        for c, code in enumerate(row):
            if code != -1: row[c] = substitute(code, vial_aliases)

def resolve(stack, r, c):
    for l in sorted(set(stack) | {0}, reverse=True):
        if layers[l][r][c] != 'KC_TRNS': return layers[l][r][c]
    return 'KC_NO'

ARROWS = ['KC_LEFT', 'KC_DOWN', 'KC_UP', 'KC_RIGHT']
for l in [0, 1, 2, WOW, 5, 6, FN]:
    assert resolve([l], 4, 2) == 'MO(7)'
    assert resolve([l], 10, 2) == 'KC_BTN2'
# Right-hand bottom key: Win on Base (so also with SYM or FN held over Base), Left click on NUM
# and on the game layers, with or without FN held.
assert [resolve([l], 10, 3) for l in [0, 2, FN]] == ['KC_LGUI'] * 3
assert [resolve([l], 10, 3) for l in [1, WOW, 5, 6]] == ['KC_BTN1'] * 4
assert [resolve([game, FN], 10, 3) for game in [WOW, 5, 6]] == ['KC_BTN1'] * 3
# Left thumb arc, outer > inner, is (4,4) (4,5) (4,0) (4,1). Inner key = Left click on Base, the
# held layers and WoW; the key that holds NUM stays transparent on NUM.
assert [layers[0][4][c] for c in [4, 5, 0, 1]] == ['KC_LALT', 'MO(1)', 'KC_SPACE', 'KC_BTN1']
assert [layers[WOW][4][c] for c in [4, 5, 0, 1]] == ['USER53', 'KC_BTN2', 'KC_SPACE', 'KC_BTN1']
assert [resolve([l], 4, 1) for l in [0, 1, 2, FN, WOW]] == ['KC_BTN1'] * 5
assert [resolve([l], 4, 1) for l in [5, 6]] == ['KC_SPACE'] * 2
assert layers[1][4][5] == 'KC_TRNS' and resolve([1], 4, 5) == 'MO(1)'
for l in [0, 1, 2, WOW, 5, 6]:
    assert [resolve([l], 10, c) for c in [1, 0, 5, 4]] == ARROWS
assert [resolve([FN], 10, c) for c in [1, 0, 5, 4]] == ['KC_LEFT', 'USER55', 'USER56', 'KC_RIGHT']
assert layers[5][4][3] == layers[6][3][0] == layers[WOW][4][3] == 'KC_M'
assert [layers[6][r][c] for r, c in [(1, 3), (2, 2), (2, 3), (2, 4)]] == ['KC_W', 'KC_A', 'KC_S', 'KC_D']
# Game selectors and exits work from every game layer.
for game in [WOW, 5, 6]:
    assert [resolve([game, FN], 1, c) for c in [2, 3, 5]] == ['TO(5)', 'TO(6)', f'TO({WOW})']
    assert resolve([game, FN], 3, 5) == 'TO(0)'
    assert resolve([game, FN], 4, 0) == 'USER54'
assert resolve([FN], 4, 0) == 'USER54' and layers[FN][4][1] == 'KC_TRNS'
# WoW = WASD with the left thumb arc replaced.
wow_diff = {(r, c): layers[WOW][r][c] for r in range(12) for c in range(7) if layers[WOW][r][c] != layers[5][r][c]}
assert wow_diff == {(4, 4): 'USER53', (4, 5): 'KC_BTN2', (4, 0): 'KC_SPACE', (4, 1): 'KC_BTN1'}, wow_diff
# Pointer modes: Scroll once, on FN + ' ; nothing beside the FN click keys; no Sniper anywhere.
flat = [(l, r, c, layers[l][r][c]) for l in range(16) for r in range(12) for c in range(7)]
assert [(l, r, c) for l, r, c, code in flat if code == 'USER59'] == [(FN, 8, 0)]
assert not [1 for _, _, _, code in flat if code in ('USER58', 'USER60', 'USER61', 'USER62', 'USER63')]
assert [layers[FN][8][c] for c in [5, 4, 3, 2, 1]] == ['KC_NO', 'KC_BTN1', 'KC_BTN2', 'KC_BTN3', 'KC_NO']

bundle = copy.deepcopy(original)
bundle['layout'] = layers
# Knob, [counter-clockwise, clockwise] per layer: volume on Base and FN (and the unused layers),
# mouse wheel on NUM, SYM and the three game layers.
VOLUME, WHEEL = ['KC_VOLD', 'KC_VOLU'], ['KC_WH_U', 'KC_WH_D']
encoders = [list(VOLUME) for _ in range(16)]
for layer in approved['layers']:
    assert len(layer['encoder']) == 1 and len(layer['encoder'][0]) == 2
    encoders[layer['index']] = list(layer['encoder'][0])
assert [l for l in range(16) if encoders[l] == WHEEL] == [1, 2, WOW, 5, 6]
assert all(encoders[l] == VOLUME for l in range(16) if l not in (1, 2, WOW, 5, 6))
assert [layers[l][5][6] for l in [0, FN]] == ['KC_MUTE', 'KC_MPLY']
bundle['encoder_layout'] = [[list(e)] for e in encoders]
vil = out/'hpd_v2_pc_tv_v5.vil'
vil.write_text(json.dumps(bundle, indent=2) + '\n', encoding='utf-8')

VENDOR_DPI = 400
DEFAULT_DPI = 1600
DPI_STEP, DPI_MIN, DPI_MAX = 200, 200, 3200
assert DEFAULT_DPI in range(DPI_MIN, DPI_MAX + 1, DPI_STEP) and DEFAULT_DPI != VENDOR_DPI

parts = ['// Generated from the mapping David approved on 2026-12-04 (proposal v5).\n'
         '// Regenerate with scripts/generate-hpd-v5.py; do not edit bindings here.\n'
         '#include QMK_KEYBOARD_H\n#include "ergohaven.h"\n#include "src/eh_pointing.h"\n\n'
         '_Static_assert(EH_SCR == QK_KB + 59, "Vial USER59 must be Scroll");\n'
         '_Static_assert(EH_RSRV4 == QK_KB + 53 && EH_RSRV7 == QK_KB + 56, "USER53..56 must be the reserved slots");\n\n'
         '// Vial USER53..56: vendor-reserved slots, unused by the HPD v2 firmware.\n'
         'enum hpd_keycodes {\n']
for slot, (cname, _, title) in sorted(CUSTOM.items()):
    parts.append(f'    {cname} = QK_KB + {slot}, // {title}\n')
parts.append('};\n\nconst uint16_t PROGMEM keymaps[][MATRIX_ROWS][MATRIX_COLS] = {\n')
for l, layer in enumerate(layers):
    parts.append(f'    [{l}] = {{\n')
    for row in layer:
        parts.append('        { ' + ', '.join(substitute('KC_NO' if c == -1 else c, c_aliases) for c in row) + ' },\n')
    parts.append('    },\n')
parts.append('};\n\n#ifdef ENCODER_MAP_ENABLE\nconst uint16_t PROGMEM encoder_map[][NUM_ENCODERS][NUM_DIRECTIONS] = {\n')
for l in range(16): parts.append(f'    [{l}] = {{ ENCODER_CCW_CW({encoders[l][0]}, {encoders[l][1]}) }},\n')
parts.append('};\n#endif\n\n')
parts.append(f'''// ---------------------------------------------------------------------------
// Pointer behaviour (config.h defines EH_PROCESS_RECORD_USER_FIRST, so the keys
// below are handled here and never reach Ergohaven's own pointer-mode code).
//
// Why: before pc_tv_v4 David found the ball left in Scroll mode (pointer
// frozen, WoW camera zooming). Here Scroll exists only while its key is
// physically down: housekeeping re-derives the mode from the switch matrix on
// every pass, so no lost key release, stored setting or host message can leave
// it on. The mode is also no longer written to flash on each press.
// ---------------------------------------------------------------------------
#define HPD_VENDOR_DPI {VENDOR_DPI}
#define HPD_DEFAULT_DPI {DEFAULT_DPI}
#define HPD_DPI_STEP {DPI_STEP}
#define HPD_DPI_MIN {DPI_MIN}
#define HPD_DPI_MAX {DPI_MAX}
#define HPD_WOW_LAYER {WOW}

extern pointing_mode_t pointing_mode; // eh_pointing.c

static bool     scroll_held = false;
static keypos_t scroll_key;
static bool     steer_lock = false;

static void steer_lock_set(bool on) {{
    if (steer_lock == on) return;
    steer_lock = on;
    if (on) {{
        register_code(KC_BTN2);
    }} else {{
        unregister_code(KC_BTN2);
    }}
}}

static void pointer_reset(void) {{
    scroll_held = false;
    steer_lock  = false;
    for (uint8_t kc = KC_BTN1; kc <= KC_BTN5; kc++) {{
        unregister_code(kc);
    }}
    set_pointing_mode_from_hid(POINTING_MODE_NORMAL); // RAM only, nothing saved
}}

// One step slower or faster, saved on the keyboard like a DPI chosen in Vial.
// {VENDOR_DPI} is skipped: keyboard_post_init_user treats it as "never set".
static void dpi_step(bool up) {{
    int16_t cpi = (int16_t)((get_cpi() / HPD_DPI_STEP) * HPD_DPI_STEP);
    cpi += up ? HPD_DPI_STEP : -HPD_DPI_STEP;
    if (cpi == HPD_VENDOR_DPI) cpi += up ? HPD_DPI_STEP : -HPD_DPI_STEP;
    if (cpi < HPD_DPI_MIN) cpi = HPD_DPI_MIN;
    if (cpi > HPD_DPI_MAX) cpi = HPD_DPI_MAX;
    set_cpi((uint16_t)cpi);
}}

bool process_record_user(uint16_t keycode, keyrecord_t *record) {{
    const bool pressed = record->event.pressed;
    switch (keycode) {{
        case EH_SCR:
            scroll_held = pressed;
            if (pressed) scroll_key = record->event.key;
            return false;
        case EH_SNP:
        case EH_TXT:
        case EH_USR1:
        case EH_USR2:
        case EH_USR3:
            return false; // not used on this keyboard; never latch a mode
        case HPD_STEER_LOCK:
            if (pressed) steer_lock_set(!steer_lock);
            return false;
        case HPD_PTR_RESET:
            if (pressed) pointer_reset();
            return false;
        case HPD_DPI_DOWN:
        case HPD_DPI_UP:
            if (pressed) dpi_step(keycode == HPD_DPI_UP);
            return false;
        case KC_BTN2:
            // Any right-click key (Steer included) lets go of a locked steer.
            if (pressed && steer_lock) {{
                steer_lock_set(false);
                return false;
            }}
            return true;
    }}
    return true;
}}

void housekeeping_task_user(void) {{
    if (!is_keyboard_master()) return;
    if (scroll_held && !matrix_is_on(scroll_key.row, scroll_key.col)) {{
        scroll_held = false;
    }}
    const pointing_mode_t want = scroll_held ? POINTING_MODE_SCROLL : POINTING_MODE_NORMAL;
    if (pointing_mode != want) {{
        set_pointing_mode_from_hid(want);
    }}
    if (steer_lock && !IS_LAYER_ON(HPD_WOW_LAYER)) {{
        steer_lock_set(false);
    }}
}}

// Policy: never turn writing keys into mouse keys automatically. The vendor
// setters only write EEPROM when the value changes. Orientation and
// sensitivities remain untouched.
//
// Baked-in trackball speed: the vendor default is {VENDOR_DPI} DPI, which is what a
// fresh or wiped settings block holds. Whenever the stored value is still that
// vendor default it is replaced by HPD_DEFAULT_DPI, once, and saved. Any other
// value chosen in Vial or with the speed keys is kept across reboots.
void keyboard_post_init_user(void) {{
    if (get_split_pointing_auto_mouse_enable()) {{
        set_split_pointing_auto_mouse_enable(false);
    }}
    if (get_sticky_mode()) {{
        set_sticky_mode(false);
    }}
    if (get_cpi() == HPD_VENDOR_DPI) {{
        set_cpi(HPD_DEFAULT_DPI);
    }}
    set_pointing_mode(POINTING_MODE_NORMAL);
}}
''')
(keydir/'keymap.c').write_text(''.join(parts), encoding='utf-8')

vendor = upstream/'keyboards/ergohaven/hpd/keymaps/v2_enc_ball'
for name in ['rules.mk', 'halconf.h', 'mcuconf.h']:
    shutil.copyfile(vendor/name, keydir/name)
config = (vendor/'config.h').read_text(encoding='utf-8')
assert 'EH_PROCESS_RECORD_USER_FIRST' not in config
(keydir/'config.h').write_text(config.rstrip('\n') + '\n\n// pc_tv_v5: keymap.c handles the pointer keys before the shared Ergohaven code.\n'
                               '#define EH_PROCESS_RECORD_USER_FIRST\n', encoding='utf-8')

# Vial key names: flatten the vendor's custom-keycode list and name the four reserved slots.
def flatten(path):
    lines = []
    for line in path.read_text(encoding='utf-8').splitlines():
        m = re.match(r'\s*#include\s+"([^"]+)"', line)
        lines.extend(flatten(upstream/m[1]) if m else [line])
    return lines
INCLUDE = '#include "keyboards/ergohaven/src/json/keycodes_all.json"'
keycode_lines = flatten(upstream/'keyboards/ergohaven/src/json/keycodes_all.json')
entries = [i for i, line in enumerate(keycode_lines) if '"name"' in line]
assert len(entries) == 64, len(entries)
for slot, (_, short, title) in CUSTOM.items():
    i = entries[slot]
    assert f'"EH_RSRV{slot - 49}"' in keycode_lines[i], keycode_lines[i]
    lead = ',' if keycode_lines[i].lstrip().startswith(',') else ''
    keycode_lines[i] = f'{lead}{{"name": "EH_RSRV{slot - 49}", "shortName": "{short}", "title": "{title}"}}'
for i in [entries[59]]:
    assert '"EH_SCR"' in keycode_lines[i]
    keycode_lines[i] = keycode_lines[i].replace('Scroll mode for trackball / touchpad', 'Ball scrolls while this key is held')
(keydir/'keycodes_hpd.json').write_text('\n'.join(keycode_lines) + '\n', encoding='utf-8')
vial_json = (vendor/'vial.json').read_text(encoding='utf-8')
assert vial_json.count(INCLUDE) == 1
(keydir/'vial.json').write_text(vial_json.replace(INCLUDE, f'#include "keyboards/ergohaven/hpd/keymaps/{NAME}/keycodes_hpd.json"'), encoding='utf-8')

# Install into the isolated checkout only, keeping the canonical sources here.
build_keydir = upstream/'keyboards/ergohaven/hpd/keymaps'/NAME
build_keydir.mkdir(exist_ok=True)
for item in keydir.iterdir():
    if item.is_file() and item.name != 'README.md': shutil.copyfile(item, build_keydir/item.name)

def sha(path): return hashlib.sha256(path.read_bytes()).hexdigest()
manifest = {
    'date': BUILD_DATE, 'status': 'sources generated; compilation pending',
    'target': 'ergohaven/hpd/rev2', 'keymap': NAME, 'upstream_revision': PIN,
    'approved_proposal_sha256': sha(source), 'vial_uid': bundle['uid'],
    'matrix': {'layers': 16, 'rows': 12, 'columns': 7},
    'policy': {'auto_mouse_enabled_at_boot': False, 'sticky_modes_at_boot': False,
               'scroll_only_while_key_physically_held': True, 'pointer_mode_saved_to_flash': False,
               'default_dpi': DEFAULT_DPI, 'default_dpi_replaces_vendor_dpi': VENDOR_DPI,
               'dpi_keys': {'step': DPI_STEP, 'min': DPI_MIN, 'max': DPI_MAX, 'skips': VENDOR_DPI}},
    'custom_keys': {f'USER{slot}': cname for slot, (cname, _, _) in CUSTOM.items()},
    'vial_sha256': sha(vil),
    'sources': {p.name: sha(p) for p in keydir.iterdir() if p.is_file() and p.name != 'README.md'},
    'validation': ['layer resolution', 'WoW layer = WASD with the left thumb arc replaced', 'dedicated arrows',
                   'Left click on the inner left thumb of Base, held layers and WoW', 'right-hand clicks across layers',
                   'knob = volume on Base and FN, mouse wheel on NUM, SYM and the game layers',
                   'ESDF movement', 'FN game selectors, exit and reset from every game layer',
                   'Scroll in one place, nothing beside the FN click keys, no Sniper'],
    'hardware_tested': False, 'flashed': False,
    'device': {'running_build': '2026-12-04 (pc_tv_v4)', 'reported': 'David, 2026-12-04',
               'note': 'this v5 build has not been flashed'},
}
(out/'source-manifest.json').write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf-8')
print(f'Generated {keydir.relative_to(ROOT)} and {vil.relative_to(ROOT)}')
print('Validated approved binding resolution; no connected-device writes performed.')
