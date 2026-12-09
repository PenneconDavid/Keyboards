/* SPDX-License-Identifier: GPL-2.0-or-later */

#pragma once

#define VIAL_KEYBOARD_UID {0x39, 0xBF, 0x38, 0x9F, 0xC8, 0xBD, 0xEF, 0xA0}
#define VIAL_UNLOCK_COMBO_ROWS {0, 7}
#define VIAL_UNLOCK_COMBO_COLS {1, 0}

/* Dave 2026-11: six layers (Base, Symbols, Fn, WoW, ARC, spare) instead of the stock four. */
#define DYNAMIC_KEYMAP_LAYER_COUNT 6

/* Dave 2026-12-06: laptop-style tap-then-drag. The trackpad reports finger positions (absolute
 * mode) instead of letting its chip turn taps into clicks, so the firmware can tell a second
 * touch after a tap and hold the button for a drag (code in drivers/sensors/
 * cirque_pinnacle_gestures.c, patch cirque-tap-drag.patch in this folder). The chip's corner tap
 * for right-click exists only in relative mode, so it goes. */
#undef CIRQUE_PINNACLE_POSITION_MODE
#define CIRQUE_PINNACLE_POSITION_MODE CIRQUE_PINNACLE_ABSOLUTE_MODE
#undef CIRQUE_PINNACLE_SECONDARY_TAP_ENABLE
#define CIRQUE_PINNACLE_TAP_DRAG_ENABLE

/* Dave 2026-12-07, after "it sometimes just stops as I'm going across my screen":
 * - In absolute mode POINTING_DEVICE_GESTURES_SCROLL_ENABLE turns on circular scroll: a stroke
 *   that starts in the outer third of the pad holds the pointer still while it decides whether
 *   it is a scroll. Off; scrolling is Fn + trackpad and the knob.
 * - 16-bit pointer reports: with 8-bit ones at most 127 steps fit in one 10 ms report and the
 *   rest of a fast swipe is dropped, sooner at every Speed+ step.
 * - The pointer no longer freezes while the finger is in the low-X / low-Y margin of the pad
 *   (code in quantum/pointing_device/pointing_device_drivers.c, same patch file). */
#undef POINTING_DEVICE_GESTURES_SCROLL_ENABLE
#define MOUSE_EXTENDED_REPORT
#define CIRQUE_PINNACLE_TRACK_BY_TOUCH

/* Dave 2026-12-09: the corner tap for right click is back, now done by the firmware (the driver
 * patch; the corner is chosen in keymap.c), and a scroll strip on the right edge of the pad for
 * the Base layer. With POINTING_DEVICE_ROTATION_270 the right edge is the sensor's low-Y side
 * (side 2). The two sizes are percentages of the pad radius, measured from the centre: the corner
 * starts 55 % out along its diagonal (about 9 mm deep), the strip 65 % out (about 7 mm wide).
 * Neither has been tried on the pad yet; these are the numbers to change. */
#define CIRQUE_PINNACLE_EDGE_SCROLL_SIDE 2
#define CIRQUE_PINNACLE_CORNER_TAP_PCT 55
#define CIRQUE_PINNACLE_EDGE_SCROLL_PCT 65
