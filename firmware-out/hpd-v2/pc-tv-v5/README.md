# HPD v2 PC / TV / gaming — v5 (Left click on the inner left thumb, knob = scroll wheel)

Mapping approved by David on 2026-12-04 ("Build as drawn"), after he tried `pc_tv_v4` and asked
for two changes: "I miss having the inner most thumb being a left click key and I would like the
volume knob to function as the scroll wheel on layers outside of the default layer".

## Status (2026-12-04)

| What | State |
|---|---|
| `hpd_v2_pc_tv_v5.uf2` (sha256 `6a8e5a85b84bc9f5…`) | Built and statically verified. **Not flashed, not tried on hardware.** The keyboard runs `pc_tv_v4` |
| `hpd_v2_pc_tv_v5.vil` | The matching 16-layer Vial layout |
| `layers.png` | All seven layers in use (yellow outline = changed from v4). Redraw: `python ..\render_layers.py v5` |

Build result: zero compiler warnings; all 1,344 compiled key entries and 32 knob entries match the
approved mapping (the v3 numbers decoded independently on 2026-10-25, plus the v4 and v5 changes
by matrix address; 11 key entries differ from v4); UF2 structure, RP2040 family, flash bounds and
ELF contents pass. Details: `source-manifest.json` and `docs/builds/hpd-v2/2026-12-04/`.

![Layers](layers.png)

## What changed from v4

Left thumb keys, outer to inner:

| Layer | v4 | v5 |
|---|---|---|
| Base | Win, Alt, Hold NUM, Space | Alt, Hold NUM, Space, **Left click** |
| GAME / WoW | Alt, Steer lock, Steer, Space | Steer lock, Steer, Space, **Left click** (Alt is no longer on this layer) |

| Where | v4 | v5 |
|---|---|---|
| Base, right-hand bottom keys | Left click, Right click | **Win**, Right click. With SYM or FN held it is Win too; with NUM held and on the game layers that key is still Left click |
| FN + Space | Reset pointer | Reset pointer (it moved with Space, one key outward) |
| FN + inner left thumb | Reset pointer | passes through: Left click |
| Knob on NUM, SYM, WoW, WASD, ESDF | Volume | **Mouse wheel**: counter-clockwise = wheel up, clockwise = wheel down. In WoW that is camera zoom |
| Knob on Base and FN | Volume | Volume (unchanged). FN is kept as volume so it can be changed without leaving a game layer: hold FN and turn |
| Knob press | Mute; Play/pause on FN | unchanged |

The NUM, SYM and FN layers leave the left thumb keys transparent, so they get the Base layer's
new thumb keys. The WASD and ESDF layers keep their v4 keys. On Base, scrolling with the knob
means holding NUM or SYM, which are on the same half as the knob; scrolling with the ball
(FN + `'`) still works.

Nothing changed in the pointer firmware code (Scroll only while held, Steer lock, Reset pointer,
speed keys, automatic mouse layer off).

## Putting it on the keyboard

Nothing here flashes anything. The steps are the same as for v4:

1. Vial cannot flash. Per half: unplug it, hold the **outer key of the top (number) row** of that
   half (far-left key on the left half, far-right key on the right half), plug the USB cable in
   while holding, then let go. A drive named `RPI-RP2` appears; copy `hpd_v2_pc_tv_v5.uf2` onto
   it and wait for the drive to disappear. Do both halves.
2. That method clears each half's saved settings, so the firmware's built-in layout (v5) is in
   effect afterwards and the trackball speed returns to 1600 DPI (FN + thumb Down / Up changes
   it). If the keys do not match the picture, load `hpd_v2_pc_tv_v5.vil` in Vial.
3. Try: inner left thumb clicks on Base and in WoW; Space is one key further out; Alt and Win
   are where the picture shows; the knob changes volume on Base, scrolls with NUM or SYM held
   and in WoW, and changes volume with FN held; FN + Space still resets the pointer. Then tell
   Claude the result so the Status tables can be updated.

Rollback: flash `../pc-tv-v4/hpd_v2_pc_tv_v4.uf2` to both halves.

## Rebuild

`scripts\build-hpd-v5.ps1` (generate, compile, verify; no flashing). The mapping comes from
`../review/proposal-v5/mapping-proposal.json` (written by `../review/propose_v5.py`); the keymap
source is `keyboards/ergohaven/hpd/keymaps/pc_tv_v5/`.
