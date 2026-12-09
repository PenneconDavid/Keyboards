/*
 * Copyright 2024 @DreaM117er
 * Copyright 2024 QMK
 *
 * This program is free software: you can redistribute it and/or modify
 * it under the terms of the GNU General Public License as published by
 * the Free Software Foundation, either version 2 of the License, or
 * (at your option) any later version.
 *
 * This program is distributed in the hope that it will be useful,
 * but WITHOUT ANY WARRANTY; without even the implied warranty of
 * MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
 * GNU General Public License for more details.
 *
 * You should have received a copy of the GNU General Public License
 * along with this program.  If not, see <http://www.gnu.org/licenses/>.
 */

#include QMK_KEYBOARD_H

/* ---------------------------------------------------------------------------------------------
 * Trackpad tuning keys (Dave, 2026-11). Six custom keycodes, shown in Vial under "User":
 *   TP_FAST / TP_SLOW   pointer speed, 10 steps, saved. Step 2 (scale 1024) is the stock speed.
 *   TP_SNIPE            hold: pointer at one quarter speed for precise work.
 *   TP_TAPT             toggle tap-to-click on the trackpad, saved.
 *   TP_TCHU / TP_TCHD   touch sensitivity (sensor ADC attenuation 4X..1X), saved. Stock is 2X.
 * Speed uses the Cirque driver's scale (positions per pad width in absolute mode).
 *
 * Added 2026-12-06 (layout rules: Keyboards/LAYOUT-PREFERENCES.md):
 *   TP_STLK   Steer lock: tap = right button stays down; tap again, press Steer (Right click) or
 *             leave the WoW layer = let go.
 *   TP_DRAG   Drag lock: tap = left button stays down; tap again or press either click = let go.
 *   Hold Fn (layer 2): sliding on the trackpad scrolls instead of moving the pointer.
 *   On the game layers (WoW 3, ARC 4) pressing both top outer corner keys together returns to
 *   Base. The first corner key is sent as usual, the second is not.
 *   Tap-then-drag itself lives in the trackpad driver (see config.h).
 *
 * Added 2026-12-09 (David: "bringing the corner tap back on every layer and also the edge strip
 * scrolling on the base layer"):
 *   A tap in one corner of the trackpad is a right click, on every layer. TP_CRNR moves that
 *   corner (top right, bottom right, bottom left, top left), saved.
 *   On Base, a stroke that starts on the right edge of the trackpad and runs along it scrolls.
 *   Both are worked out in the trackpad driver from where the touch starts.
 * ------------------------------------------------------------------------------------------- */
#include "drivers/sensors/cirque_pinnacle_regdefs.h"

enum custom_keycodes { TP_FAST = QK_KB_0, TP_SLOW, TP_SNIPE, TP_TAPT, TP_TCHU, TP_TCHD, TP_STLK, TP_DRAG, TP_CRNR };

#define FN_LAYER 2
#define WOW_LAYER 3
#define ARC_LAYER 4
/* Top outer corners in the matrix: left half row 1 column 0, right half row 6 column 0. */
#define CORNER_L_ROW 1
#define CORNER_R_ROW 6
#define CORNER_COL 0
/* Fn scrolling: one wheel step per (scale / FN_SCROLL_DIV) of finger travel, about 2 mm. */
#define FN_SCROLL_DIV 16

static bool steer_lock = false;
static bool drag_lock  = false;
static bool corner_l = false, corner_r = false;

extern bool touchpad_init;
bool        cirque_pinnacle_set_adc_attenuation(uint8_t adcGain);
void        cirque_pinnacle_enable_feed(bool feedEnable);

static const uint16_t tp_speeds[] = {512, 768, 1024, 1280, 1536, 1792, 2048, 2560, 3072, 4096};
#define TP_SPEED_DEFAULT 2
#define TP_SPEED_MAX (ARRAY_SIZE(tp_speeds) - 1)
static const uint8_t tp_touch_levels[] = {EXTREG__TRACK_ADCCONFIG__ADC_ATTENUATE_4X, EXTREG__TRACK_ADCCONFIG__ADC_ATTENUATE_3X, EXTREG__TRACK_ADCCONFIG__ADC_ATTENUATE_2X, EXTREG__TRACK_ADCCONFIG__ADC_ATTENUATE_1X};
#define TP_TOUCH_DEFAULT 2
#define TP_TOUCH_MAX 3
#define TP_MAGIC 0xD7
/* Right-click corner as David sees it: 0 top right, 1 bottom right, 2 bottom left, 3 top left.
 * The driver wants it in the sensor's frame (bit 0 = high X, bit 1 = high Y). The pad is mounted
 * with POINTING_DEVICE_ROTATION_270: pointer x = -sensor y, pointer y = sensor x, so the right
 * side is low sensor Y and the top is low sensor X. */
