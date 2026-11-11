# known-good firmware

Recovery binaries only. Prefer these over rebuilding when a board must go back to a last-working state. These are the only copies in the repo (the duplicates under `archive/` and `docs/` were removed 2026-10-17 after a sha256 check).

| Folder | Keyboard | Notes |
|---|---|---|
| `wired-corne/` | QMK Crkbd rev1 | VIA hex of the old 4-layer keebv2 (pre-v4.1 port); the matching live layout is `layouts/via/crkbd.layout.2026-05-10.json` |
| `sofle-dongle/` | Eyelash Sofle ZMK | Vendor dongle + nice!view halves |
| `cheapino/` | Vial UF2 | No source in this repo |
| `hpd-v2/` | Ergohaven HPD v2 enc/ball (RP2040) | `hpd_v2_pc_tv_v3_2026-10-25.uf2`: the build flashed on the keyboard as of 2026-11-11 (sha256 `5875ef34…`); flash both halves. Pair with `firmware-out/hpd-v2/pc-tv-v3/hpd_v2_pc_tv_v3.vil`. Source: `keyboards/ergohaven/hpd/keymaps/pc_tv_v3/` at commit 5c3c331 |

Wireless Eyelash Corne rollback UF2s are in `ZmkConfig/known-good/eyelash-corne/`.
