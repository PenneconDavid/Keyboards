# HPD v2 fallback

Kept on purpose. Flash this if the current firmware in `..` misbehaves (same steps as in
`../README.md`).

| File | What it is |
|---|---|
| `hpd_v2_pc_tv_v4.uf2` (sha256 `95a263805c3e5ef6…`) | `pc_tv_v4`, flashed 2026-12-04 and used before v5. Same as v5 except the left thumb keys of Base and WoW (Win, Alt, Hold NUM, Space / Alt, Steer lock, Steer, Space), Left click on the right-hand bottom key, and the knob = volume on every layer |
| `hpd_v2_pc_tv_v4.vil` | Its Vial layout |
| `layers.png` | Its picture |
| `stock-layout-saved-2026-12-04.vil` | The layout David saved from the keyboard before the first flash: Ergohaven's stock layout. The stock firmware itself is not kept; Ergohaven publishes it |

The v4 keymap source is in git at tag `before-cleanup-2026-12-06`
(`keyboards/ergohaven/hpd/keymaps/pc_tv_v4/`).
