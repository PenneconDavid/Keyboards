/*
 * keebv2: wired Keebmaker Corne (crkbd rev1, Pro Micro / ATmega32U4, two 128x32 OLEDs).
 *
 * Mirrors the wireless Eyelash Corne ZMK keymap v4.1 (ZmkConfig main, config/eyelash_corne.keymap,
 * signed off and hardware-tested 2026-10-17) plus its 2026-10-19 to 10-21 changes, ported here on
 * 2026-12-04 (2026-12-07 changes below): Base right inner thumb = Space; Symbols corners ~ (top-left), Del (top-right),
 * Ctrl (bottom-left); ^ and & on the Symbols C and V keys. The wired board has no encoder and no 5-way stick,
 * so the 48 ZMK positions map onto 42 keys: the six stick/encoder bindings (volume knob, mute,
 * arrows + Enter on Base, mouse movement + left click elsewhere) have no home here and are dropped.
 * Everything else is 1:1.
 *
 * Layers
 *   0 _BASE       QWERTY. Thumbs: GUI | Fn/Bksp | Symbols/Space || Space | Enter | RAlt
 *   1 _SYM        hold Space. Symbols left, numpad right, Tab / Enter / Shift+Tab on the right thumbs.
 *   2 _GAME_WASD  gaming left half (H on T, M on R, G on G, thumbs R Tab Space); right half =
 *                 the letters the left half lacks, `, =, 1-5, Esc, exit, Enter, More.
 *   3 _FN         hold Backspace. F-keys, nav, lighting/media, Excel helpers, game selectors.
 *   4 _GAME_ESDF  hand on ESDF (keys send WASD); Esc/Shift/Ctrl on the pinky column;
 *                 far-left H, M, Alt; G above F; thumbs R Tab Space; Z top right.
 *   5 _GAME_MORE  in a game, hold the right outer thumb: F1-F12, - and 6-0 on the right half.
 *
 * Enter a game: hold Backspace (Fn) and tap WASD / ESDF on the right bottom row.
 * Leave a game: right inner thumb (TO(0)), or both top corner keys together on any game layer
 * (on ESDF also the left Esc + the top-right corner). Combo, 50 ms window, 150 ms prior idle,
 * game layers only.
 * 2026-12-07 (David): = right of 0 on the game layers; the corner exit works on every game layer.
 * 2026-12-09 (David): ` on the inner key of the right bottom row of the game layers (his auto-run
 * key in WoW).
 * 2026-12-14 (David): the _ARC and _ARC_E overlay layers are cut. _GAME_WASD takes the ARC mapping
 * (G on the G key, where Alt was; no Alt on this layer). _GAME_ESDF: G above F (was a second R).
 * Right half of both game layers: 1 2 3 4 5 Esc / Y U I O P = / ` J K L N T; the 6-0 row moved to
 * the new _GAME_MORE layer, held with the right outer thumb. Same as the wireless Corne.
 * 2026-12-15 (David): game layers: H and Tab swapped (Tab on the middle left thumb). Right half:
 * letters on their Base keys (Y U I O P / J K L / N), T on the H key, ` and = on the ; and ' keys,
 * 1-5 on the bottom row from the M key outward; top-right corner Esc on WASD, Z on ESDF. _GAME_MORE:
 * F1-F6 on the top row, F7-F12 on the home row, - on the N key and 6-0 over 1-5.
 *
 * VIA stays enabled (6 dynamic layers). VIA overrides this file after the first flash, so export a
 * dated JSON as firmware-out/wired-corne/via-layout-<date>.json after flashing and every live edit.
 */
#include QMK_KEYBOARD_H

enum custom_layers {
    _BASE = 0,
    _SYM,
    _GAME_WASD,
    _FN,
    _GAME_ESDF,
    _GAME_MORE,
};

#ifdef OLED_ENABLE
#    include "oled_graphics.h"
#endif

// Tap once = Shift (hold works), tap twice = Caps Lock. VIA shows it as TD(0).
enum tap_dances {
    TD_SFT_CAPS,
};

tap_dance_action_t tap_dance_actions[] = {
    [TD_SFT_CAPS] = ACTION_TAP_DANCE_DOUBLE(KC_LSFT, KC_CAPS),
};

#define SFT_CAP TD(TD_SFT_CAPS)

