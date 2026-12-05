# known-good firmware

Recovery binaries only. For what is on each keyboard now, see the table in the root `README.md`. Prefer these over rebuilding when a board must go back to a last-working state. These are the only copies in the repo (the duplicates under `archive/` and `docs/` were removed 2026-10-17 after a sha256 check).

| Folder | Keyboard | Notes |
|---|---|---|
| `wired-corne/` | QMK Crkbd rev1 | VIA hex of the old 4-layer keebv2 (pre-v4.1 port); the matching live layout is `layouts/via/crkbd.layout.2026-05-10.json`. The firmware on the board is `firmware-out/wired-corne/crkbd_rev1_keebv2_v4-1_oled-luna-cards-orientation-fix.hex` |
| `sofle-dongle/` | Eyelash Sofle ZMK (Jesse's keyboard) | Vendor dongle + nice!view halves. Identical copies are in `ZmkConfig/docs/sofle-dongle-firmware/` |
| `hpd-v2/` | Ergohaven HPD v2 enc/ball (RP2040) | `hpd_v2_pc_tv_v3_2026-10-25.uf2`: the rollback build, keymap `pc_tv_v3` (sha256 `5875ef34…`); flash both halves. Pair with `firmware-out/hpd-v2/pc-tv-v3/hpd_v2_pc_tv_v3.vil`. Source: `keyboards/ergohaven/hpd/keymaps/pc_tv_v3/` at commit 5c3c331. The keyboard runs `pc_tv_v4` since 2026-12-04 (`firmware-out/hpd-v2/pc-tv-v4/`). `12.4.26VialHDPv2layout.vil`: the live Vial layout David saved on 2026-12-04 before flashing v4; it is Ergohaven's stock five-layer layout (no Ergohaven stock UF2 is kept here), see `firmware-out/hpd-v2/README.md` |

`cheapino/` (stock Cheapino v2 Vial firmware, fits no keyboard David owns) was removed 2026-12-04 on David's decision; it remains in git history.

Wireless Eyelash Corne rollback UF2s are in `ZmkConfig/known-good/eyelash-corne/`.
