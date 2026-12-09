# David's layout preferences (every keyboard)

Agreed 2026-12-06 (David chose "Level 2": shared rules, not identical key positions). These are
rules each keyboard meets in its own way, so a board with more or fewer keys keeps what it can
do. When a keymap changes, check it against this page; when David changes a preference, change
this page first.

## 1. Every keyboard

- **Letters:** QWERTY in the same places. Esc, Shift (tap twice = Caps Lock where the board has
  it) and Ctrl down the left pinky column; a board with a number row adds Tab there.
- **Typing layers are held, never latched.** Letting go returns to Base. Fn and Symbols are held
  with the left thumb: as tap-or-hold keys (tap = Backspace / Space) where keys are scarce, as
  dedicated hold keys where there is room.
- **No layer switches on by itself:** no automatic mouse layer, no one-shot layers. (The HPD's
  stock automatic mouse layer caused the stuck pointer, 2026-12.)

## 2. Game layers

- **Getting in:** Fn + one key; the game layer stays on until you leave it.
- **One key never means two different games**, on any board. Entry keys do not have to match
  across boards, but a key that opens a game on one board must not open a different game on
  another. A board without that game leaves the key alone.
- **Getting out: press both top outer corners together** (top-left + top-right), on every game
  layer of every board. David likes this on the Cornes because it cannot happen by accident. A
  single-key exit beside it is fine where a board has one (David, 2026-12-07: "I'm fine with
  keeping both"); the corners must always work.
- Volume stays reachable while playing where the board has room (knob press = Mute at least).

| What it is for | Layer | Entry key |
|---|---|---|
| WoW | HPD and Explorer: `WoW` | Fn + T |
| WoW | Cornes: `GAME_WASD` / `GAME_ESDF` (David, 2026-12-07: the Cornes' "game" layers stay his WoW layers; no renames) | Fn + `.` / Fn + `/` |
| FPS | Cornes: `ARC` / `ARC_E`; Explorer: `ARC` (David, 2026-12-07: the Arc layers are his FPS layers) | Fn + `,` / Fn + outer bottom-right key |
| Other games | HPD: `WASD` / `ESDF` | Fn + W / Fn + E |

## 3. Pointer boards (HPD trackball, Explorer trackpad)

- Left and Right click on the left hand, so the pointing hand only points.
- Fn + Down / Up = pointer slower / faster, saved on the board.
- Scrolling with the pointer only while a key is held; never a mode that stays on.
- Knob: volume on Base, mouse wheel on the other layers.
- WoW: Steer (hold = Right click held) and Steer lock (tap on, tap off; lets go when you leave
  WoW) on the left thumb row next to Space.
- Dragging: hold the Left click key; on a trackpad also laptop-style tap-then-drag (David asked
  for it, 2026-12-06); Drag lock where the board has it.
- A precision (sniper) key is optional: David rarely uses one, so it gets a spot only if free.

## 4. Free per board

Anything only one board can do stays as that board likes it: the HPD's number row and NUM layer,
the Cornes' OLEDs / stick / ARC layers, the Explorer's touch-sensitivity keys, RGB.

## Where the boards differ from this today

| Board | Differs | When to fix |
|---|---|---|
| Wireless Corne | Until its 2026-12-07 dongle build is flashed: on the ESDF layers the exit is left Esc (second key) + top-right corner, not both corners. (Its GAME_WASD exit that did not fire was a layer order changed by accident in ZMK Studio; David put it back 2026-12-07.) The wired Corne is in line since its v4-3 flash of 2026-12-07 | If David flashes the dongle; optional |
| HPD (`pc_tv_v5`) | Exit is Fn + B, not the corners (its corners are Esc and Backspace) | Next HPD build |
| HPD | Knob is volume on Fn as well as Base (keeps volume reachable in games) | Kept on purpose |
| Explorer | None: in line since the 2026-12-06 build (on the keyboard now: its 2026-12-07 pointer fix, flashed 2026-12-08) | — |
