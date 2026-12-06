# Ergohaven HPD v2 — current firmware and layers

Ergohaven High Plains Drifter v2 (third-party print, AliExpress item 3256809546963642): 60 keys,
RP2040 in each half, rotary knob on the left half, 38 mm trackball on the right half, Vial-QMK.

## On the keyboard (2026-12-06)

| What | File | State |
|---|---|---|
| **Firmware** | `hpd_v2_pc_tv_v5.uf2` (sha256 `6a8e5a85b84bc9f5…`, keymap `pc_tv_v5`, built 2026-12-04) | On both halves. David tried it in WoW: "The new HPD WoW layer was smooth to play with" (2026-12-06) |
| **Layer picture** | `layers.png` | All seven layers in use, dark background |
| Vial layout | `hpd_v2_pc_tv_v5.vil` | Same as the firmware's built-in layout. Only needed if Vial shows different keys |
| Fallback | [`fallback/`](fallback/README.md) | `pc_tv_v4` (2026-12-04), the build David tried before v5 |

![Layers](layers.png)

Edits made in Vial are stored on the keyboard and are not in the picture.

## How the layers work

- **Base:** QWERTY with a number row. Left thumb, outer to inner: Alt, Hold NUM, Space, Left
  click. Right thumb: arrows. Right-hand bottom keys: Win, Right click. Bottom extras: Hold FN,
  Hold SYM. Knob: volume, press = Mute.
- **FN (hold):** F-keys, media, window snapping, editing; `T` = go to WoW, `W` = WASD, `E` = ESDF,
  `B` = back to Base. Mouse buttons on `J K L`, Scroll on `'` (only while held), `Space` = Reset
  pointer, thumb Down / Up = ball slower / faster. Knob stays volume, press = Play/pause.
- **NUM, SYM (hold):** numpad and navigation; symbols. The knob is the mouse wheel.
- **GAME / WoW:** left thumb, outer to inner: Steer lock, Steer, Space, Left click. Steer = hold
  the right mouse button (the ball turns the character); Steer lock = tap on, tap off. Knob =
  mouse wheel (camera zoom).
- **GAME / WASD, ESDF:** older game layers, knob = mouse wheel.

## Flashing

Vial (app or vial.rocks) cannot flash; it only loads `.vil` layouts. For each half:

1. Unplug it. Hold the **outer key of the top (number) row** of that half (far-left key on the left
   half, far-right key on the right half), plug USB into that half while holding, then let go.
2. A drive named `RPI-RP2` appears. Copy the `.uf2` onto it and wait for the drive to disappear.

This clears that half's saved settings: the firmware's built-in layout comes back and the
trackball returns to 1600 DPI (FN + thumb Down / Up changes it). Load the `.vil` in Vial only if
the keys do not match the picture.

## Folder

| Path | What it is |
|---|---|
| `hpd_v2_pc_tv_v5.uf2`, `hpd_v2_pc_tv_v5.vil`, `layers.png` | The current firmware, its Vial layout and its picture |
| `SHA256SUMS`, `source-manifest.json` | Hashes, and what the firmware was built from and checked against |
| `fallback/` | One previous version kept on purpose, with its own picture |
| `tools/render_layers.py` | Redraws `layers.png` from the approved layer sheets |
| `tools/review/` | The layer sheets and mapping of the current keymap (`propose_v5.py` draws them), plus the v4 mapping the checks compare against |
| `tools/hpd_v2_gaming.vil`, `tools/hpd-v2-top-down-2026-10-18.jpg` | Inputs of the generator and the board photo |

Elsewhere: keymap source `keyboards/ergohaven/hpd/keymaps/pc_tv_v5/` (generated, do not edit by
hand), build `scripts/build-hpd-v5.ps1` (generate, compile, verify; never flashes), build evidence
`docs/builds/hpd-v2/`. Older versions (v3, the October drafts and proposals) were removed on
2026-12-06; they are in git at tag `before-cleanup-2026-12-06`.

## History

- **2026-10-25:** `pc_tv_v3` mapping approved and built. The layout saved from the keyboard on
  2026-12-04 was Ergohaven's stock layout, so v3 was most likely never actually on the board.
- **2026-12-04:** `pc_tv_v4` flashed: WoW layer with Steer and Steer lock, Scroll only while its
  key is held, Reset pointer, ball speed keys, automatic mouse layer off. It replaced the stock
  firmware, whose automatic mouse layer most likely caused the stuck pointer in WoW.
- **2026-12-04:** `pc_tv_v5` built: Left click on the inner left thumb, Win to the right-hand
  bottom key, knob = mouse wheel outside Base and FN. Flashed and tried by David by 2026-12-06.
