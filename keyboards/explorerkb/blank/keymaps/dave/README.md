# explorerkb/blank keymap `dave`

Keymap for the DreaM117er Explorer Keyboard Blank (RP2040). It is the upstream `keymaps/vial` at
`DreaM117er/vial-qmk` commit `389bacfa` with three additions:

- `config.h`: `DYNAMIC_KEYMAP_LAYER_COUNT 6` (the shipped firmware has 4).
- `vial.json`: `customKeycodes` for the trackpad keys.
- `keymap.c`: trackpad code (pointer speed, touch sensitivity, sniper, tap toggle), saved in the
  user EEPROM word.

The default layers in `keymap.c` are the upstream ones. The layout actually in use is written over
USB by `firmware-out/explorer-blank/explorer_keymap.py`; build, flash and rollback steps are in
`firmware-out/explorer-blank/README.md`.

These files are byte-identical to the ones the flashed UF2 was built from (2026-11-24).
