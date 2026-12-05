// Generated from the mapping David approved on 2026-12-04 (proposal v4).
// Regenerate with scripts/generate-hpd-v4.py; do not edit bindings here.
#include QMK_KEYBOARD_H
#include "ergohaven.h"
#include "src/eh_pointing.h"

_Static_assert(EH_SCR == QK_KB + 59, "Vial USER59 must be Scroll");
_Static_assert(EH_RSRV4 == QK_KB + 53 && EH_RSRV7 == QK_KB + 56, "USER53..56 must be the reserved slots");

// Vial USER53..56: vendor-reserved slots, unused by the HPD v2 firmware.
enum hpd_keycodes {
    HPD_STEER_LOCK = QK_KB + 53, // Tap: hold the right mouse button until tapped again
    HPD_PTR_RESET = QK_KB + 54, // Release all mouse buttons and return the trackball to normal mode
    HPD_DPI_DOWN = QK_KB + 55, // Trackball speed down one step (saved)
    HPD_DPI_UP = QK_KB + 56, // Trackball speed up one step (saved)
};

const uint16_t PROGMEM keymaps[][MATRIX_ROWS][MATRIX_COLS] = {
    [0] = {
        { KC_ESC, KC_1, KC_2, KC_3, KC_4, KC_5, KC_NO },
        { KC_TAB, KC_Q, KC_W, KC_E, KC_R, KC_T, KC_NO },
        { KC_LSFT, KC_A, KC_S, KC_D, KC_F, KC_G, KC_NO },
        { KC_LCTL, KC_Z, KC_X, KC_C, KC_V, KC_B, KC_NO },
        { MO(1), KC_SPACE, MO(7), MO(2), KC_LGUI, KC_LALT, KC_NO },
        { KC_NO, KC_NO, KC_NO, KC_NO, KC_NO, KC_NO, KC_MUTE },
        { KC_BSPC, KC_0, KC_9, KC_8, KC_7, KC_6, KC_NO },
        { KC_BSLS, KC_P, KC_O, KC_I, KC_U, KC_Y, KC_NO },
        { KC_QUOT, KC_SCLN, KC_L, KC_K, KC_J, KC_H, KC_NO },
        { KC_ENT, KC_SLSH, KC_DOT, KC_COMM, KC_M, KC_N, KC_NO },
        { KC_DOWN, KC_LEFT, KC_BTN2, KC_BTN1, KC_RIGHT, KC_UP, KC_NO },
        { KC_NO, KC_NO, KC_NO, KC_NO, KC_NO, KC_NO, KC_NO },
    },
    [1] = {
        { KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_NO },
        { KC_TAB, KC_HOME, KC_UP, KC_END, KC_PGUP, KC_INS, KC_NO },
        { KC_LSFT, KC_LEFT, KC_DOWN, KC_RIGHT, KC_PGDN, KC_DEL, KC_NO },
        { KC_LCTL, LCTL(KC_Z), LCTL(KC_X), LCTL(KC_C), LCTL(KC_V), KC_ENT, KC_NO },
        { KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_NO },
        { KC_NO, KC_NO, KC_NO, KC_NO, KC_NO, KC_NO, KC_TRNS },
        { KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_NO },
        { KC_PSLS, KC_P9, KC_P8, KC_P7, KC_PAST, KC_NO, KC_NO },
        { KC_PMNS, KC_P6, KC_P5, KC_P4, KC_PPLS, KC_NO, KC_NO },
        { KC_PENT, KC_P3, KC_P2, KC_P1, KC_PDOT, KC_P0, KC_NO },
        { KC_TRNS, KC_TRNS, KC_BTN2, KC_BTN1, KC_TRNS, KC_TRNS, KC_NO },
        { KC_NO, KC_NO, KC_NO, KC_NO, KC_NO, KC_NO, KC_TRNS },
    },
    [2] = {
        { KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_NO },
        { KC_TAB, KC_EXLM, KC_AT, KC_HASH, KC_DLR, KC_PERC, KC_NO },
        { KC_LSFT, KC_BSLS, KC_LPRN, KC_RPRN, KC_MINS, KC_PLUS, KC_NO },
        { KC_LCTL, KC_GRV, KC_LBRC, KC_RBRC, KC_EQL, KC_UNDS, KC_NO },
        { KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_NO },
        { KC_NO, KC_NO, KC_NO, KC_NO, KC_NO, KC_NO, KC_TRNS },
        { KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_NO },
        { KC_BSLS, KC_RCBR, KC_LCBR, KC_RBRC, KC_LBRC, KC_CIRC, KC_NO },
        { KC_QUOT, KC_SCLN, KC_RPRN, KC_LPRN, KC_AMPR, KC_ASTR, KC_NO },
        { KC_PIPE, KC_TILD, KC_GT, KC_LT, KC_COLN, KC_SLSH, KC_NO },
        { KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_NO },
        { KC_NO, KC_NO, KC_NO, KC_NO, KC_NO, KC_NO, KC_TRNS },
    },
    [3] = {
        { KC_ESC, KC_1, KC_2, KC_3, KC_4, KC_5, KC_NO },
        { KC_TAB, KC_Q, KC_W, KC_E, KC_R, KC_T, KC_NO },
        { KC_LSFT, KC_A, KC_S, KC_D, KC_F, KC_G, KC_NO },
        { KC_LCTL, KC_Z, KC_X, KC_C, KC_V, KC_B, KC_NO },
        { KC_BTN2, KC_SPACE, MO(7), KC_M, KC_LALT, HPD_STEER_LOCK, KC_NO },
        { KC_NO, KC_NO, KC_NO, KC_NO, KC_NO, KC_NO, KC_MUTE },
        { KC_BSPC, KC_0, KC_9, KC_8, KC_7, KC_6, KC_NO },
        { KC_BSLS, KC_P, KC_O, KC_I, KC_U, KC_Y, KC_NO },
        { KC_QUOT, KC_SCLN, KC_L, KC_K, KC_J, KC_H, KC_NO },
        { KC_ENT, KC_SLSH, KC_DOT, KC_COMM, KC_M, KC_N, KC_NO },
        { KC_DOWN, KC_LEFT, KC_BTN2, KC_BTN1, KC_RIGHT, KC_UP, KC_NO },
        { KC_NO, KC_NO, KC_NO, KC_NO, KC_NO, KC_NO, KC_NO },
    },
    [4] = {
        { KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_NO },
        { KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_NO },
        { KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_NO },
        { KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_NO },
        { KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_NO },
        { KC_NO, KC_NO, KC_NO, KC_NO, KC_NO, KC_NO, KC_TRNS },
        { KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_NO },
        { KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_NO },
        { KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_NO },
        { KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_NO },
        { KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_NO },
        { KC_NO, KC_NO, KC_NO, KC_NO, KC_NO, KC_NO, KC_TRNS },
    },
    [5] = {
        { KC_ESC, KC_1, KC_2, KC_3, KC_4, KC_5, KC_NO },
        { KC_TAB, KC_Q, KC_W, KC_E, KC_R, KC_T, KC_NO },
        { KC_LSFT, KC_A, KC_S, KC_D, KC_F, KC_G, KC_NO },
        { KC_LCTL, KC_Z, KC_X, KC_C, KC_V, KC_B, KC_NO },
        { KC_C, KC_SPACE, MO(7), KC_M, KC_LALT, KC_LCTL, KC_NO },
        { KC_NO, KC_NO, KC_NO, KC_NO, KC_NO, KC_NO, KC_MUTE },
        { KC_BSPC, KC_0, KC_9, KC_8, KC_7, KC_6, KC_NO },
        { KC_BSLS, KC_P, KC_O, KC_I, KC_U, KC_Y, KC_NO },
        { KC_QUOT, KC_SCLN, KC_L, KC_K, KC_J, KC_H, KC_NO },
        { KC_ENT, KC_SLSH, KC_DOT, KC_COMM, KC_M, KC_N, KC_NO },
        { KC_DOWN, KC_LEFT, KC_BTN2, KC_BTN1, KC_RIGHT, KC_UP, KC_NO },
        { KC_NO, KC_NO, KC_NO, KC_NO, KC_NO, KC_NO, KC_NO },
    },
    [6] = {
        { KC_ESC, KC_1, KC_2, KC_3, KC_4, KC_5, KC_NO },
        { KC_TAB, KC_ESC, KC_Q, KC_W, KC_E, KC_R, KC_NO },
        { KC_LSFT, KC_LSFT, KC_A, KC_S, KC_D, KC_F, KC_NO },
        { KC_M, KC_LCTL, KC_Z, KC_X, KC_C, KC_V, KC_NO },
        { KC_G, KC_SPACE, MO(7), KC_T, KC_LALT, KC_B, KC_NO },
        { KC_NO, KC_NO, KC_NO, KC_NO, KC_NO, KC_NO, KC_MUTE },
        { KC_BSPC, KC_0, KC_9, KC_8, KC_7, KC_6, KC_NO },
        { KC_BSLS, KC_P, KC_O, KC_I, KC_U, KC_Y, KC_NO },
        { KC_QUOT, KC_SCLN, KC_L, KC_K, KC_J, KC_H, KC_NO },
        { KC_ENT, KC_SLSH, KC_DOT, KC_COMM, KC_M, KC_N, KC_NO },
        { KC_DOWN, KC_LEFT, KC_BTN2, KC_BTN1, KC_RIGHT, KC_UP, KC_NO },
        { KC_NO, KC_NO, KC_NO, KC_NO, KC_NO, KC_NO, KC_NO },
    },
    [7] = {
        { KC_F1, KC_F2, KC_F3, KC_F4, KC_F5, KC_F6, KC_NO },
        { KC_ESC, KC_MPRV, TO(5), TO(6), KC_MNXT, TO(3), KC_NO },
        { KC_LSFT, LGUI(KC_LEFT), LGUI(KC_DOWN), LGUI(KC_UP), LGUI(KC_RIGHT), LGUI(KC_D), KC_NO },
        { KC_LCTL, LCTL(KC_Z), LCTL(KC_X), LCTL(KC_C), LCTL(KC_V), TO(0), KC_NO },
        { KC_TRNS, HPD_PTR_RESET, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_NO },
        { KC_NO, KC_NO, KC_NO, KC_NO, KC_NO, KC_NO, KC_MPLY },
        { KC_F12, KC_F11, KC_F10, KC_F9, KC_F8, KC_F7, KC_NO },
        { KC_DEL, KC_PGUP, KC_END, KC_UP, KC_HOME, KC_CAPS, KC_NO },
        { EH_SCR, KC_NO, KC_BTN3, KC_BTN2, KC_BTN1, KC_NO, KC_NO },
        { KC_ENT, KC_PGDN, KC_RIGHT, KC_DOWN, KC_LEFT, KC_NUM, KC_NO },
        { HPD_DPI_DOWN, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, HPD_DPI_UP, KC_NO },
        { KC_NO, KC_NO, KC_NO, KC_NO, KC_NO, KC_NO, KC_TRNS },
    },
    [8] = {
        { KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_NO },
        { KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_NO },
        { KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_NO },
        { KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_NO },
        { KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_NO },
        { KC_NO, KC_NO, KC_NO, KC_NO, KC_NO, KC_NO, KC_TRNS },
        { KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_NO },
        { KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_NO },
        { KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_NO },
        { KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_NO },
        { KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_NO },
        { KC_NO, KC_NO, KC_NO, KC_NO, KC_NO, KC_NO, KC_TRNS },
    },
    [9] = {
        { KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_NO },
        { KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_NO },
        { KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_NO },
        { KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_NO },
        { KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_NO },
        { KC_NO, KC_NO, KC_NO, KC_NO, KC_NO, KC_NO, KC_TRNS },
        { KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_NO },
        { KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_NO },
        { KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_NO },
        { KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_NO },
        { KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_NO },
        { KC_NO, KC_NO, KC_NO, KC_NO, KC_NO, KC_NO, KC_TRNS },
    },
    [10] = {
        { KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_NO },
        { KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_NO },
        { KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_NO },
        { KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_NO },
        { KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_NO },
        { KC_NO, KC_NO, KC_NO, KC_NO, KC_NO, KC_NO, KC_TRNS },
        { KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_NO },
        { KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_NO },
        { KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_NO },
        { KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_NO },
        { KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_NO },
        { KC_NO, KC_NO, KC_NO, KC_NO, KC_NO, KC_NO, KC_TRNS },
    },
    [11] = {
        { KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_NO },
        { KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_NO },
        { KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_NO },
        { KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_NO },
        { KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_NO },
        { KC_NO, KC_NO, KC_NO, KC_NO, KC_NO, KC_NO, KC_TRNS },
        { KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_NO },
        { KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_NO },
        { KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_NO },
        { KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_NO },
        { KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_NO },
        { KC_NO, KC_NO, KC_NO, KC_NO, KC_NO, KC_NO, KC_TRNS },
    },
    [12] = {
        { KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_NO },
        { KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_NO },
        { KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_NO },
        { KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_NO },
        { KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_NO },
        { KC_NO, KC_NO, KC_NO, KC_NO, KC_NO, KC_NO, KC_TRNS },
        { KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_NO },
        { KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_NO },
        { KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_NO },
        { KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_NO },
        { KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_NO },
        { KC_NO, KC_NO, KC_NO, KC_NO, KC_NO, KC_NO, KC_TRNS },
    },
    [13] = {
        { KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_NO },
        { KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_NO },
        { KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_NO },
        { KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_NO },
        { KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_NO },
        { KC_NO, KC_NO, KC_NO, KC_NO, KC_NO, KC_NO, KC_TRNS },
        { KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_NO },
        { KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_NO },
        { KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_NO },
        { KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_NO },
        { KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_NO },
        { KC_NO, KC_NO, KC_NO, KC_NO, KC_NO, KC_NO, KC_TRNS },
    },
    [14] = {
        { KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_NO },
        { KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_NO },
        { KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_NO },
        { KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_NO },
        { KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_NO },
        { KC_NO, KC_NO, KC_NO, KC_NO, KC_NO, KC_NO, KC_TRNS },
        { KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_NO },
        { KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_NO },
        { KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_NO },
        { KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_NO },
        { KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_NO },
        { KC_NO, KC_NO, KC_NO, KC_NO, KC_NO, KC_NO, KC_TRNS },
    },
    [15] = {
        { KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_NO },
        { KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_NO },
        { KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_NO },
        { KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_NO },
        { KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_NO },
        { KC_NO, KC_NO, KC_NO, KC_NO, KC_NO, KC_NO, KC_TRNS },
        { KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_NO },
        { KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_NO },
        { KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_NO },
        { KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_NO },
        { KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_NO },
        { KC_NO, KC_NO, KC_NO, KC_NO, KC_NO, KC_NO, KC_TRNS },
    },
};

