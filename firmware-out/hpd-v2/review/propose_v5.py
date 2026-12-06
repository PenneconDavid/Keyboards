"""Render the v5 proposal (2026-12-04): left click on the inner left thumb, knob = scroll wheel.

David's request after trying pc_tv_v4: "I miss having the inner most thumb being a left click key
and I would like the volume knob to function as the scroll wheel on layers outside of the default
layer", and "I'd be ok shifting the left hand thumb keys 1 left".
Approved by David on 2026-12-04 ("Build as drawn"); scripts/generate-hpd-v5.py reads
proposal-v5/mapping-proposal.json. All seven layers in use are drawn here (the knob changed on
five of them); ../render_layers.py assembles them into the all-layers picture.
Run from this folder:  python propose_v5.py
"""
import copy
import json
from pathlib import Path
from PIL import Image, ImageDraw
import render_review as view

ROOT = Path(__file__).parent
OUT = ROOT / 'proposal-v5'
OUT.mkdir(exist_ok=True)
prior = json.loads((ROOT/'proposal-v4/mapping-proposal.json').read_text(encoding='utf-8'))
data = copy.deepcopy(view.DATA)
for l in range(16):
    data['encoder_layout'][l] = [['KC_VOLD', 'KC_VOLU']]
    if l in (3, 4):
        for r in range(12):
            for c in range(7):
                if data['layout'][0][r][c] != -1: data['layout'][l][r][c] = 'KC_TRNS'
for layer in prior['layers']:
    data['layout'][layer['index']] = copy.deepcopy(layer['matrix'])
    data['encoder_layout'][layer['index']] = copy.deepcopy(layer['encoder'])
before = copy.deepcopy(data)

BASE, NUM, SYM, WOW, WASD, ESDF, FN = 0, 1, 2, 3, 5, 6, 7
STEER_LOCK, PTR_RESET = 'USER53', 'USER54'

# (layer, row, col): (new code, big label, small label). Left thumb arc, outer > inner, is
# (4,4) (4,5) (4,0) (4,1); the right-hand bottom keys are (10,3) (10,2).
CHANGES = {
    (BASE, 4, 4): ('KC_LALT', 'Alt', 'was Win'),
    (BASE, 4, 5): ('MO(1)', 'Hold NUM', 'moved left'),
    (BASE, 4, 0): ('KC_SPACE', 'Space', 'moved left'),
    (BASE, 4, 1): ('KC_BTN1', 'Left click', 'was Space'),
    (BASE, 10, 3): ('KC_LGUI', 'Win', 'was L-click'),
    (WOW, 4, 4): (STEER_LOCK, 'Steer lock', 'moved left'),
    (WOW, 4, 5): ('KC_BTN2', 'Steer', 'moved left'),
    (WOW, 4, 0): ('KC_SPACE', 'Space', 'moved left'),
    (WOW, 4, 1): ('KC_BTN1', 'Left click', 'was Space'),
    (FN, 4, 0): (PTR_RESET, 'Reset', 'pointer, moved'),
    (FN, 4, 1): ('KC_TRNS', 'PASS', 'Left click'),
}
WHEEL = [['KC_WH_U', 'KC_WH_D']]          # [counter-clockwise, clockwise]
WHEEL_LAYERS = [NUM, SYM, WOW, WASD, ESDF]  # FN keeps volume so it stays reachable in games

for (l, r, c), (code, _, _) in CHANGES.items():
    data['layout'][l][r][c] = code
for l in WHEEL_LAYERS:
    data['encoder_layout'][l] = copy.deepcopy(WHEEL)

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
    if code.startswith(('TO(', 'MO(')): fill = view.LAYER_BG
    elif code in ('KC_BTN1', 'KC_BTN2', STEER_LOCK, PTR_RESET): fill = view.MOUSE_BG
    d.rounded_rectangle((x, y, x+91, y+65), radius=8, fill=fill, outline=HILITE, width=3)
    n = 20
    while d.textlength(big, font=view.font(n, True)) > 81: n -= 1
    d.text((x+45, y+22), big, anchor='mm', font=view.font(n, True), fill=view.INK)
    d.text((x+45, y+48), small, anchor='mm', font=view.font(12), fill=HILITE)