// Right half in both game layers: every letter the left half lacks on its Base key (Y U I O P,
// J K L, N), T on the H key, ` on the ; key, = on the ' key, number slots 1-5 on the bottom row from
// the M key outward. Top-right corner (also half of the exit combo): Esc on WASD, Z on ESDF.
// Right thumbs: exit (inner), Enter (middle), hold for _GAME_MORE (outer).
// Left thumbs: R (reload), Tab (inventory), Space.
// (Written out per layer: the LAYOUT macro cannot take comma-containing macros as arguments.)
// Game layers use plain keycodes only: no layer-taps, no GUI, no way to Fn/Symbols inside a game.
const uint16_t PROGMEM keymaps[][MATRIX_ROWS][MATRIX_COLS] = {
    [_BASE] = LAYOUT_split_3x6_3(
        KC_ESC,  KC_Q,    KC_W,    KC_E,    KC_R,    KC_T,                      KC_Y,    KC_U,    KC_I,    KC_O,    KC_P,    KC_BSPC,
        SFT_CAP, KC_A,    KC_S,    KC_D,    KC_F,    KC_G,                      KC_H,    KC_J,    KC_K,    KC_L,    KC_SCLN, KC_QUOT,
        KC_LCTL, KC_Z,    KC_X,    KC_C,    KC_V,    KC_B,                      KC_N,    KC_M,    KC_COMM, KC_DOT,  KC_SLSH, KC_TAB,
                                   KC_LGUI, LT(_FN, KC_BSPC), LT(_SYM, KC_SPC),    KC_SPC,  KC_ENT,  KC_RALT
    ),

    [_SYM] = LAYOUT_split_3x6_3(
        KC_TILD, KC_EXLM, KC_AT,   KC_HASH, KC_DLR,  KC_PERC,                   KC_7,    KC_8,    KC_9,    KC_SLSH, KC_ASTR, KC_DEL,
        KC_GRV,  KC_LBRC, KC_RBRC, KC_LPRN, KC_RPRN, KC_BSLS,                   KC_4,    KC_5,    KC_6,    KC_MINS, KC_PLUS, KC_EQL,
        KC_LCTL, KC_LCBR, KC_RCBR, KC_CIRC, KC_AMPR, KC_PIPE,                   KC_1,    KC_2,    KC_3,    KC_0,    KC_DOT,  KC_UNDS,
                                            KC_TRNS, KC_TRNS, KC_TRNS,          KC_TAB,  KC_ENT,  S(KC_TAB)
    ),

    [_GAME_WASD] = LAYOUT_split_3x6_3(
        KC_ESC,  KC_Q,    KC_W,    KC_E,    KC_M,    KC_H,                      KC_Y,    KC_U,    KC_I,    KC_O,    KC_P,    KC_ESC,
        KC_LSFT, KC_A,    KC_S,    KC_D,    KC_F,    KC_G,                      KC_T,    KC_J,    KC_K,    KC_L,    KC_GRV,  KC_EQL,
        KC_LCTL, KC_Z,    KC_X,    KC_C,    KC_V,    KC_B,                      KC_N,    KC_1,    KC_2,    KC_3,    KC_4,    KC_5,
                                            KC_R,    KC_TAB,  KC_SPC,           TO(_BASE), KC_ENT, MO(_GAME_MORE)
    ),

    [_FN] = LAYOUT_split_3x6_3(
        KC_F1,   KC_F2,   KC_F3,   KC_F4,   KC_F5,   KC_F6,                     KC_HOME, KC_PGDN, KC_PGUP, KC_END,  KC_PSCR, KC_BSPC,
        KC_F7,   KC_F8,   KC_F9,   KC_F10,  KC_F11,  KC_F12,                    KC_LEFT, KC_DOWN, KC_UP,   KC_RGHT, KC_DEL,  KC_CAPS,
        RM_TOGG, RM_NEXT, KC_NO,   KC_MUTE, KC_VOLD, KC_VOLU,                   KC_INS,  A(KC_EQL), KC_NO,   TO(_GAME_WASD), TO(_GAME_ESDF), KC_NO,
                                            KC_TRNS, KC_TRNS, KC_TRNS,          KC_TAB,  KC_TRNS, S(KC_TAB)
    ),

    // Hand on ESDF; the keys SEND vanilla WASD so no game needs rebinding. Esc, Shift and Ctrl sit
    // on the pinky column (physical Q/A/Z). Far-left column: H, M (map), Alt (dodge).
    // The key above F is G (R was there too until 2026-12-14, a duplicate of the thumb).
    // Z is the top-right corner key.
    [_GAME_ESDF] = LAYOUT_split_3x6_3(
        KC_H,    KC_ESC,  KC_Q,    KC_W,    KC_E,    KC_G,                      KC_Y,    KC_U,    KC_I,    KC_O,    KC_P,    KC_Z,
        KC_M,    KC_LSFT, KC_A,    KC_S,    KC_D,    KC_F,                      KC_T,    KC_J,    KC_K,    KC_L,    KC_GRV,  KC_EQL,
        KC_LALT, KC_LCTL, KC_X,    KC_C,    KC_V,    KC_B,                      KC_N,    KC_1,    KC_2,    KC_3,    KC_4,    KC_5,
                                            KC_R,    KC_TAB,  KC_SPC,           TO(_BASE), KC_ENT, MO(_GAME_MORE)
    ),

    // Held with the right outer thumb on either game layer. Only the right half changes: F1-F12
    // on the top two rows (F12 is the Steam screenshot key), - on the N key, 6-0 where 1-5 are.
    [_GAME_MORE] = LAYOUT_split_3x6_3(
        KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS,                   KC_F1,   KC_F2,   KC_F3,   KC_F4,   KC_F5,   KC_F6,
        KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS,                   KC_F7,   KC_F8,   KC_F9,   KC_F10,  KC_F11,  KC_F12,
        KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS,                   KC_MINS, KC_6,    KC_7,    KC_8,    KC_9,    KC_0,
                                            KC_TRNS, KC_TRNS, KC_TRNS,          KC_TRNS, KC_TRNS, KC_TRNS
    ),
};