#ifdef ENCODER_MAP_ENABLE
const uint16_t PROGMEM encoder_map[][NUM_ENCODERS][NUM_DIRECTIONS] = {
    [0] = { ENCODER_CCW_CW(KC_VOLD, KC_VOLU) },
    [1] = { ENCODER_CCW_CW(KC_VOLD, KC_VOLU) },
    [2] = { ENCODER_CCW_CW(KC_VOLD, KC_VOLU) },
    [3] = { ENCODER_CCW_CW(KC_VOLD, KC_VOLU) },
    [4] = { ENCODER_CCW_CW(KC_VOLD, KC_VOLU) },
    [5] = { ENCODER_CCW_CW(KC_VOLD, KC_VOLU) },
    [6] = { ENCODER_CCW_CW(KC_VOLD, KC_VOLU) },
    [7] = { ENCODER_CCW_CW(KC_VOLD, KC_VOLU) },
    [8] = { ENCODER_CCW_CW(KC_VOLD, KC_VOLU) },
    [9] = { ENCODER_CCW_CW(KC_VOLD, KC_VOLU) },
    [10] = { ENCODER_CCW_CW(KC_VOLD, KC_VOLU) },
    [11] = { ENCODER_CCW_CW(KC_VOLD, KC_VOLU) },
    [12] = { ENCODER_CCW_CW(KC_VOLD, KC_VOLU) },
    [13] = { ENCODER_CCW_CW(KC_VOLD, KC_VOLU) },
    [14] = { ENCODER_CCW_CW(KC_VOLD, KC_VOLU) },
    [15] = { ENCODER_CCW_CW(KC_VOLD, KC_VOLU) },
};
#endif