view.DATA = data
view.TITLES = ['EVERYDAY / TRACKBALL-FIRST   (changed)', 'NUMBER + NAVIGATION', 'SYMBOLS', 'GAME / WoW   (changed)', 'UNUSED',
               'GAME / WASD', 'GAME / ESDF', 'FUNCTION + POINTER + MEDIA   (changed)']
view.SUBS = [''] * 8
view.SUBS[NUM] = 'Hold NUM (left thumb). Right numpad; left arrows / editing. Dedicated right thumb arrows stay active.'
view.SUBS[SYM] = 'Hold SYM (left bottom extra). Paired symbols and punctuation. Thumb arrows remain.'
view.SUBS[WASD] = 'Enter: FN + W. M/map on left bottom extra; Tab stays in pinky column. Thumbs: Alt / Ctrl / C / Space.'
view.SUBS[ESDF] = 'Enter: FN + E. M/map on far-left bottom key; Ctrl beside it. Physical E/S/D/F sends W/A/S/D.'
view.SUBS[BASE] = 'Left thumb keys move one place outward; the inner thumb key becomes Left click. Win moves to the right half.'
view.SUBS[WOW] = 'Enter: FN + T. Left thumb keys move one place outward (Alt leaves this layer); inner thumb = Left click. Knob = wheel.'
view.SUBS[FN] = 'Hold FN. Reset pointer follows Space one place outward. The knob stays volume here, so volume is reachable in games.'
view.LABELS.update({'MO(1)': 'Hold NUM', 'MO(2)': 'Hold SYM', 'MO(7)': 'Hold FN', 'TO(5)': 'GO > WASD', 'TO(6)': 'GO > ESDF',
 'KC_BTN1': 'Left click', 'KC_BTN2': 'Right click', 'KC_CAPSLOCK': 'Caps Lock', 'KC_NUMLOCK': 'Num Lock',
 'LCTL(KC_Z)': 'Undo', 'LCTL(KC_X)': 'Cut', 'LCTL(KC_C)': 'Copy', 'LCTL(KC_V)': 'Paste',
 'LGUI(KC_LEFT)': 'Snap left', 'LGUI(KC_RIGHT)': 'Snap right', 'LGUI(KC_UP)': 'Maximize',
 'LGUI(KC_DOWN)': 'Restore', 'LGUI(KC_D)': 'Desktop', f'TO({WOW})': 'GO > WoW', 'KC_LGUI': 'Win',
 STEER_LOCK: 'Steer lock', PTR_RESET: 'Reset ptr', 'USER59': 'Scroll', 'USER55': 'Ball slower', 'USER56': 'Ball faster',
 'KC_WH_U': 'Wheel up', 'KC_WH_D': 'Wheel down'})

NOTES = {
    BASE: ['Left thumb, outer to inner: Alt, Hold NUM, Space, Left click. Right-hand bottom keys: Win, Right click.',
           'Knob here stays volume. On every other layer except FN it becomes the scroll wheel: hold NUM or SYM and turn it to scroll.',
           'The right-hand bottom key is Win here and with SYM or FN held; with NUM held and on the game layers it is still Left click.'],
    WOW: ['Left thumb, outer to inner: Steer lock, Steer, Space (jump), Left click. Alt is not on this layer any more.',
          'Knob: turn = mouse wheel (camera zoom in WoW), press = Mute. Volume while playing: hold FN and turn the knob.',
          'Steer lock on + hold Left click = both mouse buttons held, which in WoW runs the character forward.'],
    FN: ['FN + Space is still Reset pointer; it moved with Space. FN + inner thumb passes through to Left click.',
         'Knob on FN: turn = volume, press = Play/pause (unchanged).', ''],
    NUM: ['Knob: turn = mouse wheel (was volume). Hold NUM and turn the knob to scroll.',
          'PASS keys use the Base layer, so the inner left thumb is Left click here too.', ''],
    SYM: ['Knob: turn = mouse wheel (was volume). Hold SYM and turn the knob to scroll.',
          'PASS keys use the Base layer: inner left thumb = Left click, right-hand bottom keys = Win and Right click.', ''],
    WASD: ['Knob: turn = mouse wheel (was volume), press = Mute. Volume while playing: hold FN and turn the knob.',
           'Keys unchanged from v4.', ''],
    ESDF: ['Knob: turn = mouse wheel (was volume), press = Mute. Volume while playing: hold FN and turn the knob.',
           'Keys unchanged from v4.', ''],
}

