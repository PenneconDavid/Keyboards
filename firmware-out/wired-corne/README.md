# Wired Corne (Keebmaker 42-key) — current firmware and layers

Keebmaker Corne sold as "v4.1"; really two ATmega32U4 Pro Micros (Caterina bootloader), QMK target
`crkbd/rev1`, VIA enabled. Two 128x32 OLEDs (layer cards left, Luna right), TRRS, USB in the left half.

## Firmware (2026-12-15)

| What | File | State |
|---|---|---|
| **On the board** | `crkbd_rev1_keebv2_v4-6_2026-12-15.hex` (sha256 `353c58b7955c669e…`), same file on both halves | Built 2026-12-15 at David's request, his tweaks after trying v4-5 (table below). 28,250 of 28,672 bytes. **Flashed on both halves 2026-12-15** by Claude at David's request (avrdude, Caterina bootloader; all 28,250 bytes read back and verified on each half). **Confirmed by David 2026-12-15** ("All three work") |
| **Layer picture** | `layers.png` | Shows v4-6, dark background, one column |
| Fallback | [`fallback/`](fallback/README.md) `crkbd_rev1_keebv2_v4-5_2026-12-14.hex` | On the board 2026-12-14 to 2026-12-15. v4-3 (2026-12-07) and v4-1 (2026-10-18) are in git history |
| Live VIA layout | none saved; the 2026-12-15 flash reset VIA to v4-6's keymap (the board had v4-5's with no live edits before it) | VIA edits override the firmware keymap; flashing a new build resets VIA to that build's keymap. After a live edit in VIA, save an export here as `via-layout-<date>.json` |

![Layers](layers.png)

### What v4-6 changes from v4-5 (David, 2026-12-15; same as the wireless Corne)

| Layer | Key | v4-5 (fallback) | v4-6 (on the board) |
|---|---|---|---|
| Game WASD, Game ESDF | middle left thumb | H | Tab |
| Game WASD | T key | Tab | H |
| Game ESDF | far-left top key | Tab | H |
| Game WASD, Game ESDF | right top row | `1 2 3 4 5 Esc` | `Y U I O P Esc` (WASD), `Y U I O P Z` (ESDF) |
| Game WASD, Game ESDF | right home row | `Y U I O P =` | `` T J K L ` = `` |
| Game WASD, Game ESDF | right bottom row | `` ` J K L N T`` | `N 1 2 3 4 5` |
| More | right half while held | `6 7 8 9 0` / `F1 F2 F3 F4 F5 -` / `F6 F7 F8 F9 F10 F12` | `F1 F2 F3 F4 F5 F6` / `F7 F8 F9 F10 F11 F12` / `- 6 7 8 9 0` |

### What v4-5 changed from v4-3 (David, 2026-12-14)

Six layers instead of seven: Base, Symbols, Fn, Game WASD, Game ESDF, More.

| Layer | Key | v4-3 | v4-5 |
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

### What v4-3 changed from v4-1 (to match the wireless Corne)

| Layer | Key | v4-1 | v4-3 |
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
| `crkbd_rev1_keebv2_v4-6_2026-12-15.hex`, `layers.png` | The firmware and its picture |
| `FLASH-WIRED-CORNE.md` | Flashing procedure, hardware checklist, rollback |
| `fallback/` | One previous version kept on purpose |
| `tools/render_layers.py` | Redraws `layers.png` from `keyboards/crkbd/keymaps/keebv2/keymap.c` |
| `tools/flash_hex.py` | Flashes one half without the reset button (turns the outer top corner key into a bootloader key over VIA, then avrdude); also saves the live keymap of a half |

Elsewhere: keymap source `keyboards/crkbd/keymaps/keebv2/` (layer table, VIA and OLED notes), OLED
design notes `docs/OLED-GRAPHICS-OPTIONS.md` and `docs/OLED-FIRMWARE-BUILD.md`, build evidence
`docs/builds/wired-corne/`. The old 4-layer VIA build, the October OLED candidates and the 2025-26
VIA exports were removed on 2026-12-06; they are in git at tag `before-cleanup-2026-12-06`.
