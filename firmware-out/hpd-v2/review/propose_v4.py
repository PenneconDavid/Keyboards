"""Render the v4 proposal (2026-12-04): a WoW layer and a safer FN pointer row.

Approved by David on 2026-12-04; scripts/generate-hpd-v4.py reads proposal-v4/mapping-proposal.json
(scripts/generate-hpd-v2.py still reads proposal-v3, for the firmware on the board).
Run from this folder:  python propose_v4.py
"""
import copy
import json
from pathlib import Path
from PIL import Image, ImageDraw
import render_review as view

ROOT = Path(__file__).parent
OUT = ROOT / 'proposal-v4'
OUT.mkdir(exist_ok=True)
prior = json.loads((ROOT/'proposal-v3/mapping-proposal.json').read_text(encoding='utf-8'))
data = copy.deepcopy(view.DATA)
for layer in prior['layers']:
    data['layout'][layer['index']] = copy.deepcopy(layer['matrix'])
for l in [3, 4]:
    for r in range(12):
        for c in range(7):
            if data['layout'][0][r][c] != -1: data['layout'][l][r][c] = 'KC_TRNS'
for l in range(16): data['encoder_layout'][l] = [['KC_VOLD', 'KC_VOLU']]

WOW, FN, WASD = 3, 7, 5
# Custom keys. USER53..56 are Ergohaven's unused "reserved" slots (EH_RSRV4..7) on this board.
STEER_LOCK, PTR_RESET, DPI_DOWN, DPI_UP, SCROLL, SNIPER = 'USER53', 'USER54', 'USER55', 'USER56', 'USER59', 'USER58'

# (layer, row, col): (new code, big label, small label)
CHANGES = {
    # WoW = the WASD layer with two left-thumb keys changed.
    (WOW, 4, 0): ('KC_BTN2', 'Steer', 'hold: R-click'),
    (WOW, 4, 5): (STEER_LOCK, 'Steer lock', 'tap on / off'),
    # FN: pointer modes moved away from the click keys, WoW selector, reset.
    (FN, 1, 5): (f'TO({WOW})', 'GO > WoW', 'was Play'),
    (FN, 8, 5): ('KC_NO', 'OFF', 'was Sniper'),
    (FN, 8, 1): ('KC_NO', 'OFF', 'was Scroll'),
    (FN, 8, 0): (SCROLL, 'Scroll', 'while held'),
    (FN, 7, 5): ('KC_CAPSLOCK', 'Caps Lock', 'was Insert'),
    (FN, 4, 1): (PTR_RESET, 'Reset', 'pointer'),
    # Added after David asked for a pointer-speed control (same idea as on the Explorer).
    (FN, 10, 0): (DPI_DOWN, 'Ball slower', 'was Down'),
    (FN, 10, 5): (DPI_UP, 'Ball faster', 'was Up'),
}

data['layout'][WOW] = copy.deepcopy(data['layout'][WASD])
before = copy.deepcopy(data['layout'])
for (l, r, c), (code, _, _) in CHANGES.items():
    data['layout'][l][r][c] = code

# Same key positions as render_review.sheet().
POS = {}
for rr in range(4):
    for cc in range(6):
        POS[(rr, cc)] = (65 + cc*101, 202 + rr*76)
        POS[(rr + 6, 5 - cc)] = (1030 + cc*101, 202 + rr*76)
POS.update({(4, 2): (267, 547), (4, 3): (368, 547), (10, 3): (1232, 547), (10, 2): (1333, 547), (5, 6): (765, 558)})
for i, c in enumerate([4, 5, 0, 1]): POS[(4, c)] = (300 + 101*i, 680)
for i, c in enumerate([1, 0, 5, 4]): POS[(10, c)] = (1000 + 101*i, 680)

HILITE = '#ffd166'
def redraw(d, l, r, c, big, small):
    code = data['layout'][l][r][c]
    x, y = POS[(r, c)]
    fill = view.KEY_BG
    if code == 'KC_NO': fill = view.OFF_BG
    elif code.startswith(('TO(', 'MO(')): fill = view.LAYER_BG
    elif code in ('KC_BTN2', STEER_LOCK, PTR_RESET, SCROLL, DPI_DOWN, DPI_UP): fill = view.MOUSE_BG
    d.rounded_rectangle((x, y, x+91, y+65), radius=8, fill=fill, outline=HILITE, width=3)
    n = 20
    while d.textlength(big, font=view.font(n, True)) > 81: n -= 1
    d.text((x+45, y+22), big, anchor='mm', font=view.font(n, True), fill=view.INK)
    d.text((x+45, y+48), small, anchor='mm', font=view.font(12), fill=HILITE)

view.DATA = data
view.TITLES = ['EVERYDAY / TRACKBALL-FIRST', 'NUMBER + NAVIGATION', 'SYMBOLS', 'GAME / WoW   (new)', 'UNUSED',
               'GAME / WASD', 'GAME / ESDF', 'FUNCTION + POINTER + MEDIA   (changed)']