static const uint8_t tp_corners[] = {0, 1, 3, 2};

typedef union {
    uint32_t raw;
    struct {
        uint8_t speed : 4;
        uint8_t touch : 2;
        uint8_t tap_off : 1;
        uint8_t reserved : 1;
        uint8_t magic;
        uint8_t corner : 2;
    };
} tp_config_t;

static tp_config_t tp_cfg;
static bool        tp_snipe = false;

static void tp_defaults(void) {
    tp_cfg.raw   = 0;
    tp_cfg.speed = TP_SPEED_DEFAULT;
    tp_cfg.touch = TP_TOUCH_DEFAULT;
    tp_cfg.magic = TP_MAGIC;
}

static void tp_apply_speed(void) {
    cirque_pinnacle_set_scale(tp_speeds[tp_cfg.speed]);
}

static void tp_apply_corner(void) {
    cirque_pinnacle_set_tap_corner(tp_corners[tp_cfg.corner]);
}

/* Same order as cirque_pinnacle_init(): set attenuation, recalibrate, re-enable the data feed. */
static void tp_apply_touch(void) {
    if (!touchpad_init) return; /* this half has no trackpad */
    if (cirque_pinnacle_set_adc_attenuation(tp_touch_levels[tp_cfg.touch])) {
        cirque_pinnacle_calibrate();
    }
    cirque_pinnacle_enable_feed(true);
}

void eeconfig_init_user(void) {
    tp_defaults();
    eeconfig_update_user(tp_cfg.raw);
}

void keyboard_post_init_user(void) {
    tp_cfg.raw = eeconfig_read_user();
    if (tp_cfg.magic != TP_MAGIC || tp_cfg.speed > TP_SPEED_MAX) {
        tp_defaults();
    }
    tp_apply_speed();
    tp_apply_corner();
    if (tp_cfg.touch != TP_TOUCH_DEFAULT) {
        tp_apply_touch();
    }
}

layer_state_t layer_state_set_user(layer_state_t state) {
    if (steer_lock && !layer_state_cmp(state, WOW_LAYER)) {
        steer_lock = false;
        unregister_code(KC_BTN2);
    }
    return state;
}

bool process_record_user(uint16_t keycode, keyrecord_t *record) {
    const bool pressed = record->event.pressed;
    const keypos_t pos = record->event.key;

    if (pos.col == CORNER_COL && pos.row == CORNER_L_ROW) corner_l = pressed;
    if (pos.col == CORNER_COL && pos.row == CORNER_R_ROW) corner_r = pressed;
    if (pressed && corner_l && corner_r && (layer_state_is(WOW_LAYER) || layer_state_is(ARC_LAYER))) {
        layer_move(0);
        return false;
    }

    switch (keycode) {
        case TP_STLK:
            if (pressed) {
                steer_lock = !steer_lock;
                if (steer_lock) {
                    register_code(KC_BTN2);
                } else {
                    unregister_code(KC_BTN2);
                }
            }
            return false;
        case TP_DRAG:
            if (pressed) {
                drag_lock = !drag_lock;
                if (drag_lock) {
                    register_code(KC_BTN1);
                } else {
                    unregister_code(KC_BTN1);
                }
            }
            return false;
        case KC_BTN1:
            /* Its release lets go of the left button, so a held Drag lock ends here. */
            if (!pressed) drag_lock = false;
            return true;
        case KC_BTN2:
            if (pressed && drag_lock) {
                drag_lock = false;
                unregister_code(KC_BTN1);
            }
            /* Its release lets go of the right button, so a held Steer lock ends here. */
            if (!pressed) steer_lock = false;
            return true;
        case TP_FAST:
            if (pressed && tp_cfg.speed < TP_SPEED_MAX) {
                tp_cfg.speed++;
                tp_apply_speed();
                eeconfig_update_user(tp_cfg.raw);
            }
            return false;
        case TP_SLOW:
            if (pressed && tp_cfg.speed > 0) {
                tp_cfg.speed--;
                tp_apply_speed();
                eeconfig_update_user(tp_cfg.raw);
            }
            return false;
        case TP_SNIPE:
            tp_snipe = pressed;
            return false;
        case TP_TAPT:
            if (pressed) {
                tp_cfg.tap_off ^= 1;
                eeconfig_update_user(tp_cfg.raw);
            }
            return false;
        case TP_CRNR:
            if (pressed) {
                tp_cfg.corner++; /* two bits: wraps from top left back to top right */
                tp_apply_corner();
                eeconfig_update_user(tp_cfg.raw);
            }
            return false;
        case TP_TCHU:
            if (pressed && tp_cfg.touch < TP_TOUCH_MAX) {
                tp_cfg.touch++;
                tp_apply_touch();
                eeconfig_update_user(tp_cfg.raw);
            }
            return false;
        case TP_TCHD:
            if (pressed && tp_cfg.touch > 0) {
                tp_cfg.touch--;
                tp_apply_touch();
                eeconfig_update_user(tp_cfg.raw);
            }
            return false;
    }
    return true;
}

