# explorerkb/blank keymap `dave`

Keymap for the DreaM117er Explorer Keyboard Blank (RP2040). It is the upstream `keymaps/vial` at
`DreaM117er/vial-qmk` commit `389bacfa` with these additions:

- `config.h`: `DYNAMIC_KEYMAP_LAYER_COUNT 6` (the shipped firmware has 4); since 2026-12-06 the
  trackpad in absolute mode with `CIRQUE_PINNACLE_TAP_DRAG_ENABLE` (tap-then-drag), and the chip's
  corner tap off; since 2026-12-07 circular scroll off, 16-bit pointer reports and
  `CIRQUE_PINNACLE_TRACK_BY_TOUCH` (no freeze at the pad's low edges); since 2026-12-09 the
  scroll strip's side and the sizes of the corner and the strip.
- `vial.json`: `customKeycodes` for the trackpad keys, Steer lock, Drag lock and (2026-12-09) TP Corner.
- `keymap.c`: trackpad code (pointer speed, touch sensitivity, sniper, tap toggle) saved in the
  user EEPROM word; since 2026-12-06 also Steer lock, Drag lock, scrolling while Fn is held, and
  leaving the game layers with both top corners; since 2026-12-09 the right-click corner (which
  corner, saved, moved by TP Corner) and scrolling on Base for strokes along the right edge.
- `cirque-tap-drag.patch`: the tap-then-drag, double-tap and edge-freeze code in the trackpad driver,
  and since 2026-12-09 the corner tap (button 2) and the edge-strip detection
  (three files outside the keymap). Apply it to the build tree with `git apply` before building.

The default layers in `keymap.c` are the upstream ones. The layout actually in use is written over
USB by `firmware-out/explorer-blank/explorer_keymap.py`; build, flash and rollback steps are in
`firmware-out/explorer-blank/README.md`.

These files, with the patch applied, are what `explorer_corner-tap-edge-scroll_2026-12-09.uf2` was
built from (2026-12-09; not flashed). The version behind `explorer_tap-drag-steer_2026-12-07.uf2`,
the firmware on the keyboard, is in git at commit `d05fc88`. The 2026-11-24 version (the firmware in `fallback/`) is in git history.
