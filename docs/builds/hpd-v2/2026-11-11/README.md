# HPD v2 PC/TV v3 build verification, 2026-11-11

Rebuild of `ergohaven/hpd/rev2:pc_tv_v3` on the same pinned Ergohaven QMK/Vial
4.1.0 commit (`98bf33054c73619b590505853d8d8f3e0557f41e`), ARM GCC 13.3.0, QMK MSYS.

**One change from the 2026-10-25 build: a baked-in trackball default of 1600 DPI.**
`keyboard_post_init_user` now replaces a stored DPI equal to the vendor default
(400) with 1600, once, and saves it. Other stored values are left alone. Bindings,
encoder map and the `.vil` are unchanged (same `.vil` sha256).

Checks (see `verification.json`):

- All 1,344 matrix and 32 encoder defaults in the ELF match the decoded Vial
  reference in `../2026-10-25/vial-decoded-keycodes.json`; the reference is still
  valid because the `.vil` hash is asserted identical.
- The generated `keymap.c` defines `HPD_DEFAULT_DPI 1600`, calls
  `set_cpi(HPD_DEFAULT_DPI)`, and the compiled copy is byte-identical to the
  canonical source recorded in the manifest.
- 342 UF2 blocks, RP2040 family, flash `0x10000000` to `0x10015600`, below reserved
  storage; all 87,404 file-backed ELF flash bytes match the UF2 payload.
- Zero compiler warnings.

Not done: this build has **not been flashed or hardware-tested**. How the DPI hook
behaves on the device (value reaching the trackball half after split sync, a
Vial-chosen value surviving a reboot) is therefore unverified. The keyboard is
running the 2026-10-25 build (`known-good/hpd-v2/`).

UF2 sha256 `a2346842f26a1926bd020d4d9375717588626bc956ce18811b81fa43ca226331`.
