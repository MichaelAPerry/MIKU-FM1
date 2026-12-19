/* SPDX-License-Identifier: GPL-3.0-only */
/* Damaged and random input to every file and USB decoder, built with the address and undefined-behaviour sanitizers.
 * Buffers are exact-size heap blocks, so one byte read past the end stops the test. What a decoder accepts must also
 * survive a save and load, and play. Deterministic: the same inputs every run. */
#include "firmware/app/engine.h"
#include "firmware/song/dx7_sysex.h"
#include "firmware/song/mkx.h"
#include "firmware/song/phrase.h"
#include "firmware/ui/performance.h"
#include "shared/song_io.h"
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int fails;
#define CHECK(c) do { if (!(c)) { fails++; printf("FAIL %s:%d %s\n", __FILE__, __LINE__, #c); } } while (0)
static uint32_t seed = 0x4D494B55u;
static uint32_t rnd(uint32_t n) { seed ^= seed << 13; seed ^= seed >> 17; seed ^= seed << 5; return n ? seed % n : seed; }
static uint8_t *exact(const uint8_t *p, uint32_t n) { uint8_t *b = malloc(n ? n : 1); if (!b) abort(); if (n) memcpy(b, p, n); return b; }
static void le32(uint8_t *p, uint32_t v) { for (int i = 0; i < 4; i++) p[i] = (uint8_t)(v >> (8 * i)); }
static Song g, back, untouched; static Engine e;
static uint8_t big[SONG_ENC_CAP + 64];
static void play(const Song *s) {
    static int32_t out[512];
    memset(&e, 0, sizeof e); en_init(&e, (Song *)(uintptr_t)s);
    en_post(&e, EN_PLAY, 0, 0, 0);
    for (int i = 0; i < 40; i++) { memset(out, 0, sizeof out); en_render(&e, out, 256); }
}
static void phrase_make(Phrase *p, const char *text, uint32_t lang) {
    int at; memset(p, 0, sizeof *p); p->bpm = 120; p->deflen = 2; memcpy(p->name, "TEST        ", 12);
    CHECK(!ph_compile(text, lang, p, &at));
}
static void songs(void) {
    uint32_t n, accepted = 0; Phrase p; uint32_t used;
    /* every version number at every historical size, CRC and length field correct: the v6 count must not be read past the end */
    static const uint32_t size[] = {SONG_ENC_V1, SONG_ENC_V2, SONG_ENC_SIZE, SONG_ENC_MAX, SONG_ENC_V6(0)};
    for (uint32_t v = 0; v < 9; v++) for (uint32_t i = 0; i < sizeof size / sizeof *size; i++) {
        memset(big, 0, sizeof big); memcpy(big, "MKS2", 4); big[4] = (uint8_t)v; le32(big + 6, size[i]); le32(big + size[i] - 4, sg_crc32(big, size[i] - 4));
        uint8_t *b = exact(big, size[i]); memset(&back, 0x5A, sizeof back); untouched = back;
        CHECK(song_decode(&back, b, size[i]) != SIO_OK); CHECK(!memcmp(&back, &untouched, sizeof back)); free(b);
    }
    song_demo(&g); phrase_make(&p, "Miku sings for you", PH_EN); CHECK(!ph_place(&g, 0, 4, &p, 60, &used));
    n = song_encode(&g, big, sizeof big); CHECK(n > SONG_ENC_MAX);
    uint8_t *good = exact(big, n);
    for (uint32_t k = 0; k < n; k += 97) { uint8_t *b = exact(good, k); CHECK(song_decode(&back, b, k) != SIO_OK); free(b); }
    for (uint32_t k = 0; k < 6000; k++) {
        uint8_t *b = exact(good, n); uint32_t m = 1 + rnd(4);
        while (m--) b[rnd(3) ? rnd(n - 4) : 4 + rnd(50)] = (uint8_t)rnd(256);
        le32(b + n - 4, sg_crc32(b, n - 4));                    /* a valid CRC: the field checks are on their own */
        if (song_decode(&back, b, n) == SIO_OK) {
            uint8_t *again = malloc(SONG_ENC_CAP); if (!again) abort();
            uint32_t len = song_encode(&back, again, SONG_ENC_CAP);
            CHECK(len && song_decode(&g, again, len) == SIO_OK && !memcmp(&g, &back, sizeof g));
            if (!(accepted++ % 16)) play(&back);
            free(again);
        }
        free(b);
    }
    CHECK(accepted > 50); free(good);
}
static void phrases(void) {
    Phrase p, q; uint8_t rec[PH_REC]; uint32_t accepted = 0, used;
    for (uint32_t k = 0; k < 20000; k++) {
        phrase_make(&p, k & 1 ? "sa-ku-ra sa-ku-ra" : "Miku sings for you", k & 1); CHECK(!ph_encode(&p, rec));
        uint32_t m = 1 + rnd(3);
        while (m--) rec[rnd(2) ? 160 + rnd(16u * p.n) : 4 + rnd(160)] = (uint8_t)rnd(rnd(2) ? 256 : 45);
        le32(rec + 1020, sg_crc32(rec, 1020));
        uint8_t *b = exact(rec, PH_REC);
        if (!ph_decode(b, &q)) {
            accepted++;
            for (uint32_t i = 0; i < q.n; i++) CHECK(memchr(q.s[i].spell, 0, sizeof q.s[i].spell));   /* the screen prints these as C strings */
            uint8_t r2[PH_REC]; CHECK(!ph_encode(&q, r2) && !memcmp(r2, rec, PH_REC));
            song_demo(&g);
            if (!ph_place(&g, 0, 4, &q, 60, &used)) {
                uint32_t len = song_encode(&g, big, sizeof big); CHECK(len && song_decode(&back, big, len) == SIO_OK);
                if (!(accepted % 64)) play(&g);
            }
        }
        free(b);
    }
    CHECK(accepted > 500);
}
static uint8_t store[PH_N][PH_REC];
static int get(void *u, uint8_t i, uint8_t r[PH_REC]) { (void)u; memcpy(r, store[i], PH_REC); return 0; }
static int put(void *u, uint8_t i, const uint8_t r[PH_REC]) { (void)u; memcpy(store[i], r, PH_REC); return 0; }
static int list(void *u, uint8_t l[MKX_LIST_SIZE]) { (void)u; memset(l, ' ', MKX_LIST_SIZE); for (int i = 0; i < PH_N; i++) l[i * 14] = l[i * 14 + 1] = 0; return 0; }
static void usb(void) {
    uint8_t *scratch = malloc(MKX_RAW_CAP), *song = malloc(SONG_ENC_CAP), *reply = malloc(MKX_FRAME_CAP), *raw = malloc(MKX_PAYLOAD_MAX), *frame = malloc(MKX_FRAME_CAP);
    MkxHost h; memset(&h, 0, sizeof h);
    if (!scratch || !song || !reply || !raw || !frame) abort();
    h.scratch = scratch; h.song_buffer = song; h.song = &back; h.phrase_get = get; h.phrase_put = put; h.bank_list = list; h.version = "test";
    for (uint32_t k = 0; k < 60000; k++) {
        uint32_t n = rnd(3) ? rnd(8) : rnd(MKX_PAYLOAD_MAX + 1); uint8_t cmd = (uint8_t)(rnd(8) ? 1 + rnd(12) : rnd(128));
        for (uint32_t i = 0; i < n; i++) raw[i] = (uint8_t)(rnd(4) ? rnd(64) : rnd(256));
        int len = mkx_frame_build(cmd, (uint8_t)rnd(128), raw, n, frame, MKX_FRAME_CAP); CHECK(len > 0); if (len <= 0) break;
        uint32_t take = rnd(4) ? (uint32_t)len : rnd((uint32_t)len + 1);
        uint8_t *b = exact(frame, take); if (take && !rnd(4)) b[rnd(take)] = (uint8_t)rnd(256);
        uint32_t skip = take && rnd(2); int r = mkx_handle(b + skip, take - skip, &h, reply, MKX_FRAME_CAP);   /* the device gets frames without F0 */
        CHECK(r <= (int)MKX_FRAME_CAP); free(b);
    }
    free(scratch); free(song); free(reply); free(raw); free(frame);
}
static void dx7(void) {
    uint8_t *bank = malloc(DXS_BANK_BYTES), *out = malloc(DXS_BANK_BYTES); DxsInfo in;
    if (!bank || !out) abort();
    for (uint32_t k = 0; k < 3000; k++) {
        uint32_t bulk = k & 1, n = bulk ? DXS_BULK_FRAME : DXS_SINGLE_FRAME; uint8_t *f = malloc(n); if (!f) abort();
        for (uint32_t i = 0; i < DXS_BANK_N; i++) dxs_init_voice(bank + i * DXS_VOICE);
        if (bulk) dxs_build_bulk(bank, 0, f);
        else { memset(f, 0, n); f[0] = 0x43; f[3] = 1; f[4] = 0x1B; for (uint32_t i = 5; i < n - 1; i++) f[i] = (uint8_t)rnd(rnd(3) ? 4 : 100); }
        for (uint32_t m = rnd(4); m; m--) f[5 + rnd(n - 6)] = (uint8_t)rnd(rnd(4) ? 128 : 256);
        uint32_t sum = 0; for (uint32_t i = 5; i < n - 1; i++) sum += f[i];
        f[n - 1] = (uint8_t)((0u - sum) & 127u);
        uint32_t take = rnd(4) ? n : rnd(n); uint8_t *b = exact(f, take);
        if (dxs_parse(b, take, out, &in) == DXS_OK) for (uint32_t i = 0; i < (in.kind == DXS_BULK ? DXS_BANK_N : 1u); i++) CHECK(dx_patch_valid(out + i * DXS_VOICE));
        free(b); free(f);
    }
    free(bank); free(out);
}
static void rest(void) {
    static MikuSong s; static PerfState ps; uint8_t b[256];
    for (uint32_t k = 0; k < 20000; k++) {
        uint32_t n = rnd(sizeof b); for (uint32_t i = 0; i < n; i++) b[i] = (uint8_t)rnd(rnd(2) ? 8 : 256);
        if (n >= 18) { memcpy(b, "MIK1", 4); b[4] = 1; b[5] = 0; b[6] = 120; b[7] = 0; b[13] = 0; le32(b + n - 4, sg_crc32(b, n - 4)); }
        uint8_t *x = exact(b, n); miku_song_decode(&s, x, n); free(x);
        x = exact(b, 3); perf_scene_decode(&ps, x); free(x);
    }
}
int main(void) { setvbuf(stdout, 0, _IONBF, 0); songs(); phrases(); usb(); dx7(); rest(); printf(fails ? "%d FAILED\n" : "damaged input OK\n", fails); return fails != 0; }
