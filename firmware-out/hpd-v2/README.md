# Ergohaven HPD v2 — current firmware and layers

Ergohaven High Plains Drifter v2, a third-party print from AliExpress (item 3256809546963642):
60 keys, RP2040 in each half, rotary knob on the left half, 38 mm trackball on the right half,
Vial-QMK from `ergohaven/vial-qmk`, variant `hpd_v2_enc_ball`. Photo:
`hpd-v2-top-down-2026-10-18.jpg`.

## Status (2026-12-04, David's report after flashing)

| What | File | State |
|---|---|---|
| Firmware on the keyboard | `pc-tv-v4/hpd_v2_pc_tv_v4.uf2` (sha256 `95a263805c3e5ef6…`, built 2026-12-04) | Flashed by David on 2026-12-04 ("Ok flash looks good"). Not reported yet: which of the checks in `pc-tv-v4/README.md` he ran, and whether the stuck Scroll in WoW is gone |
| Vial layout that goes with it | `pc-tv-v4/hpd_v2_pc_tv_v4.vil` | The same mapping as the firmware's built-in layout. Flashing with the hold-a-key method clears the saved layout, so the built-in one should already be active; load this file in Vial if the keys do not match the picture |
| **Next firmware, built, not flashed** | `pc-tv-v5/hpd_v2_pc_tv_v5.uf2` (sha256 `6a8e5a85b84bc9f5…`, built 2026-12-04) with `pc-tv-v5/hpd_v2_pc_tv_v5.vil` | Mapping approved 2026-12-04 ("Build as drawn"). Left click on the inner left thumb of Base and WoW, knob = mouse wheel outside Base and FN. Not tried on hardware. Details and picture: [`pc-tv-v5/`](pc-tv-v5/README.md) |
| Rollback | `known-good/hpd-v2/hpd_v2_pc_tv_v3_2026-10-25.uf2` with `pc-tv-v3/hpd_v2_pc_tv_v3.vil` | The `pc_tv_v3` build of 2026-10-25. Its picture is `pc-tv-v3/layers.png` |
| Layout saved from the keyboard before the flash | `known-good/hpd-v2/12.4.26VialHDPv2layout.vil` (David, 2026-12-04 16:31) | Ergohaven's stock layout, not `pc_tv_v3`; see "What the saved layout shows" below |
| Never flashed | `pc-tv-v3/hpd_v2_pc_tv_v3.uf2` (sha256 `a2346842f26a1926…`, built 2026-11-11) | `pc_tv_v3` with a 1600 DPI default; superseded by v4 |

David's report after trying v4 (2026-12-04): "I liked it and the steer/steer lock keys", with
two requests that became `pc_tv_v5`. Whether the stuck Scroll is gone was not mentioned.

Still not recorded: the USB IDs seen on the device, the trackball speed David settles on, and a
Vial export made after the flash.

![Layers](layers.png)

The picture shows the seven layers `pc_tv_v4` uses (0, 7, 1, 2, 3, 5, 6); a yellow outline marks
what changed from v3. Edits made in Vial are stored on the board and are not in it.

## What pc_tv_v4 changed, and why

Details, the full change table and the flashing steps: [`pc-tv-v4/`](pc-tv-v4/README.md).

Why: David reported (2026-12-04) that in WoW on the TV the pointer sometimes stops moving and the
ball zooms the camera instead. That is the trackball's Scroll mode being on. v4 makes it unable
to stay on:

- Scroll is FN + `'` and is active only while that key is physically down (the firmware checks
  the switch itself); the keys either side of the FN click keys do nothing; Sniper is gone.
- FN + Space = Reset pointer. FN + thumb Down / Up = ball slower / faster.
- Layer 3, GAME / WoW (FN + T): the WASD layer with two left-thumb keys changed, Steer (hold =
  right mouse button, so the ball turns the character) and Steer lock (tap on, tap off).
- The automatic mouse layer is off, and the pointer mode is no longer saved to flash on every
  press.

