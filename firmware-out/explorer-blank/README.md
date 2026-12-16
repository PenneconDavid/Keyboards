# Explorer Keyboard Blank — firmware and layout

DreaM117er "Explorer Keyboard Blank": wired 4x6 split from AliExpress (Lucky Boy Store, item
3256810087034371), RP2040 in each half, Vial-QMK. Right half carries the 40 mm Cirque trackpad,
left half the rotary knob. USB `FEED:0000`, serial `vial:f64c2b3c`, Vial UID `39bf389fc8bdefa0`.

## Status (2026-12-09)

| What | File | State |
|---|---|---|
| **On the keyboard** | `explorer_corner-tap-edge-scroll_2026-12-09.uf2` (sha256 `9d08817abd1110aa…`), both halves | Built 2026-12-09 at David's request, zero warnings: the 2026-12-07 build plus the corner tap for right click (every layer), a scroll strip on the right edge of the trackpad (Base only) and a key that moves the right-click corner (see "Trackpad"). **Flashed on both halves 2026-12-09** by Claude at David's request (knob half, then trackpad half; each came back on USB with 6 layers). **Not yet tried by David: the corner tap, the scroll strip and the corner key have never been used on the pad** |
| Before it (go back to this one if the new build misbehaves) | `explorer_tap-drag-steer_2026-12-07.uf2` (sha256 `7ff464aed993fdb0…`), both halves | Built 2026-12-07, zero warnings: the 2026-12-06 build plus three pointer fixes (see "Trackpad"). On the keyboard 2026-12-08 to 2026-12-09. **Confirmed by David 2026-12-09:** "tested out the explorer board and it's good". He misses a way to right-click from the trackpad hand, in WoW and in general (the corner tap went with the 2026-12-06 build); options proposed that day, nothing changed yet. A rebuild on 2026-12-08 differed from this file only in the build-date stamp |
| Before it | The 2026-12-06 build (not kept; same keys) | On the keyboard 2026-12-06 to 2026-12-08. David, 2026-12-07: tap-then-drag and Fn scrolling "worked fine", but the pointer "sometimes just stops" crossing the screen or near the pad edge, worse with Speed+ |
| **Layout** | `explorer_keymap.py` (the `LAYOUT` in it) | The file holds the **2026-12-15 layout**: layer 4 is called Game and has the Cornes' game right half, and layer 5 is More (F1-F12, `-`, 6-0 while its key is held). **Written to the trackpad half 2026-12-15** by Claude at David's request (294/294 keys, knob and tap dance read back; no new firmware). **Confirmed by David 2026-12-15** ("All three work"). The 2026-12-14 version of it was never in use: it was written to the knob half by mistake (see "Rules for this board"). The layout before it, the 2026-12-09 layout, was the 2026-12-06 layout plus `` ` `` on WoW (David's auto-run key) and the right-click corner key on Fn. **Written to the keyboard after the 2026-12-09 flash** (245/245 keys verified; the two new keys read back). Pointer speed, touch and the right-click corner are at their defaults (corner: top right) until David sets them. On the 2026-12-07 build the same layout works; its corner key does nothing there. A flash resets the layout, pointer speed and touch: run `apply` after every flash (not on the fallback firmware, where Steer lock and Drag lock do nothing) |
| **Layer picture** | `layers.png` | The 2026-12-15 layout (on the keyboard), drawn from `explorer_keymap.py` |
| Fallback | [`fallback/`](fallback/README.md) `explorer_6layer_trackpad-keys_389bacfa.uf2` with the 2026-12-04 layout | On the board 2026-12-04 to 2026-12-06. David, 2026-12-04: "All works"; 2026-12-06: "wasn't bad to play with" (WoW). Flash it back if the new build misbehaves |

The factory firmware stays in `fallback/` for good (David, 2026-12-09: "it may be helpful to have stored").

## Rules for this board

- **USB goes in the trackpad (right) half.** The firmware is `MASTER_RIGHT`: whichever half has USB
  acts as the right half, and the layout is read from that half's storage. The knob half holds its own
  keymap, which is unused while it is the TRRS slave.
- **Writing the layout with USB in the knob half looks like it worked but changes nothing in use.**
  It happened on 2026-12-14: `apply` verified 294/294 keys, in the knob half. Run `backup` first: the
  trackpad half reports about 200 assigned positions and 1 tap dance. The knob half held the
  firmware defaults until then (120 positions, no tap dance) and now holds the 2026-12-14 layout,
  so the surest check is the cable: USB in the half with the trackpad.
- Unplug USB before connecting or disconnecting the TRRS cable.
- Use a direct motherboard port. On the Genesys USB hub the board dropped off the bus (2026-11-23);
  the exact cause (hub, cable or TRRS seating) was never isolated.
- **A firmware flash resets the stored keymap and the saved trackpad speed / touch settings.** Run
  `explorer_keymap.py apply` afterwards and set the speed again with Fn + Down / Up.

## Layout (2026-12-09)

Follows [LAYOUT-PREFERENCES.md](../../LAYOUT-PREFERENCES.md); the typing layers mirror the Eyelash
Corne keymap v4.1 (`ZmkConfig/config/eyelash_corne.keymap`), adapted to the extra row. Source of
truth: `LAYOUT` in `explorer_keymap.py`; `tools/render_layers.py` redraws `layers.png` from it.

- **0 Base:** QWERTY. Left Shift is a tap dance (double tap = Caps Lock). Bottom row: right click,
  left click, Alt, Win, Bksp (hold = Fn), Space (hold = Symbols) | Space, Enter, arrows.
- **1 Symbols** (hold left Space): symbols left, numpad right.
- **2 Fn** (hold Bksp): F-keys and media left, navigation right. **While Fn is held, sliding on the
  trackpad scrolls** (finger up = scroll up). `Fn + T` = WoW, `Fn + ,` = Game, `Fn + .` = F6.
  `Fn + Left click key` = Drag lock. `Fn + Down / Up` = pointer speed slower / faster.
  `Fn + /` and `Fn + Tab` = touch sensitivity − / +. `Fn + →` (bottom-right corner key) = move
  the trackpad's right-click corner (2026-12-09).
- **3 WoW** (`Fn + T`): left half shifted down one row with 1–5 on top; bottom-left row Ctrl, Z, X,
  Steer lock, Steer (hold = Right click held), Space, as on the HPD. Right half passes through to
  Base except its thumb row: C, Enter, B, V, Num Lock, PrtSc, and (2026-12-09) `` ` `` on the inner
  key of the row above it, where N is on Base: David's auto-run key in WoW, the same key as on the
  Cornes. Knob = scroll wheel.
