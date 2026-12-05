# HPD v2 PC / TV / gaming — v4 (WoW layer, pointer keys that cannot stick)

Mapping approved by David on 2026-12-04 ("This looks good"); the two speed keys were added the
same day in answer to his question about pointer speed.

## Status (2026-12-04)

| What | State |
|---|---|
| `hpd_v2_pc_tv_v4.uf2` (sha256 `95a263805c3e5ef6…`) | Built and statically verified. **Not flashed, not tried on hardware.** The keyboard still runs the 2026-10-25 `pc_tv_v3` build |
| `hpd_v2_pc_tv_v4.vil` | The matching 16-layer Vial layout |
| `layers.png` | All seven layers in use (yellow outline = changed from v3). Redraw: `python ..\render_layers.py v4` |

Build result: zero compiler warnings; all 1,344 compiled key entries and 32 knob entries match the
approved mapping (the v3 numbers decoded independently on 2026-10-25, plus the v4 changes by
matrix address); UF2 structure, RP2040 family, flash bounds and ELF contents pass. Details:
`source-manifest.json` and `docs/builds/hpd-v2/2026-12-04/`.

![Layers](layers.png)

## Why this build exists

David's report, 2026-12-04, playing WoW on the TV: "it frequently turns into the ball zooming in
and out as I move it while the pointer won't move", with no clear way back. That is the
trackball's Scroll mode staying on. In v3, Scroll is FN + `;` and Sniper is FN + H, either side of
the FN click keys, so they are easy to touch by accident. Reading the v3 code did not show how
Scroll stays on after the key is released, so **the cause is not established**. v4 does not rely
on knowing it: the mode is recomputed from the physical switch on every pass of the main loop.

## What changed from v3

| Where | v3 | v4 |
|---|---|---|
| FN + `'` | Caps Lock | **Scroll**: the ball scrolls only while this key is physically down |
| FN + `;` | Scroll | nothing |
| FN + H | Sniper | nothing (Sniper is gone; the firmware ignores that key code) |
| FN + Y | Insert | Caps Lock (Insert is still on the NUM layer, T key) |
| FN + T | Play/pause | **GO > WoW** (Play/pause is still FN + knob press) |
| FN + Space | Space | **Reset pointer**: releases every mouse button, normal pointer mode, Steer lock off |
| FN + thumb Down / Up | Down / Up | **Ball slower / faster**: one 200 DPI step per press, 200 to 3200, saved on the keyboard |
| Layer 3 | unused | **GAME / WoW**: the WASD layer with two left-thumb keys changed (below) |
| WoW, left thumb (was C) | | **Steer**: hold = right mouse button, so the ball turns the character |
| WoW, left thumb (was Ctrl) | | **Steer lock**: tap = right button stays down; tap again, tap Steer or any right-click key, FN + Space, or leave the layer to release |

Under the hood: the pointer mode is no longer written to flash on every press; a mode chosen in
Vial's "Mode" setting no longer has any effect (the firmware always returns to normal unless the
Scroll key is down); the stored trackball speed, orientation and sensitivities are untouched.
The speed keys skip 400 DPI, because 400 is the vendor default that the firmware replaces with
1600 at start-up.

## Putting it on the keyboard

Nothing here flashes anything. When you choose to:

1. In Vial, save the current layout first (**File > Save current layout**) into
   `firmware-out/hpd-v2/` with the date in the name. No export of the live layout exists yet.
2. Flash `hpd_v2_pc_tv_v4.uf2` to **both halves**, the same way as the 2026-10-25 build.
3. Vial layouts normally survive a flash, so load `hpd_v2_pc_tv_v4.vil` in Vial to get the new key
   positions (loading writes immediately). Until then the old positions apply, but Scroll is
   already hold-only and self-correcting and Sniper is already ignored.
4. Try, in this order: typing; both clicks; FN + `'` scrolls only while held; FN + H and FN + `;`
   do nothing; FN + thumb Down / Up changes the ball speed; FN + T enters WoW; Steer turns the
   character while held; Steer lock holds and releases; FN + Space clears everything; FN + B
   returns to Base. Then tell Claude the result so the Status tables can be updated.

Rollback: flash `known-good/hpd-v2/hpd_v2_pc_tv_v3_2026-10-25.uf2` to both halves and load
`../pc-tv-v3/hpd_v2_pc_tv_v3.vil`.

## Rebuild

`scripts\build-hpd-v4.ps1` (generate, compile, verify; no flashing). The mapping comes from
`../review/proposal-v4/mapping-proposal.json` (written by `../review/propose_v4.py`); the keymap
source is `keyboards/ergohaven/hpd/keymaps/pc_tv_v4/`.
