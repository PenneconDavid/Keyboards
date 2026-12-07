# Explorer Keyboard Blank fallback

Kept on purpose. Until David confirms the tap-then-drag firmware (2026-12-06 build flashed, its
2026-12-07 fix pending) this folder holds two things: the build that was on the keyboard before
it, and the factory firmware. Once the new build is
confirmed, the factory files are deleted (they stay in git) and the 2026-12-04 build is the one
fallback.

## The 2026-12-04 build (on the keyboard 2026-12-04 to 2026-12-06)

| File | What it is |
|---|---|
| `explorer_6layer_trackpad-keys_389bacfa.uf2` (sha256 `92a96143cdff11c9…`) | Keymap `dave` of 2026-11-24: six layers, trackpad speed and touch keys, the trackpad chip's own taps (corner tap = right click). Flashed 2026-12-04 |
| `explorer_keymap_2026-12-04.py` | Its layout tool and the layout David used from 2026-12-04 (WoW on Fn + `.`, single-key Exit on the inner right thumb, no Steer keys) |
| `layers.png` | Its picture |

To go back to it: flash the UF2 to both halves with `python ..\flash_uf2.py explorer_6layer_trackpad-keys_389bacfa.uf2`
(see "Flashing" in `../README.md`), then on the trackpad half, from this folder:
`python explorer_keymap_2026-12-04.py apply`.

## Factory firmware (to be removed once the new build is confirmed)

| File | What it is |
|---|---|
| `rollback_4layer_389bacfa_unmodified.uf2` (sha256 `d8eb37eafd2da354…`) | Unmodified rebuild of the shipped firmware (DreaM117er vial-qmk `389bacfa`, keymap `vial`, 4 layers) |
| `explorer_keymap_4layer_2026-11-24.py` | The keymap tool for the four-layer firmware (`backup`, `apply`, `verify`, `restore`) |
| `backup-2026-11-24-before-corne-layout.json` | The trackpad half's keymap as delivered (factory keymap, knob set to volume/mute) |
| `backup-2026-12-04-before-6layer-flash.json` | The four-layer Corne-style layout used from 2026-11-24 to 2026-12-04 |

To roll back to it: flash `rollback_4layer_389bacfa_unmodified.uf2` to both halves, then from this
folder: `python explorer_keymap_4layer_2026-11-24.py restore backup-2026-12-04-before-6layer-flash.json`
(or the 2026-11-24 file for the delivered keymap). The rollback file is a rebuild, not a
byte-for-byte dump of the shipped firmware; it can be rebuilt from the vendor source at `389bacfa`.