// ---------------------------------------------------------------------------
// Pointer behaviour (config.h defines EH_PROCESS_RECORD_USER_FIRST, so the keys
// below are handled here and never reach Ergohaven's own pointer-mode code).
//
// Why: on the v3 firmware David found the ball left in Scroll mode (pointer
// frozen, WoW camera zooming). Here Scroll exists only while its key is
// physically down: housekeeping re-derives the mode from the switch matrix on
// every pass, so no lost key release, stored setting or host message can leave
// it on. The mode is also no longer written to flash on each press.
// ---------------------------------------------------------------------------
#define HPD_VENDOR_DPI 400
#define HPD_DEFAULT_DPI 1600
#define HPD_DPI_STEP 200
#define HPD_DPI_MIN 200
#define HPD_DPI_MAX 3200
#define HPD_WOW_LAYER 3

extern pointing_mode_t pointing_mode; // eh_pointing.c

static bool     scroll_held = false;
static keypos_t scroll_key;
static bool     steer_lock = false;

static void steer_lock_set(bool on) {
    if (steer_lock == on) return;
    steer_lock = on;
    if (on) {
        register_code(KC_BTN2);
    } else {
        unregister_code(KC_BTN2);
    }
}

static void pointer_reset(void) {
    scroll_held = false;
    steer_lock  = false;
    for (uint8_t kc = KC_BTN1; kc <= KC_BTN5; kc++) {
        unregister_code(kc);
    }
    set_pointing_mode_from_hid(POINTING_MODE_NORMAL); // RAM only, nothing saved
}

