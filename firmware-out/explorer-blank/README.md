# Explorer Keyboard Blank — six-layer firmware and layout

DreaM117er "Explorer Keyboard Blank": wired 4x6 split from AliExpress (Lucky Boy Store, item
3256810087034371), RP2040 in each half, Vial-QMK. Right half carries the 40 mm Cirque trackpad,
left half the rotary knob. USB `FEED:0000`, serial `vial:f64c2b3c`, Vial UID `39bf389fc8bdefa0`.

## Status (2026-12-04)

| What | State |
|---|---|
| Firmware on both halves | `explorer_6layer_trackpad-keys_389bacfa.uf2` (sha256 `92a96143cdff11c9…`), flashed 2026-12-04, trackpad half first, knob half second |
| Layout on the trackpad half | The five layers below, written by `explorer_keymap.py apply`, 245/245 keys verified by readback |
| Hardware test | David, 2026-12-04, halves joined: "All works" (keys, knob, pointer-speed keys). Whether the touch-sensitivity keys were tried was not recorded |
| Factory firmware | No longer on the board. Way back: `rollback_4layer_389bacfa_unmodified.uf2` (see "Rolling back") |

![Layers](layers.png)

## Rules for this board

- **USB goes in the trackpad (right) half.** The firmware is `MASTER_RIGHT`: whichever half has USB
  acts as the right half, and the layout is read from that half's storage. The knob half holds the
  firmware-default keymap, which is unused while it is the TRRS slave.
- Unplug USB before connecting or disconnecting the TRRS cable.
- Use a direct motherboard port. On the Genesys USB hub the board dropped off the bus (2026-11-23);
  the exact cause (hub, cable or TRRS seating) was never isolated.
- **A firmware flash resets the stored keymap.** Run `explorer_keymap.py apply` afterwards.

## Layout

Mirrors the Eyelash Corne keymap v4.1 (`ZmkConfig/config/eyelash_corne.keymap`), adapted to the extra
row. Source of truth: `LAYOUT` in `explorer_keymap.py`; `render_layers.py` redraws `layers.png` from it.

- **0 Base:** QWERTY. Left Shift is a tap dance (double tap = Caps Lock). Bottom row: right click,
  left click, Alt, Win, Bksp (hold = Fn), Space (hold = Symbols) | Space, Enter, arrows.
- **1 Symbols** (hold left Space): symbols left, numpad right.
- **2 Fn** (hold Bksp): F-keys and media left, navigation right. `Fn + ,` = ARC, `Fn + .` = WoW.
  `Fn + Down / Up` = pointer speed slower / faster. `Fn + /` and `Fn + Tab` = touch sensitivity − / +.
- **3 WoW:** left half shifted down one row with 1–5 on top; right half passes through to Base.
  Inner right thumb key exits.
- **4 ARC:** left half is the Corne ARC layer (Esc Q W E M Tab / Shift A S D F G / Ctrl Z X C V B),
  thumbs R H Space, Alt on the outer corner; right half 1–5, 6–0, Esc. Inner right thumb key exits.
- **5:** empty spare.
- **Knob:** volume, press = mute. Scroll wheel on layers 1 and 2. The scroll direction was a guess
  (the turn that raises volume scrolls down); swap the pair in `ENCODERS` to reverse it.

## Trackpad keys

Custom keycodes added by keymap `dave`; in Vial they are under "User".

| Key | Code | Effect | Placed |
|---|---|---|---|
| TP Faster / TP Slower | `0x7E00` / `0x7E01` | Pointer speed, 10 steps (Cirque scale 512 to 4096; stock 1024 is step 3), saved | Fn + Up / Down |
| TP Touch+ / TP Touch− | `0x7E04` / `0x7E05` | Touch sensitivity (sensor ADC attenuation 4X to 1X; stock 2X), saved. One step above stock; too high can cause phantom touches | Fn + Tab / `/` |
| TP Sniper | `0x7E02` | Hold: pointer at quarter speed | not placed |
| TP Tap | `0x7E03` | Toggle tap-to-click, saved | not placed (David did not want it) |

Everything else about the trackpad is the stock configuration (relative mode, curved overlay,
tap enabled, 270° rotation).

## Files

