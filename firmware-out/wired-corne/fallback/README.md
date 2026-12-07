# Wired Corne fallback

Kept on purpose: `crkbd_rev1_keebv2_v4-1_oled-luna-cards-orientation-fix.hex` (sha256
`aaa194d120bc0775…`), flashed on both halves and approved by David on 2026-10-18, on the board until v4-3 replaced it
on 2026-12-07. Same OLED graphics as the current build; its keymap differs in the keys listed in
`../README.md`. Flash it the
same way (`../FLASH-WIRED-CORNE.md`), the same file on both halves.

`keymap-on-board-before-v4-3_2026-12-07.json` is the keymap read from the board over VIA just before
the v4-3 flash (raw keycodes, 7 layers x 8 rows x 6 columns; both halves held the same). It is
v4-1's own keymap, so there were no live VIA edits to lose.

Build evidence: `docs/builds/wired-corne/2026-10-18/`.
