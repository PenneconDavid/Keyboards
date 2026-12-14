# Wired Corne (Keebmaker 42-key) — current firmware and layers

Keebmaker Corne sold as "v4.1"; really two ATmega32U4 Pro Micros (Caterina bootloader), QMK target
`crkbd/rev1`, VIA enabled. Two 128x32 OLEDs (layer cards left, Luna right), TRRS, USB in the left half.

## Firmware (2026-12-14)

| What | File | State |
|---|---|---|
| **On the board** | `crkbd_rev1_keebv2_v4-5_2026-12-14.hex` (sha256 `4c135c7728844abf…`), same file on both halves | Built 2026-12-14 at David's request, after he tested v4-3: the game layers below. 28,250 of 28,672 bytes. **Flashed on both halves 2026-12-14** by Claude at David's request (avrdude, Caterina bootloader; all 28,250 bytes read back and verified on each half). Not yet tried by David. It replaces v4-4 (2026-12-09, `` ` `` on the game layers, never flashed; v4-5 has that key too), which is in git history |
| Before it (go back to this one if v4-5 misbehaves; moves to `fallback/` once David confirms v4-5) | `crkbd_rev1_keebv2_v4-3_2026-12-07.hex` (sha256 `be8915398bf9f509…`), same file on both halves | On the board 2026-12-07 to 2026-12-14. Built 2026-12-07: v4-2 (keymap caught up with the wireless Corne, same OLED graphics) plus `=` on the game layers and the corner exit on every game layer. 28,382 of 28,672 bytes. **Flashed on both halves 2026-12-07** by Claude at David's request with `tools/flash_hex.py`; avrdude read each half back and the new keymap was read from both over VIA. Not yet tried by David |
| **Layer picture** | `layers.png` | Shows v4-5, dark background, one column |
| Fallback | [`fallback/`](fallback/README.md) `crkbd_rev1_keebv2_v4-1_oled-luna-cards-orientation-fix.hex` | On the board from 2026-10-18 to 2026-12-07 (read from both halves before the flash: v4-1's keymap with no VIA edits). Differs from v4-3 in the keys below |
| Live VIA layout | none saved; the 2026-12-14 flash reset VIA to v4-5's keymap | VIA edits override the firmware keymap; flashing a new build resets VIA to that build's keymap. After a live edit in VIA, save an export here as `via-layout-<date>.json` |

![Layers](layers.png)

### What v4-5 changes from v4-3 (David, 2026-12-14; same as the wireless Corne)

Six layers instead of seven: Base, Symbols, Fn, Game WASD, Game ESDF, More.

| Layer | Key | v4-3 | v4-5 (on the board) |
|---|---|---|---|
| ARC, ARC-E | whole layer | overlays on the two game layers | removed; their two entry keys on Fn are empty |
| Game WASD | G key | Alt | G (the ARC mapping; no Alt on this layer) |
| Game ESDF | key above F | R (also on the thumb) | G |
| Game WASD, Game ESDF | right home row | `6 7 8 9 0 =` | `Y U I O P =` |
| Game WASD, Game ESDF | right bottom row | no action | `` ` J K L N T`` |
| Game WASD, Game ESDF | right outer thumb | no action | hold = More |
| More (new) | right half while held | | `6 7 8 9 0` / `F1 F2 F3 F4 F5 -` / `F6 F7 F8 F9 F10 F12` |

The left display keeps showing the WASD or ESDF card while More is held. The two ARC cards are
still in the display art, unused.

### What v4-3 changes from v4-1 (to match the wireless Corne)

| Layer | Key | v4-1 (fallback) | v4-3 |
|---|---|---|---|
| Base | right inner thumb | Del | Space |
| Symbols | top-left corner | Esc | `~` |
| Symbols | top-right corner | Bksp | Del |
| Symbols | bottom-left corner | `~` | Ctrl |
| Symbols | bottom row, C and V keys | no action | `^` and `&` |
| Game WASD, Game ESDF | right of `0` (home row, outer key) | no action | `=` |
| Game layers | leaving | left Esc + top-right corner, or the inner right thumb | both top corners on every game layer (on ESDF also left Esc + top-right corner), or the inner right thumb; 50 ms window as before |

## Flashing

Step by step: [`FLASH-WIRED-CORNE.md`](FLASH-WIRED-CORNE.md) (double-tap reset, a COM port appears
for about 8 seconds, flash each half on its own, never plug TRRS with USB connected), or
`scripts/flash-keebv2.ps1`, which rebuilds from source and flashes, or `tools/flash_hex.py`, which
needs no reset button (used on 2026-12-07).

## Folder

| Path | What it is |
|---|---|
| `crkbd_rev1_keebv2_v4-5_2026-12-14.hex`, `layers.png` | The firmware and its picture |
| `crkbd_rev1_keebv2_v4-3_2026-12-07.hex` | The build before it, until v4-5 is confirmed |
| `FLASH-WIRED-CORNE.md` | Flashing procedure, hardware checklist, rollback |
| `fallback/` | One previous version kept on purpose |
| `tools/render_layers.py` | Redraws `layers.png` from `keyboards/crkbd/keymaps/keebv2/keymap.c` |
| `tools/flash_hex.py` | Flashes one half without the reset button (turns the outer top corner key into a bootloader key over VIA, then avrdude); also saves the live keymap of a half |

Elsewhere: keymap source `keyboards/crkbd/keymaps/keebv2/` (layer table, VIA and OLED notes), OLED
design notes `docs/OLED-GRAPHICS-OPTIONS.md` and `docs/OLED-FIRMWARE-BUILD.md`, build evidence
`docs/builds/wired-corne/`. The old 4-layer VIA build, the October OLED candidates and the 2025-26
VIA exports were removed on 2026-12-06; they are in git at tag `before-cleanup-2026-12-06`.