| File | What it is |
|---|---|
| `explorer_6layer_trackpad-keys_389bacfa.uf2` | Firmware on both halves: keymap `dave`, 6 layers + trackpad keys |
| `rollback_4layer_389bacfa_unmodified.uf2` | Unmodified rebuild of the shipped firmware (keymap `vial`, 4 layers) |
| `SHA256SUMS` | Hashes of the two UF2 files |
| `explorer_keymap.py` | Layout source of truth and tool: `backup <file>`, `apply`, `verify`, `restore <file>` over raw HID. Needs the six-layer firmware |
| `explorer_keymap_4layer_2026-11-24.py` | The same tool as used on the factory firmware (4 layers) |
| `flash_uf2.py` | Flashes the half on USB (see "Flashing") |
| `compare_factory.py` | Compares a keyboard's Vial definition and a keymap backup against the source tree |
| `render_layers.py`, `layers.png` | Layer picture (dark background) |
| `backup-2026-11-24-before-corne-layout.json` | Trackpad half as delivered (factory keymap, knob set to volume/mute) |
| `backup-2026-12-04-before-6layer-flash.json` | Trackpad half, four-layer layout, just before the flash |
| `backup-2026-12-04-knob-half-before-flash.json` | Knob half, pure factory keymap, just before its flash |
| `backup-2026-12-04-6layer-applied.json` | Trackpad half after the six-layer layout was applied |

The Python tools need the `hid` module with `libhidapi-0.dll` from QMK MSYS (they add
`C:\Program Files\QMK_MSYS\mingw64\bin` to the DLL path themselves). Close Vial first.

## Flashing

The firmware is built `VIAL_INSECURE`, which leaves out the USB "jump to bootloader" command, so the
bootloader is entered from the keyboard:

1. Plug USB into the half to flash, alone (TRRS disconnected).
2. `python flash_uf2.py <file.uf2>` — it puts a bootloader key on the outer bottom-row corner key of
   that half (bottom-right on the trackpad half, bottom-left on the knob half) and waits.
3. Press that key (or double-tap the reset button). The script copies the UF2 to the `RPI-RP2` drive
   and checks the keyboard comes back.
4. On the trackpad half: `python explorer_keymap.py apply`.

The RP2040 bootloader is in ROM, so a bad flash cannot brick a half.

## Rolling back

Flash `rollback_4layer_389bacfa_unmodified.uf2` to both halves as above, then on the trackpad half
`python explorer_keymap_4layer_2026-11-24.py restore backup-2026-12-04-before-6layer-flash.json`
(or `backup-2026-11-24-before-corne-layout.json` for the delivered keymap).

The rollback file is a rebuild, not a byte-for-byte dump of the shipped firmware. Evidence that it
matches: before flashing, each half's Vial definition was identical to `keymaps/vial/vial.json` at
that commit; the knob half's keymap matched the source default on 248/248 positions and the trackpad
half's on 247/248 (the difference was the knob click set to Mute, a setting).

## Source and build

- Upstream: `DreaM117er/vial-qmk`, branch `vial`, commit `389bacfa8bb3c2f1d8caf52d9d0616f2b70b7d26`
  (2024-11-23, "fix fm code"). The shipped firmware matches this commit. **Do not build from HEAD:**
  it targets different hardware settings (split serial pin GP0 instead of GP1, azoteq trackpad driver).
  The published stock release (`explorerkb_blank_241108_mcu_rp2040_vial.uf2`) is an older build.
- Keymap source: `keyboards/explorerkb/blank/keymaps/dave/` in this repo. It is `keymaps/vial` plus
  `DYNAMIC_KEYMAP_LAYER_COUNT 6`, the `customKeycodes` in `vial.json`, and the trackpad code at the
  top of `keymap.c`.
- Local build tree: `Hardware\vial-qmk-explorer` (checkout at the commit above, with the submodules
  `lib/chibios`, `lib/chibios-contrib`, `lib/pico-sdk`, `lib/printf`, `lib/lufa`). Copy the keymap
  folder into it, then from PowerShell with QMK MSYS on PATH (`MSYSTEM=MINGW64`, `CHERE_INVOKING=1`):

  ```
  bash.exe -lc 'cd /c/Users/dseib/Documents/Projects/Hardware/vial-qmk-explorer && make explorerkb/blank/mcu/rp2040:dave SKIP_GIT=yes'
  ```

- Matrix for raw-HID work: 10 rows x 7 columns; left half rows 1–4, right half rows 6–9, column 0 is
  the outer column on each side; knob click is row 4, column 6; the knob is encoder 0.