// ----------------------------------------------------------------------------------------------
// Game exit combos = TO(_BASE): both top corners on both game layers (also while More is held);
// on ESDF also the left Esc (the Q key) + the top-right corner.
// COMBO_ONLY_FROM_LAYER 0 (config.h) identifies the keys by their Base keycodes, so the two Esc
// keys are distinct: the left corner is KC_ESC on the WASD layers and KC_Q on the ESDF layers,
// the right corner is KC_BSPC. combo_should_trigger() limits each combo to its game layers, so
// Esc, Q and Backspace are not delayed anywhere else. ZMK's require-prior-idle-ms (150) is
// reproduced with last_press: a combo key pressed within 150 ms of any other key is just a key.
// ----------------------------------------------------------------------------------------------
enum combos {
    CB_EXIT_WASD,
    CB_EXIT_ESDF,
};

const uint16_t PROGMEM combo_exit_wasd[] = {KC_ESC, KC_BSPC, COMBO_END};
const uint16_t PROGMEM combo_exit_esdf[] = {KC_Q,   KC_BSPC, COMBO_END};

combo_t key_combos[] = {
    [CB_EXIT_WASD] = COMBO(combo_exit_wasd, TO(_BASE)),
    [CB_EXIT_ESDF] = COMBO(combo_exit_esdf, TO(_BASE)),
};

#define COMBO_PRIOR_IDLE_MS 150
static uint16_t last_press = 0;

bool combo_should_trigger(uint16_t combo_index, combo_t *combo, uint16_t keycode, keyrecord_t *record) {
    if (timer_elapsed(last_press) < COMBO_PRIOR_IDLE_MS) {
        return false;
    }
    switch (combo_index) {
        case CB_EXIT_WASD: // the two top corners
            return layer_state_is(_GAME_WASD) || layer_state_is(_GAME_ESDF);
        case CB_EXIT_ESDF:
            return layer_state_is(_GAME_ESDF);
    }
    return false;
}

bool process_record_user(uint16_t keycode, keyrecord_t *record) {
#ifdef OLED_ENABLE
    oled_track_space(keycode, record);
#endif
    if (record->event.pressed) {
        last_press = timer_read();
    }
    return true;
}

void keyboard_post_init_user(void) {
#ifdef OLED_ENABLE
    transaction_register_rpc(KEEB_PET_STATE, pet_receive);
#endif
#ifdef RGB_MATRIX_ENABLE
#if RGB_DIAG_FORCE
    rgb_matrix_enable_noeeprom();
    rgb_matrix_mode_noeeprom(RGB_MATRIX_RAINBOW_MOVING_CHEVRON);
    rgb_matrix_sethsv_noeeprom(128, 255, 160);
#else
    rgb_matrix_enable_noeeprom(); // Let VIA manage effects
    rgb_matrix_mode_noeeprom(RGB_MATRIX_STARTUP_MODE);
    rgb_matrix_sethsv_noeeprom(RGB_MATRIX_STARTUP_HUE, RGB_MATRIX_STARTUP_SAT, RGB_MATRIX_STARTUP_VAL);
#endif
#endif
}
