# Keyboards

Start here for any of David's keyboards. This repo holds the QMK and Vial boards (wired Corne,
HPD v2, Explorer). The wireless ZMK boards live in the sister repo
`C:\Users\dseib\Documents\Projects\Hardware\ZmkConfig`, which has its own README.

## The keyboards (four in use, one waiting for parts; as of 2026-12-10)

Each keyboard has one home folder. Its top level holds only what you need: `README.md` (what is
on the board, how to flash), the firmware file, and `layers.png` (every layer in one dark
picture, one column since 2026-12-14). `fallback/` holds one older version kept on purpose; `tools/` holds the scripts.

| Keyboard | Home folder | Firmware | Fallback |
|---|---|---|---|
| **Wireless Eyelash Corne** (ZMK, Prospector dongle; daily board) | `ZmkConfig\firmware-out\latest\` (see `ZmkConfig\README.md`) | `prospector_eyelash_corne_dongle.uf2`, `eyelash_corne_left.uf2`, `eyelash_corne_right.uf2`, with `layers.png`. Halves flashed 2026-11-20. The dongle file there is the 2026-12-14 keymap (ARC layers cut, letters on the right half of the game layers, More layer; also `=`, `` ` `` and the corner exit on every game layer): **not flashed**; the dongle runs the 2026-11-20 build | `ZmkConfig\firmware-out\previous\`, vendor files in `ZmkConfig\known-good\` |
| **Wired Corne** (Keebmaker 42-key, QMK/VIA; travel board) | [`firmware-out/wired-corne/`](firmware-out/wired-corne/README.md) | `crkbd_rev1_keebv2_v4-3_2026-12-07.hex` (keymap matches the wireless Corne, `=` on the game layers, corner exit on every game layer; flashed on both halves 2026-12-07). Beside it `crkbd_rev1_keebv2_v4-5_2026-12-14.hex`: the 2026-12-14 game layers (ARC layers cut, letters on the right half, More layer) and `` ` ``, **built, not flashed** | `fallback/` v4-1 of 2026-10-18 |
| **Ergohaven HPD v2** (Vial-QMK; knob left, trackball right) | [`firmware-out/hpd-v2/`](firmware-out/hpd-v2/README.md) | `hpd_v2_pc_tv_v5.uf2` (WoW layer with Steer keys, Left click on the inner left thumb, knob = wheel off Base); on the keyboard, tried 2026-12-06 | `fallback/` `pc_tv_v4` |
| **DreaM117er Explorer Keyboard Blank** (Vial-QMK; knob left, trackpad right) | [`firmware-out/explorer-blank/`](firmware-out/explorer-blank/README.md) | `explorer_corner-tap-edge-scroll_2026-12-09.uf2` (corner tap = right click, scroll strip on Base, `` ` `` on WoW; flashed on both halves 2026-12-09, not yet tried by David). `explorer_keymap.py` holds the 2026-12-14 layout (layer 4 = Game with the Cornes' new right half, layer 5 = More): **not written to the keyboard yet**, no new firmware needed. Beside it `explorer_tap-drag-steer_2026-12-07.uf2`, the build before it, confirmed by David 2026-12-09 | `fallback/` the 2026-12-04 build and the factory firmware |
| **dovetail42** (wireless MX Corne with 42 keys; ZMK, no dongle; Typeractive PCB, nice!nano v2 + nice!view; first product board, **parts not here yet**; called "Corne 42" until David named it 2026-12-10) | `ZmkConfig\firmware-out\dovetail42\` ([README](../ZmkConfig/firmware-out/dovetail42/README.md)) | `dovetail42_left.uf2`, `dovetail42_right.uf2`, `settings_reset_nice_nano.uf2`, with `layers.png`. First keymap of 2026-12-10 (product default, 6 layers + 4 spare for ZMK Studio): **built, not flashed, not tested** | None yet |

Not David's: the **Eyelash Sofle** (his brother Jesse's since Christmas 2025) is built by
ZmkConfig; its vendor UF2s are in `ZmkConfig\docs\sofle-dongle-firmware\`.

Layout rules shared by every keyboard (how layers are reached, game layers, pointer keys) are in
[LAYOUT-PREFERENCES.md](LAYOUT-PREFERENCES.md).

## Where things go

| Folder | Holds |
|---|---|
| `firmware-out/<keyboard>/` | The keyboard's home folder (above) |
| `keyboards/<board>/keymaps/<name>/` | Keymap source (QMK userspace path): `crkbd/keymaps/keebv2`, `ergohaven/hpd/keymaps/pc_tv_v5`, `explorerkb/blank/keymaps/dave` |
| `scripts/` | Build, flash and verify scripts (wired Corne, HPD) |
| `docs/` | Build evidence (`docs/builds/`), the OLED work and its previews, older assessments |

Old firmware is not kept beside the current one: when a new build is confirmed on a board, the
one it replaced becomes the fallback and anything older is deleted. Everything removed in the
2026-12-06 cleanup (old HPD versions and proposals, the old 4-layer wired Corne build and VIA
exports, `archive/`, `known-good/`, the vendored `crkbd/` snapshot) is in git at tag
`before-cleanup-2026-12-06`.

To redraw a layer picture after a keymap change: `python firmware-out/<keyboard>/tools/render_layers.py`.
The pictures show what the firmware source says. Edits made on a board in VIA, Vial or ZMK Studio
are stored on the board and are not in the pictures.

## Wired Corne hardware (confirmed by David, 2026-11-02; switches corrected 2026-12-09)

- Switches: **Kailh Choc V1 Red** (low-profile, linear, 50 gf). Recorded as V2 until 2026-12-09,
  when David's photo of one showed the two-slot V1 stem. Replacements must be Choc V1.
- Keycaps: **low-profile keycaps**; David thinks they are FreeKittens Kailh caps (brand not verified).
- Role: compact wired/travel Corne. David likes its appearance and portability, but types more
  comfortably on the wireless MX board's deeper travel, greater resistance and concave caps.
- Wireless reference: **Akko V3 Matcha Green Pro switches with Drop + The Lord of the Rings MT3 Dwarvish
  keycaps** (MT3 profile, PBT; David, 2026-12-09). Switches and keycaps of every board, and the spare
  switches, are in the vault note `Custom Keyboards Reference.md`, update of 2026-12-09.
- David likes the current layers and normally uses approximately 45-degree tenting with
  UGREEN MagSafe stands (Amazon ASIN B0CMHT5LZ5); he has printed tents for the wired Corne but likes them less. Screw-on or fold-out feet
  are alternatives he would consider; do not recommend another fixed printed tent as the default.

## Building the wired Corne (keebv2)

1. Install QMK MSYS (or `pip install qmk`) and run `qmk setup` once (`~\qmk_firmware`).
2. `.\scripts\flash-keebv2.ps1 -BuildOnly` copies the keymap into `~\qmk_firmware` and compiles,
   or do it by hand: copy `keyboards\crkbd\keymaps\keebv2` there and run
   `qmk compile -kb crkbd -km keebv2`. (From a plain PowerShell the QMK MSYS CLI needs
   `MSYSTEM=MINGW64`, `SHELL` and its `mingw64\bin` on PATH; the script sets them.)
3. Flash: `.\scripts\flash-keebv2.ps1` (asks before each half, auto-detects the Caterina COM port,
   `-LeftPort` / `-RightPort` to override), or QMK Toolbox with `~\qmk_firmware\crkbd_rev1_keebv2.hex`.
   The same hex goes on both halves. The board is `crkbd/rev1` (ATmega32U4), never `rev4_1`.
4. After flashing, export the live layout from VIA as `firmware-out/wired-corne/via-layout-<date>.json`.

Full procedure: [`firmware-out/wired-corne/FLASH-WIRED-CORNE.md`](firmware-out/wired-corne/FLASH-WIRED-CORNE.md).
The HPD and Explorer build and flash steps are in their home-folder READMEs.

## Wireless

Do not mix ZMK sources into this repo. Eyelash Corne vendor UF2s are in
`ZmkConfig/known-good/eyelash-corne/`.