// One step slower or faster, saved on the keyboard like a DPI chosen in Vial.
// 400 is skipped: keyboard_post_init_user treats it as "never set".
static void dpi_step(bool up) {
    int16_t cpi = (int16_t)((get_cpi() / HPD_DPI_STEP) * HPD_DPI_STEP);
    cpi += up ? HPD_DPI_STEP : -HPD_DPI_STEP;
    if (cpi == HPD_VENDOR_DPI) cpi += up ? HPD_DPI_STEP : -HPD_DPI_STEP;
    if (cpi < HPD_DPI_MIN) cpi = HPD_DPI_MIN;
    if (cpi > HPD_DPI_MAX) cpi = HPD_DPI_MAX;
    set_cpi((uint16_t)cpi);
}

bool process_record_user(uint16_t keycode, keyrecord_t *record) {
    const bool pressed = record->event.pressed;
    switch (keycode) {
        case EH_SCR:
            scroll_held = pressed;
            if (pressed) scroll_key = record->event.key;
            return false;
        case EH_SNP:
        case EH_TXT:
        case EH_USR1:
        case EH_USR2:
        case EH_USR3:
            return false; // not used on this keyboard; never latch a mode
        case HPD_STEER_LOCK:
            if (pressed) steer_lock_set(!steer_lock);
            return false;
        case HPD_PTR_RESET:
            if (pressed) pointer_reset();
            return false;
        case HPD_DPI_DOWN:
        case HPD_DPI_UP:
            if (pressed) dpi_step(keycode == HPD_DPI_UP);
            return false;
        case KC_BTN2:
            // Any right-click key (Steer included) lets go of a locked steer.
            if (pressed && steer_lock) {
                steer_lock_set(false);
                return false;
            }
            return true;
    }
    return true;
}

