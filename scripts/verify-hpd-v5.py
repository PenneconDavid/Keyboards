"""Verify the compiled pc_tv_v5 keymap table, UF2 family/addresses and ELF-to-UF2 contents.

The expected keymap numbers are not taken from this build: they are the independently decoded
v3 numbers (docs/builds/hpd-v2/2026-10-25) with the v4 and then the v5 changes applied by matrix
address, each new value derived from a number already present in that reference. The two
mouse-wheel codes are also checked against the pinned source's own keycode assertions.
"""
import hashlib
import json
import shutil
import struct
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BUILD = ROOT/'.build/hpd-v2/vial-qmk'
OUT = ROOT/'firmware-out/hpd-v2'
BUILD_DATE = '2026-12-04'
REFERENCE = ROOT/'docs/builds/hpd-v2/2026-10-25'
AUDIT = ROOT/'docs/builds/hpd-v2'/BUILD_DATE
STEM = 'ergohaven_hpd_rev2_pc_tv_v5'
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()

ref = json.loads((REFERENCE/'vial-decoded-keycodes.json').read_text(encoding='utf-8'))
v3 = ref['keymap']
assert len(v3) == 16*12*7
def at(l, r, c): return (l*12 + r)*7 + c
WOW, WASD, FN = 3, 5, 7
BTN2 = v3[at(0, 10, 2)]
SCROLL = v3[at(FN, 8, 1)]
SNIPER = v3[at(FN, 8, 5)]
CAPS = v3[at(FN, 8, 0)]
TO5 = v3[at(FN, 1, 2)]
assert SNIPER == SCROLL - 1 and v3[at(FN, 1, 3)] == TO5 + 1 and v3[at(0, 10, 3)] == BTN2 - 1
USER0 = SCROLL - 59
expected = list(v3)
for r in range(12):
    for c in range(7):
        expected[at(WOW, r, c)] = v3[at(WASD, r, c)]
changes = {
    (WOW, 4, 0): BTN2, (WOW, 4, 5): USER0 + 53,
    (FN, 1, 5): TO5 - 5 + WOW, (FN, 8, 5): 0, (FN, 8, 1): 0, (FN, 8, 0): SCROLL, (FN, 7, 5): CAPS,
    (FN, 4, 1): USER0 + 54, (FN, 10, 0): USER0 + 55, (FN, 10, 5): USER0 + 56,
}
for (l, r, c), value in changes.items(): expected[at(l, r, c)] = value
proposal = json.loads((ROOT/'firmware-out/hpd-v2/tools/review/proposal-v4/mapping-proposal.json').read_text(encoding='utf-8'))
assert sorted((ch['layer'], ch['row'], ch['col']) for ch in proposal['changes']) == sorted(changes), 'approved change list differs from this check'

# v5 on top of v4: left thumb arc one place outward, Left click on the inner left thumb, Win on
# the right-hand bottom key of Base, Reset pointer follows Space.
v4 = list(expected)
BTN1, LGUI, LALT, MO1, SPACE, TRNS = (v3[at(0, 10, 3)], v3[at(0, 4, 4)], v3[at(0, 4, 5)], v3[at(0, 4, 0)],
                                      v3[at(0, 4, 1)], v3[at(1, 4, 1)])
assert BTN1 == BTN2 - 1 and LGUI == LALT + 1 and TRNS == 1 and SPACE == v3[at(WASD, 4, 1)]
v5_changes = {
    (0, 4, 4): LALT, (0, 4, 5): MO1, (0, 4, 0): SPACE, (0, 4, 1): BTN1, (0, 10, 3): LGUI,
    (WOW, 4, 4): USER0 + 53, (WOW, 4, 5): BTN2, (WOW, 4, 0): SPACE, (WOW, 4, 1): BTN1,
    (FN, 4, 0): USER0 + 54, (FN, 4, 1): TRNS,
}
for (l, r, c), value in v5_changes.items(): expected[at(l, r, c)] = value
proposal5 = json.loads((ROOT/'firmware-out/hpd-v2/tools/review/proposal-v5/mapping-proposal.json').read_text(encoding='utf-8'))
assert sorted((ch['layer'], ch['row'], ch['col']) for ch in proposal5['changes']) == sorted(v5_changes), 'approved v5 change list differs from this check'
WHEEL_LAYERS = [1, 2, WOW, WASD, 6]
assert sorted(ch['layer'] for ch in proposal5['encoder_changes']) == WHEEL_LAYERS, 'approved v5 knob list differs from this check'

