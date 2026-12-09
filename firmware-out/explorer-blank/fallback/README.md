# Explorer Keyboard Blank fallback

Kept on purpose: the build that was on the keyboard before the tap-then-drag firmware. David
confirmed the tap-then-drag firmware on 2026-12-09 ("tested out the explorer board and it's
good"), so the factory firmware and its files left this folder that day. They are in git at
commit `33ef293` (`rollback_4layer_389bacfa_unmodified.uf2`, `explorer_keymap_4layer_2026-11-24.py`
and the two `backup-*.json` files), and the factory firmware can be rebuilt from the vendor
source at `389bacfa`.

## The 2026-12-04 build (on the keyboard 2026-12-04 to 2026-12-06)

| File | What it is |
|---|---|
| `explorer_6layer_trackpad-keys_389bacfa.uf2` (sha256 `92a96143cdff11c9…`) | Keymap `dave` of 2026-11-24: six layers, trackpad speed and touch keys, the trackpad chip's own taps (corner tap = right click). Flashed 2026-12-04 |
| `explorer_keymap_2026-12-04.py` | Its layout tool and the layout David used from 2026-12-04 (WoW on Fn + `.`, single-key Exit on the inner right thumb, no Steer keys) |
| `layers.png` | Its picture |

To go back to it: flash the UF2 to both halves with `python ..\flash_uf2.py explorer_6layer_trackpad-keys_389bacfa.uf2`
(see "Flashing" in `../README.md`), then on the trackpad half, from this folder:
`python explorer_keymap_2026-12-04.py apply`.
