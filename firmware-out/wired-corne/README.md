# Wired Corne (Keebmaker 42-key) — current firmware and layers

Keebmaker Corne sold as "v4.1"; really two ATmega32U4 Pro Micros (Caterina bootloader), QMK target
`crkbd/rev1`, VIA enabled. Two 128x32 OLEDs (layer cards left, Luna right), TRRS, USB in the left half.

## Status (2026-12-04)

| What | State |
|---|---|
| Firmware on both halves | `crkbd_rev1_keebv2_v4-1_oled-luna-cards-orientation-fix.hex` in this folder (sha256 `aaa194d120bc0775…`). Flashed and approved by David on hardware 2026-10-18. Its keymap is five keys behind the wireless Corne (table below) |
| **Next firmware, built, not flashed** | `crkbd_rev1_keebv2_v4-2_2026-12-04.hex` in this folder (sha256 `e55c25512dc0b6d9…`): same OLED graphics, keymap caught up with the wireless Corne. 28,374 of 28,672 bytes (298 free). Not yet tried on hardware |
| Keymap source | `keebv2`, seven layers, matching the wireless Corne's ZMK keymap as it stands today (last wireless change 2026-10-21) |
| Picture below | Shows the **next** firmware (v4-2). Until it is flashed, the board differs in the five keys listed below |
| Live VIA layout | Not exported since the 2026-10-18 flash. VIA edits made on the board override the firmware keymap, and flashing a new build resets VIA to that build's keymap, so export from VIA first if anything was changed there |
| Rollback | `known-good/wired-corne/crkbd_rev1_dave_via.hex` (the old 4-layer build; matching VIA layout `layouts/via/crkbd.layout.2026-05-10.json`) |

![Layers](layers.png)

## What v4-2 changes (caught up with the wireless Corne, 2026-12-04)

The wireless keymap changed on 2026-10-19 to 2026-10-21. v4-2 ports those five keys; nothing else
in the keymap or the OLED code changed.

| Layer | Key | On the board now (v4-1) | v4-2, same as wireless |
|---|---|---|---|
| Base | right inner thumb | Del | Space |
| Symbols | top-left corner | Esc | `~` |
| Symbols | top-right corner | Bksp | Del |
| Symbols | bottom-left corner | `~` | Ctrl |
| Symbols | bottom row, C and V keys | no action | `^` and `&` |

To put it on the board: follow `FLASH-WIRED-CORNE.md` with the v4-2 file on both halves (or run
`scripts/flash-keebv2.ps1`, which rebuilds and flashes). Afterwards move the v4-1 file to
`previous/`, update the Status table and save a VIA export to `layouts/via/`.

## Files

| File | What it is |
|---|---|
| `crkbd_rev1_keebv2_v4-2_2026-12-04.hex` | The firmware to flash next, same file on both halves (built 2026-12-04, not flashed) |
| `crkbd_rev1_keebv2_v4-1_oled-luna-cards-orientation-fix.hex` | What is on the board today; the fallback if v4-2 misbehaves |
| `layers.png`, `render_layers.py` | Layer picture (dark background), drawn from `keymap.c` (so it shows v4-2) |
| `FLASH-WIRED-CORNE.md` | Flashing procedure, hardware checklist, rollback |
| `OLED-GRAPHICS-OPTIONS.md` | The OLED options that were considered and the flash budget |
| `previous/crkbd_rev1_keebv2_v4-1.hex` | Superseded build of 2026-10-17 (same keymap, earlier OLED graphics) |

Elsewhere in the repo: keymap source `keyboards/crkbd/keymaps/keebv2/` (its README has the layer
table and the VIA and OLED notes), build and flash script `scripts/flash-keebv2.ps1`, build
evidence `docs/builds/wired-corne/2026-10-18/` and `docs/OLED-FIRMWARE-BUILD.md`.
