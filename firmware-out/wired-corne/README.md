# Wired Corne (Keebmaker 42-key) — current firmware and layers

Keebmaker Corne sold as "v4.1"; really two ATmega32U4 Pro Micros (Caterina bootloader), QMK target
`crkbd/rev1`, VIA enabled. Two 128x32 OLEDs (layer cards left, Luna right), TRRS, USB in the left half.

## Firmware (2026-12-06)

| What | File | State |
|---|---|---|
| **Firmware to use** | `crkbd_rev1_keebv2_v4-2_2026-12-04.hex` (sha256 `e55c25512dc0b6d9…`), same file on both halves | Built 2026-12-04: keymap caught up with the wireless Corne, same OLED graphics. 28,374 of 28,672 bytes. **Not recorded as flashed** |
| **Layer picture** | `layers.png` | Shows this firmware, dark background |
| On the board, as last recorded | [`fallback/`](fallback/README.md) `crkbd_rev1_keebv2_v4-1_oled-luna-cards-orientation-fix.hex` | Flashed and approved 2026-10-18. Differs from v4-2 in five keys (below). Stays as the fallback once v4-2 is on the board |
| Live VIA layout | none saved | VIA edits override the firmware keymap; flashing a new build resets VIA to that build's keymap. After flashing, save a VIA export here as `via-layout-<date>.json` |

![Layers](layers.png)

### The five keys v4-2 changes (to match the wireless Corne)

| Layer | Key | v4-1 (fallback) | v4-2 |
|---|---|---|---|
| Base | right inner thumb | Del | Space |
| Symbols | top-left corner | Esc | `~` |
| Symbols | top-right corner | Bksp | Del |
| Symbols | bottom-left corner | `~` | Ctrl |
| Symbols | bottom row, C and V keys | no action | `^` and `&` |

## Flashing

Step by step: [`FLASH-WIRED-CORNE.md`](FLASH-WIRED-CORNE.md) (double-tap reset, a COM port appears
for about 8 seconds, flash each half on its own, never plug TRRS with USB connected), or
`scripts/flash-keebv2.ps1`, which rebuilds from source and flashes.

## Folder

| Path | What it is |
|---|---|
| `crkbd_rev1_keebv2_v4-2_2026-12-04.hex`, `layers.png` | The firmware and its picture |
| `FLASH-WIRED-CORNE.md` | Flashing procedure, hardware checklist, rollback |
| `fallback/` | One previous version kept on purpose |
| `tools/render_layers.py` | Redraws `layers.png` from `keyboards/crkbd/keymaps/keebv2/keymap.c` |

Elsewhere: keymap source `keyboards/crkbd/keymaps/keebv2/` (layer table, VIA and OLED notes), OLED
design notes `docs/OLED-GRAPHICS-OPTIONS.md` and `docs/OLED-FIRMWARE-BUILD.md`, build evidence
`docs/builds/wired-corne/`. The old 4-layer VIA build, the October OLED candidates and the 2025-26
VIA exports were removed on 2026-12-06; they are in git at tag `before-cleanup-2026-12-06`.