images = {}
for l in [BASE, NUM, SYM, WOW, WASD, ESDF, FN]:
    im = view.sheet(l)
    d = ImageDraw.Draw(im)
    for (cl, r, c), (_, big, small) in CHANGES.items():
        if cl == l: redraw(d, l, r, c, big, small)
    if l in WHEEL_LAYERS:
        d.text((880, 459), '(changed)', font=view.font(16), fill=HILITE)
    d.rectangle((0, 776, 1700, 879), fill=view.BG)
    for i, line in enumerate(NOTES[l]):
        d.text((45, 782 + i*24), line, font=view.font(17), fill=view.INK)
    d.text((45, 856), 'V5 MAPPING / approved by David 2026-12-04 ("Build as drawn") / yellow = changed from v4 / small r,c = Vial matrix address',
           font=view.font(15), fill=HILITE)
    im.save(OUT/f'layer-{l:02d}.png')
    images[l] = im
both = Image.new('RGB', (1700, 1760), view.BG)
both.paste(images[BASE], (0, 0)); both.paste(images[WOW], (0, 880))
both.save(OUT/'thumb-proposal.png')

# Checks against the data, not the labels.
diff = sorted((l, r, c) for l in range(16) for r in range(12) for c in range(7)
              if data['layout'][l][r][c] != before['layout'][l][r][c])
assert diff == sorted(CHANGES), diff
for l in (BASE, WOW):
    arc = [data['layout'][l][4][c] for c in (4, 5, 0, 1)]
    was = [before['layout'][l][4][c] for c in (4, 5, 0, 1)]
    assert arc == was[1:] + ['KC_BTN1'], (l, arc, was)          # shifted one place outward
    assert data['layout'][l][4][2] == 'MO(7)' and data['layout'][l][10][2] == 'KC_BTN2'
assert data['layout'][FN][4][0] == PTR_RESET and PTR_RESET not in data['layout'][FN][4][1:]
assert [l for l in range(16) if data['encoder_layout'][l] != before['encoder_layout'][l]] == sorted(WHEEL_LAYERS)
assert data['encoder_layout'][BASE] == data['encoder_layout'][FN] == [['KC_VOLD', 'KC_VOLU']]
for l in (NUM, SYM, FN):                                           # held layers inherit the Base thumb keys
    assert data['layout'][l][4][5] == 'KC_TRNS' and data['layout'][l][4][1] == 'KC_TRNS'

active = [0, 1, 2, 3, 7, 5, 6]
(OUT/'mapping-proposal.json').write_text(json.dumps({
 'status': 'approved by David 2026-12-04 ("Build as drawn"). This JSON is not a Vial import',
 'date': '2026-12-04', 'based_on': 'proposal-v4 (approved 2026-12-04, flashed the same day)',
 'changes': [{'layer': l, 'row': r, 'col': c, 'was': before['layout'][l][r][c], 'now': code, 'label': f'{big} ({small})'}
             for (l, r, c), (code, big, small) in CHANGES.items()],
 'encoder_changes': [{'layer': l, 'was': before['encoder_layout'][l], 'now': WHEEL, 'order': '[counter-clockwise, clockwise]'}
                     for l in sorted(WHEEL_LAYERS)],
 'layers': [{'index': l, 'name': view.TITLES[l], 'matrix': data['layout'][l], 'encoder': data['encoder_layout'][l]}
            for l in active]
}, indent=2), encoding='utf-8')
print('V5 proposal rendered:', OUT/'thumb-proposal.png')
