# Wired Corne (Keebmaker 42-key) — current firmware and layers

Keebmaker Corne sold as "v4.1"; really two ATmega32U4 Pro Micros (Caterina bootloader), QMK target
`crkbd/rev1`, VIA enabled. Two 128x32 OLEDs (layer cards left, Luna right), TRRS, USB in the left half.

## Firmware (2026-12-09)

| What | File | State |
|---|---|---|
| **Built, not flashed** | `crkbd_rev1_keebv2_v4-4_2026-12-09.hex` (sha256 `4e147ebac6f520e1…`), same file for both halves | Built 2026-12-09 at David's request: v4-3 plus `` ` `` (his auto-run key in WoW) on the inner key of the right bottom row on Game WASD and Game ESDF, where there was no action. 28,382 of 28,672 bytes, same as v4-3. **Not flashed.** The same key can be set in VIA without flashing |
| **On the board** | `crkbd_rev1_keebv2_v4-3_2026-12-07.hex` (sha256 `be8915398bf9f509…`), same file on both halves | Built 2026-12-07: v4-2 (keymap caught up with the wireless Corne, same OLED graphics) plus `=` on the game layers and the corner exit on every game layer. 28,382 of 28,672 bytes. **Flashed on both halves 2026-12-07** by Claude at David's request with `tools/flash_hex.py`; avrdude read each half back and the new keymap was read from both over VIA. Not yet tried by David |
| **Layer picture** | `layers.png` | Shows v4-4 (one key more than the board has today), dark background |
| Fallback | [`fallback/`](fallback/README.md) `crkbd_rev1_keebv2_v4-1_oled-luna-cards-orientation-fix.hex` | On the board from 2026-10-18 to 2026-12-07 (read from both halves before the flash: v4-1's keymap with no VIA edits). Differs from v4-3 in the keys below |
| Live VIA layout | none saved; the flash reset VIA to v4-3's keymap | VIA edits override the firmware keymap; flashing a new build resets VIA to that build's keymap. After a live edit in VIA, save an export here as `via-layout-<date>.json` |

![Layers](layers.png)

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
| `crkbd_rev1_keebv2_v4-3_2026-12-07.hex`, `layers.png` | The firmware and its picture |
| `FLASH-WIRED-CORNE.md` | Flashing procedure, hardware checklist, rollback |
| `fallback/` | One previous version kept on purpose |
| `tools/render_layers.py` | Redraws `layers.png` from `keyboards/crkbd/keymaps/keebv2/keymap.c` |
| `tools/flash_hex.py` | Flashes one half without the reset button (turns the outer top corner key into a bootloader key over VIA, then avrdude); also saves the live keymap of a half |

Elsewhere: keymap source `keyboards/crkbd/keymaps/keebv2/` (layer table, VIA and OLED notes), OLED
design notes `docs/OLED-GRAPHICS-OPTIONS.md` and `docs/OLED-FIRMWARE-BUILD.md`, build evidence
`docs/builds/wired-corne/`. The old 4-layer VIA build, the October OLED candidates and the 2025-26
VIA exports were removed on 2026-12-06; they are in git at tag `before-cleanup-2026-12-06`.