view.SUBS = [''] * 8
view.SUBS[WOW] = 'Enter: FN + T. Same as GAME / WASD except two left-thumb keys. Leave: FN + B (Base), FN + W, FN + E.'
view.SUBS[FN] = 'Hold FN. Scroll and Sniper leave the keys beside the click keys; FN + Space puts the pointer back to normal.'
view.LABELS.update({'MO(1)': 'Hold NUM', 'MO(2)': 'Hold SYM', 'MO(7)': 'Hold FN', 'TO(5)': 'GO > WASD', 'TO(6)': 'GO > ESDF',
 'KC_BTN1': 'Left click', 'KC_BTN2': 'Right click', 'KC_CAPSLOCK': 'Caps Lock', 'KC_NUMLOCK': 'Num Lock',
 'LCTL(KC_Z)': 'Undo', 'LCTL(KC_X)': 'Cut', 'LCTL(KC_C)': 'Copy', 'LCTL(KC_V)': 'Paste',
 'LGUI(KC_LEFT)': 'Snap left', 'LGUI(KC_RIGHT)': 'Snap right', 'LGUI(KC_UP)': 'Maximize',
 'LGUI(KC_DOWN)': 'Restore', 'LGUI(KC_D)': 'Desktop', f'TO({WOW})': 'GO > WoW',
 STEER_LOCK: 'Steer lock', PTR_RESET: 'Reset ptr', SCROLL: 'Scroll', DPI_DOWN: 'Ball slower', DPI_UP: 'Ball faster'})

NOTES = {
    WOW: ['Steer: hold it and the ball turns your character (it holds the right mouse button for you). W + Steer = run where you look.',
          'Steer lock: tap once and steering stays on with no key held; tap again, tap Steer, or FN + Space to let go.',
          'Right half unchanged, so chat typing works. C stays on the C key; Ctrl stays on the Ctrl key.'],
    FN: ['The firmware change behind this: Scroll only stays on while its key is physically down (checked many times a second),',
         'so it cannot be left on by accident. Sniper (slow pointer) is removed; say if you want it kept somewhere.',
         'Ball slower / faster: each press changes the speed one step (200 DPI) and the keyboard remembers it. Play/pause: FN + knob press.'],
}

images = {}
for l in [WOW, FN]:
    im = view.sheet(l)
    d = ImageDraw.Draw(im)
    for (cl, r, c), (_, big, small) in CHANGES.items():
        if cl == l: redraw(d, l, r, c, big, small)
    d.rectangle((0, 776, 1700, 879), fill=view.BG)
    for i, line in enumerate(NOTES[l]):
        d.text((45, 782 + i*24), line, font=view.font(17), fill=view.INK)
    d.text((45, 856), 'V4 MAPPING / approved by David 2026-12-04 ("This looks good"), speed keys added at his request / yellow outline = changed from v3',
           font=view.font(15), fill=HILITE)
    im.save(OUT/f'layer-{l:02d}.png')
    images[l] = im
both = Image.new('RGB', (1700, 1760), view.BG)
both.paste(images[WOW], (0, 0)); both.paste(images[FN], (0, 880))
both.save(OUT/'wow-proposal.png')

# Checks against the data, not the labels.
for l in [WOW, FN]:
    assert data['layout'][l][4][2] in ('MO(7)', 'KC_TRNS')
    assert data['layout'][l][10][3] in ('KC_BTN1', 'KC_TRNS') and data['layout'][l][10][2] in ('KC_BTN2', 'KC_TRNS')
diff = [(l, r, c) for l in range(8) for r in range(12) for c in range(7)
        if l != WOW and data['layout'][l][r][c] != before[l][r][c]]
assert sorted(diff) == sorted(k for k in CHANGES if k[0] != WOW), diff
wow_diff = [(r, c) for r in range(12) for c in range(7) if data['layout'][WOW][r][c] != data['layout'][WASD][r][c]]
assert sorted(wow_diff) == [(4, 0), (4, 5)], wow_diff
assert SNIPER not in json.dumps(data['layout'][:8])
assert [data['layout'][FN][8][c] for c in (4, 3, 2)] == ['KC_BTN1', 'KC_BTN2', 'KC_BTN3']

active = [0, 1, 2, 3, 7, 5, 6]
(OUT/'mapping-proposal.json').write_text(json.dumps({
 'status': 'approved by David 2026-12-04 ("This looks good"); the two speed keys were added afterwards in answer to his question about pointer speed. This JSON is not a Vial import',
 'date': '2026-12-04', 'based_on': 'proposal-v3 (approved 2026-10-25)',
 'changes': [{'layer': l, 'row': r, 'col': c, 'was': before[l][r][c], 'now': code, 'label': f'{big} ({small})'}
             for (l, r, c), (code, big, small) in CHANGES.items()],
 'custom_keys': {STEER_LOCK: 'Steer lock: toggles the right mouse button held',
                 PTR_RESET: 'Reset pointer: release all mouse buttons, normal pointer mode',
                 DPI_DOWN: 'Ball slower: trackball DPI down one 200 step, saved on the keyboard',
                 DPI_UP: 'Ball faster: trackball DPI up one 200 step, saved on the keyboard',
                 SCROLL: 'Scroll: ball scrolls only while the key is physically held'},
 'firmware_behaviour': ['pointer mode is not saved to flash on each press',
                        'Scroll drops back to normal when its key is not physically down',
                        'leaving the WoW layer or Reset pointer releases Steer lock'],
 'layers': [{'index': l, 'name': view.TITLES[l], 'matrix': data['layout'][l], 'encoder': data['encoder_layout'][l]}
            for l in active]
}, indent=2), encoding='utf-8')
print('V4 proposal rendered:', OUT/'wow-proposal.png')