- **4 Game** (`Fn + ,`; called ARC until 2026-12-14): left half is the Cornes' Game WASD layer (Esc
  Q W E M H / Shift A S D F G / Ctrl Z X C V B), thumbs R Tab Space, Alt on the outer corner.
  Right half as on the Cornes: `Y U I O P Esc` / `` T J K L ` = `` / `N 1 2 3 4 5`, bottom row
  Enter and More (hold). Knob = volume.
- **5 More** (in Game, hold the third key of the right bottom row): the right half becomes
  `F1 F2 F3 F4 F5 F6` / `F7 F8 F9 F10 F11 F12` / `- 6 7 8 9 0`.
- **Leaving WoW or Game:** press both top outer corner keys together (top-left Esc + top-right). The
  first of the two is sent as a normal key, the second is not. No single-key exit.
- **Knob:** volume on Base, Game and More, scroll wheel on Symbols, Fn and WoW; press = mute. The scroll
  direction was a guess (the turn that raises volume scrolls down); swap the pair in `ENCODERS`.

## Trackpad

- **Tap = click. Tap, then touch again within 0.2 s and slide = drag; lift to drop. Tap twice =
  double click.** The firmware reads finger positions (Cirque absolute mode) and does this itself;
  the chip's own corner tap for right-click went with the 2026-12-06 build.
- **Since the 2026-12-09 build (not yet tried): a tap in the top-right corner = right click**, on every
  layer. Tap there, then touch again and slide = drag with the right button (in WoW: steer). The
  corner is the part of the pad more than 55 % of the radius out along the diagonal, about 9 mm
  deep. `Fn + →` moves it: top right, bottom right, bottom left, top left, saved. The chip's old
  corner was fixed in the sensor's own frame, which on this board (pad turned 270°) is most
  likely the bottom right as David sees it; that is why the corner can be moved.
- **Since the 2026-12-09 build (not yet tried): on Base, a stroke that starts on the right edge of the pad and runs
  along it scrolls** (finger up = scroll up, same speed as Fn scrolling). The strip is the part
  more than 65 % of the radius out to the right, about 7 mm wide. A stroke that starts there but
  heads across the pad moves the pointer as usual (decided over the first 1.5 mm). A tap in the
  strip is still a click. Not on the other layers. Both sizes are in the keymap's `config.h`.
- Curved overlay, 270° rotation, as stock.
- Pointer fixes in the 2026-12-07 build, for the stops David saw on the 2026-12-06 build:
  circular scroll is off (absolute mode had switched it on: a stroke starting in the outer third
  of the pad held the pointer still, and moving along the rim scrolled); pointer reports are
  16-bit (8-bit ones dropped everything past 127 steps per 10 ms, sooner at each Speed+ step); the
  pointer no longer freezes while the finger is in the low-X / low-Y margin of the pad.
- **Touch+ / Touch−** set how much the sensor amplifies the finger through the dome. Too low: the
  pad loses the finger for a moment (stops, skips). Too high: phantom touches. A flash resets it
  to the middle (2X); try one Touch+ if the pointer still drops out in the middle of the pad.

Custom keycodes added by keymap `dave`; in Vial they are under "User".

| Key | Code | Effect | Placed |
|---|---|---|---|
| TP Faster / TP Slower | `0x7E00` / `0x7E01` | Pointer speed, 10 steps (Cirque scale 512 to 4096; 1024 is step 3, the default), saved | Fn + Up / Down |
| TP Touch+ / TP Touch− | `0x7E04` / `0x7E05` | Touch sensitivity (sensor ADC attenuation 4X to 1X; stock 2X), saved. Too high can cause phantom touches | Fn + Tab / `/` |
| Steer lock | `0x7E06` | Tap: right button stays down. Tap again, press Steer, or leave WoW: let go | WoW, bottom-left row |
| Drag lock | `0x7E07` | Tap: left button stays down. Tap again or press a click key: let go | Fn + Left click key |
| TP Corner | `0x7E08` | Moves the right-click corner of the trackpad one step: top right, bottom right, bottom left, top left; saved. Needs the 2026-12-09 build | Fn + → (bottom-right corner key) |
| TP Sniper | `0x7E02` | Hold: pointer at quarter speed | not placed (David rarely uses one) |
| TP Tap | `0x7E03` | Toggle tap-to-click, saved | not placed |

## Folder

| Path | What it is |
|---|---|
| `explorer_corner-tap-edge-scroll_2026-12-09.uf2` | The firmware on the keyboard: keymap `dave` of 2026-12-09 (corner tap, edge scroll strip, corner key) |
| `explorer_tap-drag-steer_2026-12-07.uf2` | The build before it, confirmed by David. Stays here until he confirms the 2026-12-09 build, then it becomes the fallback |
| `explorer_keymap.py` | Layout source of truth and tool: `backup <file>`, `apply`, `verify`, `restore <file>` over raw HID. Needs this firmware |
| `flash_uf2.py` | Flashes the half on USB (see "Flashing") |
| `layers.png` | Layer picture (dark background) |
| `SHA256SUMS` | Hashes of the two firmware files |
| `fallback/` | The 2026-12-04 build (with its layout tool and picture), and the factory firmware with its tool and keymap backups |
| `tools/render_layers.py` | Redraws `layers.png` from `explorer_keymap.py` |

The Python tools need the `hid` module with `libhidapi-0.dll` from QMK MSYS (they add
`C:\Program Files\QMK_MSYS\mingw64\bin` to the DLL path themselves). Close Vial first.
Files removed in the 2026-12-06 cleanup are in git at tag `before-cleanup-2026-12-06`.

## Flashing

The firmware is built `VIAL_INSECURE`, which leaves out the USB "jump to bootloader" command, so the
bootloader is entered from the keyboard:

1. Plug USB into the half to flash, alone (TRRS disconnected). Trackpad half first.
2. `python flash_uf2.py <file.uf2>` — it puts a bootloader key on the outer bottom-row corner key of
   that half (bottom-right on the trackpad half, bottom-left on the knob half) and waits.
3. Press that key (or double-tap the reset button). The script copies the UF2 to the `RPI-RP2` drive
   and checks the keyboard comes back.
4. Repeat for the knob half, reconnect TRRS with USB unplugged, then USB into the trackpad half and
   `python explorer_keymap.py apply`.

The RP2040 bootloader is in ROM, so a bad flash cannot brick a half.

## Rolling back

See [`fallback/README.md`](fallback/README.md): flash the 2026-12-04 build to both halves as above,
then `python fallback/explorer_keymap_2026-12-04.py apply` on the trackpad half.

## Source and build

- Upstream: `DreaM117er/vial-qmk`, branch `vial`, commit `389bacfa8bb3c2f1d8caf52d9d0616f2b70b7d26`
  (2024-11-23, "fix fm code"). The shipped firmware matches this commit. **Do not build from HEAD:**
  it targets different hardware settings (split serial pin GP0 instead of GP1, azoteq trackpad driver).
- Keymap source: `keyboards/explorerkb/blank/keymaps/dave/` in this repo: `keymaps/vial` plus six
  layers, the custom keycodes in `vial.json`, the trackpad and layer code in `keymap.c`, absolute
  mode and tap-then-drag switched on in `config.h`, and `cirque-tap-drag.patch`.
- `cirque-tap-drag.patch` changes three files outside the keymap (`drivers/sensors/cirque_pinnacle_gestures.c`
  and `.h`, `quantum/pointing_device/pointing_device_drivers.c`): tap-then-drag and double tap
  (only when `CIRQUE_PINNACLE_TAP_DRAG_ENABLE` is defined) and the edge-freeze fix (only when
  `CIRQUE_PINNACLE_TRACK_BY_TOUCH` is defined).
- Local build tree: `Hardware\vial-qmk-explorer` (checkout at the commit above, with the submodules
  `lib/chibios`, `lib/chibios-contrib`, `lib/pico-sdk`, `lib/printf`, `lib/lufa`; the patch is
  applied there). To rebuild from a clean checkout: copy the keymap folder in, run
  `git apply keyboards/explorerkb/blank/keymaps/dave/cirque-tap-drag.patch`, then from PowerShell
  with QMK MSYS on PATH (`MSYSTEM=MINGW64`, `CHERE_INVOKING=1`):

  ```
  bash.exe -lc 'cd /c/Users/dseib/Documents/Projects/Hardware/vial-qmk-explorer && make explorerkb/blank/mcu/rp2040:dave SKIP_GIT=yes'
  ```

- Matrix for raw-HID work: 10 rows x 7 columns; left half rows 1–4, right half rows 6–9, column 0 is
  the outer column on each side; knob click is row 4, column 6; the knob is encoder 0. The corner
  exit watches row 1 / column 0 and row 6 / column 0.