/* Turns finger travel into wheel steps: finger up scrolls up, finger right scrolls right. */
static report_mouse_t tp_scroll(report_mouse_t mouse_report, bool sideways) {
    static int16_t acc_h = 0, acc_v = 0;
    int16_t        step = tp_speeds[tp_cfg.speed] / FN_SCROLL_DIV;
    acc_h = sideways ? acc_h + mouse_report.x : 0;
    acc_v -= mouse_report.y;
    mouse_report.h = acc_h / step;
    mouse_report.v = acc_v / step;
    acc_h %= step;
    acc_v %= step;
    mouse_report.x = 0;
    mouse_report.y = 0;
    return mouse_report;
}

/* Runs on the trackpad's own report, before the mouse-button keys are merged in, so turning
 * tap-to-click off never affects the LClick / RClick keys. */
report_mouse_t pointing_device_task_user(report_mouse_t mouse_report) {
    if (tp_cfg.tap_off) {
        mouse_report.buttons = 0;
    }
    if (layer_state_is(FN_LAYER)) {
        return tp_scroll(mouse_report, true);
    }
    if (get_highest_layer(layer_state) == 0) {
        /* Base only: a stroke that starts on the right edge and runs along it is the wheel. Until
         * the driver knows which way the finger is going (about 1.5 mm) nothing moves. */
        switch (cirque_pinnacle_edge_state()) {
            case CIRQUE_PINNACLE_EDGE_SCROLL:
                return tp_scroll(mouse_report, false);
            case CIRQUE_PINNACLE_EDGE_PENDING:
                mouse_report.x = 0;
                mouse_report.y = 0;
                return mouse_report;
        }
    }
    if (tp_snipe) {
        static int16_t rem_x = 0, rem_y = 0;
        int16_t        tx = mouse_report.x + rem_x, ty = mouse_report.y + rem_y;
        mouse_report.x = tx / 4;
        mouse_report.y = ty / 4;
        rem_x          = tx % 4;
        rem_y          = ty % 4;
    }
    return mouse_report;
}

