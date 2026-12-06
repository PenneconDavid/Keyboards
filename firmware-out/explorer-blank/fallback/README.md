# Explorer Keyboard Blank fallback (factory firmware)

Kept on purpose: the only way back to the firmware the keyboard shipped with.

| File | What it is |
|---|---|
| `rollback_4layer_389bacfa_unmodified.uf2` (sha256 `d8eb37eafd2da354…`) | Unmodified rebuild of the shipped firmware (DreaM117er vial-qmk `389bacfa`, keymap `vial`, 4 layers) |
| `explorer_keymap_4layer_2026-11-24.py` | The keymap tool for the four-layer firmware (`backup`, `apply`, `verify`, `restore`) |
| `backup-2026-11-24-before-corne-layout.json` | The trackpad half's keymap as delivered (factory keymap, knob set to volume/mute) |
| `backup-2026-12-04-before-6layer-flash.json` | The four-layer Corne-style layout used from 2026-11-24 to 2026-12-04 |

To roll back: flash the UF2 to both halves with `python ..\flash_uf2.py rollback_4layer_389bacfa_unmodified.uf2`
(see "Flashing" in `../README.md`), then on the trackpad half, from this folder:
`python explorer_keymap_4layer_2026-11-24.py restore backup-2026-12-04-before-6layer-flash.json`
(or the 2026-11-24 file for the delivered keymap).

The rollback file is a rebuild, not a byte-for-byte dump of the shipped firmware. Before the
2026-12-04 flash, each half's Vial definition was identical to `keymaps/vial/vial.json` at that
commit; the knob half's keymap matched the source default on 248/248 positions and the trackpad
half's on 247/248 (the difference was the knob click set to Mute, a setting).