void housekeeping_task_user(void) {
    if (!is_keyboard_master()) return;
    if (scroll_held && !matrix_is_on(scroll_key.row, scroll_key.col)) {
        scroll_held = false;
    }
    const pointing_mode_t want = scroll_held ? POINTING_MODE_SCROLL : POINTING_MODE_NORMAL;
    if (pointing_mode != want) {
        set_pointing_mode_from_hid(want);
    }
    if (steer_lock && !IS_LAYER_ON(HPD_WOW_LAYER)) {
        steer_lock_set(false);
    }
}

// Policy: never turn writing keys into mouse keys automatically. The vendor
// setters only write EEPROM when the value changes. Orientation and
// sensitivities remain untouched.
//
// Baked-in trackball speed: the vendor default is 400 DPI, which is what a
// fresh or wiped settings block holds. Whenever the stored value is still that
// vendor default it is replaced by HPD_DEFAULT_DPI, once, and saved. Any other
// value chosen in Vial or with the speed keys is kept across reboots.
void keyboard_post_init_user(void) {
    if (get_split_pointing_auto_mouse_enable()) {
        set_split_pointing_auto_mouse_enable(false);
    }
    if (get_sticky_mode()) {
        set_sticky_mode(false);
    }
    if (get_cpi() == HPD_VENDOR_DPI) {
        set_cpi(HPD_DEFAULT_DPI);
    }
    set_pointing_mode(POINTING_MODE_NORMAL);
}