## What the saved layout shows (2026-12-04)

David saved the keyboard's live Vial layout at 16:31 on 2026-12-04, before flashing v4
(`known-good/hpd-v2/12.4.26VialHDPv2layout.vil`). It is **not** the `pc_tv_v3` mapping: 310 key
entries differ. It is Ergohaven's stock five-layer layout (QWERTY base with Lower and Raise on
the thumbs, a layer 3 with QK_BOOT top-left and macro keys, and a layer 4 of mouse keys).

Layer 4 in that layout, home row: A and `;` = Scroll, S / D / F and J / K / L = middle / right /
left mouse button, G and H = Sniper, B and N = Text mode. In Ergohaven's stock firmware, layer 4
is the automatic mouse layer: it switches on by itself while the ball is moving. That matches
both things David described about WoW: holding D and steering with the ball (on that layer D is
the right mouse button), and the ball zooming with the pointer frozen (on that layer A is
Scroll).

What follows from it, as an inference and not a measurement (the firmware was not read back
from the board):

- The `pc_tv_v3` firmware turns the automatic mouse layer off at start-up, and the stock layout
  has no key that reaches layer 4. So the keyboard was most likely still running Ergohaven's
  stock firmware and layout, not the 2026-10-25 `pc_tv_v3` build that the 2026-11-11 record
  says was flashed. Why the two disagree is not known.
- The stuck pointer was then most likely the stock automatic mouse layer turning WASD-hand keys
  into Scroll and mouse buttons while the ball moved. The earlier explanation in this folder
  (v3's FN + `;` Scroll key) assumed v3 was on the board.
- With v4 the automatic mouse layer is off: D is always D, and steering is the Steer key on the
  WoW layer.

## Files

| File or folder | What it is |
|---|---|
| `layers.png`, `render_layers.py` | Layer picture (dark background) of what is on the board (`pc_tv_v4`), assembled from the approved sheets in `review/proposal-v3/` and `review/proposal-v4/`. `python render_layers.py v3` draws `pc-tv-v3/layers.png` |
| `pc-tv-v4/` | The build on the keyboard (2026-12-04): UF2, `.vil`, hashes, manifest. Its README lists every change from v3 and the flashing steps |
| `pc-tv-v5/` | The next build (2026-12-04, not flashed): UF2, `.vil`, its own `layers.png`, hashes, manifest. Its README lists every change from v4 |
| `pc-tv-v3/` | The previous keymap, kept for rollback: the never-flashed 2026-11-11 build, the `.vil`, its picture, hashes and the manifest. Its README has the mapping summary, the trackball speed notes and the rebuild command |
| `review/` | How the mapping was arrived at: the first render, proposal v2 and the approved proposal v3 (`proposal-v3/mapping-proposal.json` is the generator's input), plus proposal v4 (approved 2026-12-04; the input of `scripts/generate-hpd-v4.py`) and proposal v5 (approved 2026-12-04; the input of `scripts/generate-hpd-v5.py`) |
| `hpd_v2_gaming.vil` | The first gaming draft of 2026-10-17, never loaded on the board. It stays here because `scripts/generate-hpd-v2.py` and `review/render_review.py` read it |
| `draft-v1-2026-10-18/` | The write-up and key table of that first draft. Superseded by `pc_tv_v3`; kept for the board identification notes |
| `hpd-v2-top-down-2026-10-18.jpg` | David's photo that identified the board |

Elsewhere in the repo: keymap source `keyboards/ergohaven/hpd/keymaps/pc_tv_v4/` (generated by
`scripts/generate-hpd-v4.py`; build with `scripts/build-hpd-v4.ps1`, check with
`scripts/verify-hpd-v4.py`), the same for v5 under `pc_tv_v5/` and the `-hpd-v5` scripts and for
v3 under `pc_tv_v3/` and the `-hpd-v2` scripts, build evidence `docs/builds/hpd-v2/`.
