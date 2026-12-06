# Keyboards

Start here for any of David's keyboards. This repo holds the QMK and Vial boards (wired Corne,
HPD v2, Explorer). The wireless ZMK boards live in the sister repo
`C:\Users\dseib\Documents\Projects\Hardware\ZmkConfig`, which has its own README.

## The four keyboards (as of 2026-12-04)

Each keyboard has one home folder. In it: `README.md` (what is on the board right now), the
firmware file to flash, and `layers.png` (every layer in one dark picture).

| Keyboard | Home folder | Firmware on the board | Layer picture |
|---|---|---|---|
| **Wireless Eyelash Corne** (ZMK, Prospector dongle; daily board) | `ZmkConfig\firmware-out\latest\` (see `ZmkConfig\README.md`) | `prospector_eyelash_corne_dongle.uf2`, `eyelash_corne_left.uf2`, `eyelash_corne_right.uf2`; flashed 2026-11-20 | `ZmkConfig\docs\eyelash-corne-layers.png` |
| **Wired Corne** (Keebmaker 42-key, QMK/VIA; travel board) | [`firmware-out/wired-corne/`](firmware-out/wired-corne/README.md) | `crkbd_rev1_keebv2_v4-1_oled-luna-cards-orientation-fix.hex`, same file on both halves; approved 2026-10-18. Built and waiting to be flashed: `crkbd_rev1_keebv2_v4-2_2026-12-04.hex` (keymap caught up with the wireless Corne; the picture shows this one) | [`layers.png`](firmware-out/wired-corne/layers.png) |
| **Ergohaven HPD v2** (Vial-QMK; knob left, trackball right) | [`firmware-out/hpd-v2/`](firmware-out/hpd-v2/README.md) | `firmware-out/hpd-v2/pc-tv-v4/hpd_v2_pc_tv_v4.uf2` (keymap `pc_tv_v4`: WoW layer, pointer keys that cannot stick), flashed by David 2026-12-04. Built and waiting to be flashed: `firmware-out/hpd-v2/pc-tv-v5/hpd_v2_pc_tv_v5.uf2` (Left click on the inner left thumb, knob = scroll wheel outside Base and FN; picture `pc-tv-v5/layers.png`). Rollback: `known-good/hpd-v2/hpd_v2_pc_tv_v3_2026-10-25.uf2` | [`layers.png`](firmware-out/hpd-v2/layers.png) |
| **DreaM117er Explorer Keyboard Blank** (Vial-QMK; knob left, trackpad right) | [`firmware-out/explorer-blank/`](firmware-out/explorer-blank/README.md) | `explorer_6layer_trackpad-keys_389bacfa.uf2` on both halves; flashed 2026-12-04. The layout is written afterwards by `explorer_keymap.py apply` | [`layers.png`](firmware-out/explorer-blank/layers.png) |

Not David's boards, kept for reference:

- **Eyelash Sofle** (his brother Jesse's since Christmas 2025): built by ZmkConfig; vendor UF2s in
  `known-good/sofle-dongle/` (identical copies in `ZmkConfig\docs\sofle-dongle-firmware\`).
- **Cheapino v2 firmware** (`known-good/cheapino/cheapino_vial.uf2`): removed 2026-12-04 on David's
  decision. It was stock Cheapino v2 Vial firmware downloaded 2025-11-06 and fits no keyboard he
  owns. It is still in git history (last present in the commit before the removal).

## Where things go

| Folder | Holds |
|---|---|
| `firmware-out/<keyboard>/` | The keyboard's home folder: status README, firmware to flash, `layers.png`, and the tools and notes for that board |
| `keyboards/<board>/keymaps/<name>/` | Keymap source (QMK userspace path): `crkbd/keymaps/keebv2`, `ergohaven/hpd/keymaps/pc_tv_v3`, `explorerkb/blank/keymaps/dave` |
| `known-good/` | Recovery binaries only (see its README), including the HPD rollback build and the layout saved from the HPD before the 2026-12-04 flash |
| `layouts/via/` | VIA exports from the wired Corne. Save a dated file after every flash or live edit |
| `scripts/` | Build, flash and verify scripts (wired Corne, HPD) |
| `docs/` | Build evidence (`docs/builds/`), the OLED work and its previews |
| `archive/` | Superseded keymaps, firmware candidates and old layer pictures |
| `crkbd/` | Vendored upstream board snapshot, reference only |
| `context/` | Hardware identification notes |

To redraw a layer picture after a keymap change: `python firmware-out/<keyboard>/render_layers.py`.
The pictures show what the firmware source says. Edits made on a board in VIA, Vial or ZMK Studio
are stored on the board and are not in the pictures.

## Wired Corne hardware (confirmed by David, 2026-11-02)

- Switches: **Kailh Choc V2 Red** (low-profile; V2, not V1).
- Keycaps: **low-profile keycaps**; exact brand and profile not yet recorded.
- Role: compact wired/travel Corne. David likes its appearance and portability, but types more
  comfortably on the wireless MX board's deeper travel, greater resistance and concave caps.
- Wireless reference: **Akko V3 Matcha Green Pro switches with Cherry keycaps** (exact keycap set/manufacturer not confirmed).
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
4. After flashing, export the live layout from VIA into `layouts/via/` before any experiments.

Full procedure: [`firmware-out/wired-corne/FLASH-WIRED-CORNE.md`](firmware-out/wired-corne/FLASH-WIRED-CORNE.md).
The HPD and Explorer build and flash steps are in their home-folder READMEs.

## Wireless

Do not mix ZMK sources into this repo. Eyelash Corne rollback UF2s are in
`ZmkConfig/known-good/eyelash-corne/`.
