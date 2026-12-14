# Agent Instructions — Keyboards

## Project

- **Name:** Keyboards
- **Purpose:** Personal QMK/Vial userspace for the wired Corne, the Ergohaven HPD v2 and the Explorer Keyboard Blank, plus recovery binaries. `README.md` is the index of all of David's keyboards
- **Stack:** QMK firmware, crkbd/Corne rev1 (ATmega32U4 Pro Micro, never `rev4_1`), PowerShell flash script
- **Wireless ZMK:** `C:\Users\dseib\Documents\Projects\Hardware\ZmkConfig` (do not mix sources here). The current Eyelash Corne layout is `config/eyelash_corne.keymap` on ZmkConfig `main` (keymap v4.1); `keyboards/crkbd/keymaps/keebv2/` mirrors it, so layout changes go to ZMK first, then here.

## Build / flash

- **Compile:** `qmk compile -kb crkbd -km keebv2` inside `~\qmk_firmware` after copying `keyboards/crkbd/keymaps/keebv2/` there (`scripts/flash-keebv2.ps1 -BuildOnly` does both). From a plain PowerShell the QMK MSYS CLI needs `MSYSTEM=MINGW64`, `SHELL=C:\Program Files\QMK_MSYS\usr\bin\bash.exe` and `C:\Program Files\QMK_MSYS\mingw64\bin` on PATH; the script sets them.
- **Flash budget:** the build sits at 99 % of 28 KiB. Check the size line of every compile; trims already applied are listed in the keymap's `rules.mk` / `config.h`.
- **No web dev server** — Tier 2 browser QA skills do not apply.

## Commands

| Task | Command |
|------|---------|
| Compile | `qmk compile -kb crkbd -km keebv2` |
| Flash | `scripts/flash-keebv2.ps1` (ask first; it writes to a connected board) |

No test runner, lint, or web server. Tier 2 browser QA skills do not apply.

## Definition of done

- `qmk compile -kb crkbd -km keebv2` succeeds with no new warnings and still fits.
- Layer or key changes are described in the commit body so they can be verified on the board.
- Never flash without the user asking.

## Shared config

- **Skills:** `.agents/skills/` → [cursor-skills](https://github.com/PenneconDavid/cursor-skills)
- **Rules:** `.cursor/rules/` → [cursor-rules](https://github.com/PenneconDavid/cursor-rules)
- **Connections:** maintain `ConnectionGuide.txt` if documenting USB/serial paths or build targets

## Conventions

- Keymap review images use dark backgrounds by default (David's preference, 2026-10-25).
- One home folder per keyboard, `firmware-out/<keyboard>/` (`wired-corne`, `hpd-v2`, `explorer-blank`). Its top level holds only: `README.md` (what is on the board, how to flash), the current firmware (plus its layout file where the board needs one), `layers.png` (all layers, one dark image, **one column**: David, 2026-12-14, "please use a vertical format such that it's one column of all the layers") and hashes. `fallback/` holds **one** previous version kept on purpose, with a README saying why. The Explorer's also keeps the factory firmware for good (David, 2026-12-09: "it may be helpful to have stored"); do not delete it. `tools/` holds `render_layers.py` and other helpers (David's requests, 2026-12-04 and 2026-12-06).
- When a new build is confirmed on the board: the build it replaced moves to `fallback/` (replacing what was there), anything else superseded is deleted (git history keeps it; tag first if many files go), the README Status table, `layers.png` and the root `README.md` table are updated. A built-but-not-flashed build may sit at the top level only if its README says so plainly. No version subfolders, no `previous/`, `archive/` or `known-good/` folders.
- Userspace keymap lives at `keyboards/crkbd/keymaps/keebv2/`. `scripts/flash-keebv2.ps1` copies it into the local QMK tree. There is no second copy of the keymap in the repo.
- Ask before modifying keymaps the user has not requested.
- Check every keymap change against `LAYOUT-PREFERENCES.md` (David's cross-keyboard rules, 2026-12-06) and update its "differ today" table.
- VIA overrides `keymap.c` after flashing. Save a VIA export as `firmware-out/wired-corne/via-layout-<date>.json` after every flash or live edit (none saved since the 4-layer era; the old exports were removed 2026-12-06).
- Everything removed in the 2026-12-06 cleanup is in git at tag `before-cleanup-2026-12-06`.