elf = BUILD/'.build'/f'{STEM}.elf'
uf2 = BUILD/'.build'/f'{STEM}.uf2'
if not uf2.exists(): uf2 = BUILD/f'{STEM}.uf2'
blob = elf.read_bytes()
assert blob[:7] == b'\x7fELF\x01\x01\x01', 'Expected little-endian ELF32'
eh = struct.unpack_from('<16sHHIIIIIHHHHHH', blob)
assert eh[2] == 40, 'Expected ARM ELF'
sections = [struct.unpack_from('<IIIIIIIIII', blob, eh[6] + i*eh[11]) for i in range(eh[12])]
symbols = {}
for sec in sections:
    if sec[1] != 2: continue
    strings = sections[sec[6]]
    names = blob[strings[4]:strings[4] + strings[5]]
    for off in range(sec[4], sec[4] + sec[5], sec[9]):
        sym = struct.unpack_from('<IIIBBH', blob, off)
        symbols[names[sym[0]:].split(b'\0', 1)[0].decode()] = sym
def symbol_data(name):
    sym = symbols[name]
    sec = sections[sym[5]]
    off = sec[4] + sym[1] - sec[3]
    return blob[off:off + sym[2]]
assert '{ (cw), (ccw) }' in (BUILD/'quantum/encoder.h').read_text(encoding='utf-8')
knob = [[ref['encoder'][2*l], ref['encoder'][2*l + 1]] for l in range(16)]  # [counter-clockwise, clockwise]
WH_U, WH_D = BTN1 + 8, BTN1 + 9  # wheel up / down follow the eight mouse-button codes
ensure = (BUILD/'quantum/vial_ensure_keycode.h').read_text(encoding='utf-8')
assert f'_Static_assert(KC_WH_U == 0x{WH_U:X}, "");' in ensure and f'_Static_assert(KC_WH_D == 0x{WH_D:X}, "");' in ensure
for l in WHEEL_LAYERS: knob[l] = [WH_U, WH_D]
encoder_storage = [value for ccw, cw in knob for value in (cw, ccw)]
for name, values in [('keymaps', expected), ('encoder_map', encoder_storage)]:
    actual = symbol_data(name)
    got = list(struct.unpack('<' + 'H'*(len(actual)//2), actual))
    wrong = [(i//84, (i % 84)//7, i % 7, hex(g), hex(e)) for i, (g, e) in enumerate(zip(got, values)) if g != e]
    assert len(got) == len(values) and not wrong, f'{name}: mismatches (layer,row,col,compiled,expected) {wrong[:12]}'
for hook in ['keyboard_post_init_user', 'process_record_user', 'housekeeping_task_user']:
    assert symbols[hook][2] > 0, hook
manifest = json.loads((OUT/'source-manifest.json').read_text(encoding='utf-8'))
for name in ['keymap.c', 'config.h', 'vial.json', 'keycodes_hpd.json']:
    assert sha(BUILD/'keyboards/ergohaven/hpd/keymaps/pc_tv_v5'/name) == manifest['sources'][name], f'compiled {name} differs from canonical source'
assert '#define EH_PROCESS_RECORD_USER_FIRST' in (ROOT/'keyboards/ergohaven/hpd/keymaps/pc_tv_v5/config.h').read_text(encoding='utf-8')

raw = uf2.read_bytes()
assert len(raw) % 512 == 0
blocks = len(raw)//512
payload = {}
addresses = []
for index in range(blocks):
    block = raw[index*512:(index + 1)*512]
    m0, m1, flags, address, size, number, total, family = struct.unpack_from('<8I', block)
    assert (m0, m1, struct.unpack_from('<I', block, 508)[0]) == (0x0A324655, 0x9E5D5157, 0x0AB16F30)
    assert flags == 0x2000 and family == 0xE48BFF56, 'Not an RP2040 UF2'
    assert number == index and total == blocks and size == 256 and address % 256 == 0
    assert 0x10000000 <= address and address + size <= 0x101FC000, 'Overlaps reserved EEPROM region or invalid flash'
    assert address not in addresses, 'Overlapping UF2 blocks'
    addresses.append(address)
    payload.update({address + j: byte for j, byte in enumerate(block[32:32 + size])})
compared = 0
for i in range(eh[10]):
    ph = struct.unpack_from('<8I', blob, eh[5] + i*eh[9])
    if ph[0] != 1 or not ph[4] or not 0x10000000 <= ph[3] < 0x10200000: continue
    data = blob[ph[1]:ph[1] + ph[4]]
    assert bytes(payload[ph[3] + j] for j in range(ph[4])) == data, 'ELF/UF2 load-segment mismatch'
    compared += len(data)
assert compared > 0
log = ROOT/'.build/hpd-v2/build-pc-tv-v5.log'
logtext = log.read_text(encoding='utf-8-sig')
assert 'error:' not in logtext.lower() and 'error 1' not in logtext.lower()
assert 'warning:' not in logtext.lower(), 'Review compiler warnings before packaging'

AUDIT.mkdir(parents=True, exist_ok=True)
shutil.copyfile(elf, AUDIT/f'{STEM}.elf')
shutil.copyfile(log, AUDIT/'build-pc-tv-v5.log')
published = OUT/'hpd_v2_pc_tv_v5.uf2'
shutil.copyfile(uf2, published)
extra = ROOT/f'{STEM}.uf2'
if extra.exists() and sha(extra) == sha(published): extra.unlink()
report = {
    'date': BUILD_DATE, 'target': 'ergohaven/hpd/rev2:pc_tv_v5',
    'upstream_revision': '98bf33054c73619b590505853d8d8f3e0557f41e',
    'keymap_entries_matched': len(expected), 'keymap_entries_changed_from_v3': sum(1 for a, b in zip(expected, v3) if a != b),
    'keymap_entries_changed_from_v4': sum(1 for a, b in zip(expected, v4) if a != b),
    'knob_layers_with_mouse_wheel': WHEEL_LAYERS, 'knob_wheel_codes': [hex(WH_U), hex(WH_D)],
    'encoder_entries_matched': len(ref['encoder']),
    'expected_table': 'v3 independently decoded numbers plus the approved v4 and v5 changes by matrix address',
    'user_hooks_present': ['keyboard_post_init_user', 'process_record_user', 'housekeeping_task_user'],
    'uf2_family': 'RP2040', 'uf2_family_id': '0xe48bff56', 'uf2_blocks': blocks, 'uf2_file_bytes': len(raw),
    'flash_start': hex(min(addresses)), 'flash_end_exclusive': hex(max(addresses) + 256),
    'reserved_storage_start': '0x101fc000', 'elf_flash_bytes_compared': compared,
    'uf2_sha256': sha(published), 'vial_sha256': sha(OUT/'hpd_v2_pc_tv_v5.vil'),
    'elf_sha256': sha(elf), 'compiler_warnings': 0, 'hardware_tested': False, 'flashed': False,
}
(AUDIT/'verification-pc-tv-v5.json').write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8')
manifest['status'] = 'compiled and statically verified; not flashed, not tried on hardware (the board runs pc_tv_v4, flashed 2026-12-04)'
manifest['verification'] = report
(OUT/'source-manifest.json').write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf-8')
(OUT/'SHA256SUMS').write_text('\n'.join(f'{sha(p)}  {p.name}' for p in [published, OUT/'hpd_v2_pc_tv_v5.vil']) + '\n', encoding='ascii')
print(json.dumps(report, indent=2))
