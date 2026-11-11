// Generated from the user-approved 2026-10-25 v3 proposal.
// Regenerate with scripts/generate-hpd-v2.py; do not edit bindings here.
#include QMK_KEYBOARD_H
#include "ergohaven.h"
#include "src/eh_pointing.h"

_Static_assert(EH_SNP == QK_KB + 58, "Vial USER58 must be Sniper");
_Static_assert(EH_SCR == QK_KB + 59, "Vial USER59 must be Scroll");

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
        { KC_ESC, KC_MPRV, TO(5), TO(6), KC_MNXT, KC_MPLY, KC_NO },
        { KC_LSFT, LGUI(KC_LEFT), LGUI(KC_DOWN), LGUI(KC_UP), LGUI(KC_RIGHT), LGUI(KC_D), KC_NO },
        { KC_LCTL, LCTL(KC_Z), LCTL(KC_X), LCTL(KC_C), LCTL(KC_V), TO(0), KC_NO },
        { KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_NO },
        { KC_NO, KC_NO, KC_NO, KC_NO, KC_NO, KC_NO, KC_MPLY },
        { KC_F12, KC_F11, KC_F10, KC_F9, KC_F8, KC_F7, KC_NO },
        { KC_DEL, KC_PGUP, KC_END, KC_UP, KC_HOME, KC_INS, KC_NO },
        { KC_CAPS, EH_SCR, KC_BTN3, KC_BTN2, KC_BTN1, EH_SNP, KC_NO },
        { KC_ENT, KC_PGDN, KC_RIGHT, KC_DOWN, KC_LEFT, KC_NUM, KC_NO },
        { KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_NO },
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

// Policy: never turn writing keys into mouse keys automatically; modes are held.
// The vendor setters only write EEPROM when the value changes. Orientation and
// sensitivities remain untouched.
//
// Baked-in trackball speed: the vendor default is 400 DPI, which is what a
// fresh or wiped settings block holds. Whenever the stored value is still that
// vendor default it is replaced by HPD_DEFAULT_DPI, once, and saved. Any other
// value chosen in Vial is kept across reboots. (Consequence: 400 itself cannot
// be kept; pick 200 or 600 in Vial instead.)
#define HPD_VENDOR_DPI 400
#define HPD_DEFAULT_DPI 1600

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
