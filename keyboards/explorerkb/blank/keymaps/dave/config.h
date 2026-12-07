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