const uint16_t PROGMEM keymaps[][MATRIX_ROWS][MATRIX_COLS] = {

    [0] = LAYOUT(
        XXXXXXX, XXXXXXX, XXXXXXX, XXXXXXX, XXXXXXX, XXXXXXX,                   NK_TOGG, XXXXXXX, XXXXXXX, XXXXXXX, XXXXXXX, XXXXXXX,
        KC_ESC,  KC_Q,    KC_W,    KC_E,    KC_R,    KC_T,                      KC_Y,    KC_U,    KC_I,    KC_O,    KC_P,    KC_BSPC,
        KC_LSFT,  KC_A,   KC_S,    KC_D,    KC_F,    KC_G,                      KC_H,    KC_J,    KC_K,    KC_L,    KC_SCLN, KC_ENT,
        KC_LCTL, KC_Z,    KC_X,    KC_C,    KC_V,    KC_B,                      KC_N,    KC_M,    KC_COMM, KC_DOT,  KC_SLSH, KC_QUOT,
        XXXXXXX, XXXXXXX, XXXXXXX, KC_LALT, MO(2),   KC_SPC, XXXXXXX, XXXXXXX, KC_RSFT,  MO(1),   XXXXXXX, XXXXXXX, XXXXXXX, TO(2)
        ),

    [1] = LAYOUT(
        XXXXXXX, XXXXXXX, XXXXXXX, XXXXXXX, XXXXXXX, XXXXXXX,                   NK_TOGG, XXXXXXX, XXXXXXX, XXXXXXX, XXXXXXX, XXXXXXX,
        KC_TILD, XXXXXXX, KC_EXLM, KC_AT,   KC_HASH, KC_EQL,                    KC_F1, KC_F2, KC_F3, KC_F12, XXXXXXX, KC_DEL,
        LALT(KC_TAB), XXXXXXX, KC_DLR, KC_PERC, KC_CIRC, KC_UNDS,               KC_F4, KC_F5, KC_F6, KC_F11, XXXXXXX, KC_TRNS,
        KC_TRNS, XXXXXXX, KC_AMPR, KC_ASTR, KC_LPRN, KC_RPRN,                   KC_F7, KC_F8, KC_F9, KC_F10, KC_BSLS, KC_TRNS,
        XXXXXXX, XXXXXXX, XXXXXXX, KC_LALT, XXXXXXX,   KC_SPC, XXXXXXX, XXXXXXX,  KC_RSFT, XXXXXXX, XXXXXXX, XXXXXXX, XXXXXXX, TO(3)
        ),

    [2] = LAYOUT(
        XXXXXXX, XXXXXXX, XXXXXXX, XXXXXXX, XXXXXXX, XXXXXXX,                   NK_TOGG, XXXXXXX, XXXXXXX, XXXXXXX, XXXXXXX, XXXXXXX,
        KC_ESC,  KC_PSLS, KC_1,    KC_2,    KC_3,    KC_PLUS,                   KC_PGUP, KC_HOME, KC_UP,   KC_END,  XXXXXXX, KC_BSPC,
        KC_TAB,  KC_PAST, KC_4,    KC_5,    KC_6,    KC_MINS,                   KC_PGDN, KC_LEFT, KC_DOWN, KC_RGHT, KC_TRNS, KC_ENT,
        KC_LCTL, KC_DOT,  KC_7,    KC_8,    KC_9,    KC_0,                      KC_LBRC, KC_RBRC, KC_TRNS, KC_TRNS, KC_SLSH, KC_TRNS,
        XXXXXXX, XXXXXXX, XXXXXXX, OSM(MOD_LALT), KC_LGUI, KC_ENT, XXXXXXX, XXXXXXX, KC_RSFT, KC_TRNS, XXXXXXX, XXXXXXX, XXXXXXX, TO(0)
        ),

    [3] = LAYOUT(
        XXXXXXX, XXXXXXX, XXXXXXX, XXXXXXX, XXXXXXX, XXXXXXX,                   XXXXXXX, XXXXXXX, XXXXXXX, XXXXXXX, XXXXXXX, XXXXXXX,
        XXXXXXX, XXXXXXX, XXXXXXX, KC_INS,  KC_SCRL, KC_PAUS,                   XXXXXXX, XXXXXXX, XXXXXXX, XXXXXXX, KC_PSCR, XXXXXXX,
        KC_CAPS, XXXXXXX, XXXXXXX, XXXXXXX, XXXXXXX, XXXXXXX,                   XXXXXXX, XXXXXXX, XXXXXXX, XXXXXXX, XXXXXXX, XXXXXXX,
        XXXXXXX, XXXXXXX, XXXXXXX, XXXXXXX, XXXXXXX, XXXXXXX,                   NK_TOGG, XXXXXXX, XXXXXXX, XXXXXXX, XXXXXXX, XXXXXXX,
        XXXXXXX, XXXXXXX, XXXXXXX, XXXXXXX, XXXXXXX, XXXXXXX, XXXXXXX, XXXXXXX, XXXXXXX, XXXXXXX, XXXXXXX, XXXXXXX, XXXXXXX, TO(0)
        )
};
#if defined(ENCODER_MAP_ENABLE)
const uint16_t PROGMEM encoder_map[][NUM_ENCODERS][2] = {
    [0] =   {
            //Encoder 1
            ENCODER_CCW_CW(XXXXXXX, XXXXXXX),
            //Encoder 2
            ENCODER_CCW_CW(XXXXXXX, XXXXXXX),
            },
    [1] =   {
            //Encoder 1
            ENCODER_CCW_CW(KC_TRNS, KC_TRNS),
            //Encoder 2
            ENCODER_CCW_CW(KC_TRNS, KC_TRNS),
            },
    [2] =   {
            //Encoder 1
            ENCODER_CCW_CW(KC_TRNS, KC_TRNS),
            //Encoder 2
            ENCODER_CCW_CW(KC_TRNS, KC_TRNS),
            },
    [3] =   {
            //Encoder 1
            ENCODER_CCW_CW(KC_TRNS, KC_TRNS),
            //Encoder 2
            ENCODER_CCW_CW(KC_TRNS, KC_TRNS),
            },
};
#endif
