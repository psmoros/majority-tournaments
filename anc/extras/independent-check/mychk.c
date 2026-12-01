/* mychk.c -- an independent exact checker of t = 5 tail-certificate lines (the hypotheses of the tail-certificate
 * lemma, Lemma 2.1 of f4-lower/object/PROOF.md and Lemma 4.4 of the note, plus sum u <= 99/100). Written from the
 * statement of the lemma, independently of verify_k4.py.
 * stdin: lines "i0..i6 | size | den | u0 .. u4 (n/d) | r:w;r:w;..."     usage: mychk [m1 m2]
 * Per line: 7 indices in [0,120); no point is a source; every piece r (7 digits 0..5) admissible; weights >= 0 and
 * sum to den > 0; G_i(h) <= U_i(h) for all 7 coordinates and h = 1..5 (exact, 128-bit integers with range guards);
 * sum u <= 99/100; the tuple equals its canonical form (least sorted image under the 120 relabellings); the stated
 * size equals the orbit size; the tuple is strictly larger than the previous line's (so lines are distinct); with
 * m1 m2 given, i0 = 0, i1 = m1, i2 = m2.  Any violation: message on stderr, exit 2.  Guards abort, never wrap. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <ctype.h>
typedef __int128 i128; typedef unsigned long long u64; typedef long long i64;
#define T 5
#define NP 120
static int perm[NP][T], rnk[NP][T], rel[NP][NP];
static long lineno = 0; static char *cur = NULL;
static void die(const char *why) { fprintf(stderr, "FAIL line %ld: %s\n%s\n", lineno, why, cur ? cur : ""); exit(2); }
static int pidx(const int *p) { for (int i = 0; i < NP; i++) if (!memcmp(perm[i], p, sizeof(int) * T)) return i; return -1; }
static void gen(void) {                       /* lexicographic order = itertools.permutations(range(5)) */
    int n = 0;
    for (int a = 0; a < T; a++) for (int b = 0; b < T; b++) for (int c = 0; c < T; c++) for (int d = 0; d < T; d++) for (int e = 0; e < T; e++) {
        int p[T] = {a, b, c, d, e}, seen = 0, ok = 1;
        for (int x = 0; x < T; x++) { if (seen >> p[x] & 1) ok = 0; seen |= 1 << p[x]; }
        if (ok) { memcpy(perm[n], p, sizeof p); for (int x = 0; x < T; x++) rnk[n][p[x]] = x; n++; }
    }
    if (n != NP) { fprintf(stderr, "perm table\n"); exit(3); }
    for (int g = 0; g < NP; g++) for (int i = 0; i < NP; i++) {
        int q[T]; for (int x = 0; x < T; x++) q[x] = perm[g][perm[i][x]];
        rel[g][i] = pidx(q); if (rel[g][i] < 0) { fprintf(stderr, "rel table\n"); exit(3); }
    }
}
static char *skipws(char *s) { while (*s == ' ' || *s == '\t') s++; return s; }
static i64 getint(char **ps, int allowneg) {      /* decimal integer, guarded to |x| < 2^40 */
    char *s = skipws(*ps); int neg = 0;
    if (*s == '-') { if (!allowneg) die("negative number"); neg = 1; s++; }
    if (!isdigit((unsigned char)*s)) die("number expected");
    i64 v = 0; while (isdigit((unsigned char)*s)) { v = v * 10 + (*s - '0'); if (v >= (1LL << 40)) die("number too large for the guard"); s++; }
    *ps = s; return neg ? -v : v;
}
static void expect(char **ps, char c) { char *s = skipws(*ps); if (*s != c) die("separator expected"); *ps = s + 1; }
static i64 gcd64(i64 a, i64 b) { while (b) { i64 r = a % b; a = b; b = r; } return a; }
static int cmpu64(const void *a, const void *b) { u64 x = *(const u64 *)a, y = *(const u64 *)b; return x < y ? -1 : x > y; }
static u64 key7(const int *J) { int s[7]; memcpy(s, J, sizeof s);
    for (int a = 1; a < 7; a++) { int v = s[a], b = a; while (b > 0 && s[b - 1] > v) { s[b] = s[b - 1]; b--; } s[b] = v; }
    u64 k = 0; for (int a = 0; a < 7; a++) k = k << 7 | (u64)s[a]; return k; }
int main(int argc, char **argv) {
    int m1 = argc > 2 ? atoi(argv[1]) : -1, m2 = argc > 2 ? atoi(argv[2]) : -1;
    gen();
    size_t cap = 0; ssize_t len; long n = 0; u64 total = 0, prev = 0; int have = 0;
    i128 wn = 0, wd = 1;                           /* largest bound seen, wn/wd */
    static const int fact[8] = {1, 1, 2, 6, 24, 120, 720, 5040};
    while ((len = getline(&cur, &cap, stdin)) > 0) {
        lineno++;
        while (len > 0 && (cur[len - 1] == '\n' || cur[len - 1] == '\r')) cur[--len] = 0;
        char *s = skipws(cur); if (!*s) continue;
        int I[7]; for (int i = 0; i < 7; i++) { i64 v = getint(&s, 0); if (v >= NP) die("index out of range"); I[i] = (int)v; }
        expect(&s, '|'); i64 size = getint(&s, 0);
        expect(&s, '|'); i64 den = getint(&s, 0); if (den <= 0) die("den <= 0");
        expect(&s, '|');
        i64 un[T], ud[T];
        for (int j = 0; j < T; j++) { un[j] = getint(&s, 1); char *q = skipws(s);
            if (*q == '/') { s = q + 1; ud[j] = getint(&s, 0); if (ud[j] <= 0) die("u denominator <= 0"); } else ud[j] = 1; }
        expect(&s, '|');
        /* ranks: rk[j][i] = position of point j in coordinate i, 0 = lowest */
        int rk[T][7]; for (int j = 0; j < T; j++) for (int i = 0; i < 7; i++) rk[j][i] = rnk[I[i]][j];
        for (int a = 0; a < T; a++) {              /* no source */
            int beaten = 0;
            for (int b = 0; b < T && !beaten; b++) if (b != a) { int c = 0; for (int i = 0; i < 7; i++) c += rk[a][i] > rk[b][i]; if (c < 4) beaten = 1; }
            if (!beaten) die("a point is a source");
        }
        /* pieces */
        i64 cnt[7][T + 1]; memset(cnt, 0, sizeof cnt); i64 wsum = 0; long npieces = 0;
        for (;;) {
            s = skipws(s); int r[7];
            for (int i = 0; i < 7; i++) { if (s[i] < '0' || s[i] > '0' + T) die("piece digit"); r[i] = s[i] - '0'; }
            s += 7; expect(&s, ':'); i64 w = getint(&s, 0);
            for (int j = 0; j < T; j++) { int c = 0; for (int i = 0; i < 7; i++) c += rk[j][i] < r[i]; if (c < 4) die("piece not admissible"); }
            for (int i = 0; i < 7; i++) cnt[i][r[i]] += w;
            wsum += w; if (++npieces > 1000000) die("too many pieces for the guard");
            s = skipws(s); if (*s == ';') { s++; continue; } if (*s) die("trailing text after pieces"); break;
        }
        if (wsum != den) die("weights do not sum to den");
        /* common denominator of u */
        i64 L = 1; for (int j = 0; j < T; j++) { i64 g = gcd64(L, ud[j]); i128 l = (i128)(L / g) * ud[j]; if (l >= ((i128)1 << 40)) die("u denominators too large for the guard"); L = (i64)l; }
        i128 us[T]; for (int j = 0; j < T; j++) us[j] = (i128)un[j] * (L / ud[j]);     /* |us| < 2^80 */
        for (int i = 0; i < 7; i++) for (int h = 1; h <= T; h++) {
            i128 G = 0, U = 0; for (int v = h; v <= T; v++) G += cnt[i][v];
            for (int j = 0; j < T; j++) if (rk[j][i] >= h - 1) U += us[j];
            if (G * (i128)L > U * (i128)den) die("tail inequality G_i(h) <= U_i(h) fails");      /* < 2^80 vs < 2^123 */
        }
        i128 b = 0; for (int j = 0; j < T; j++) b += us[j];
        if (b * 100 > (i128)99 * L) die("sum u > 99/100");
        if (b * wd > wn * (i128)L) { wn = b; wd = L; }                                       /* b/L > wn/wd */
        /* canonical form, orbit size, order */
        u64 keys[NP], self = 0; for (int a = 0; a < 7; a++) self = self << 7 | (u64)I[a];
        for (int g = 0; g < NP; g++) { int J[7]; for (int i = 0; i < 7; i++) J[i] = rel[g][I[i]]; keys[g] = key7(J); }
        qsort(keys, NP, sizeof(u64), cmpu64);
        if (keys[0] != self) die("tuple is not its canonical form");
        int distinct = 1; for (int g = 1; g < NP; g++) distinct += keys[g] != keys[g - 1];
        int mult = 1; for (int a = 0; a < 7;) { int b2 = a; while (b2 < 7 && I[b2] == I[a]) b2++; mult *= fact[b2 - a]; a = b2; }
        if ((i64)distinct * (5040 / mult) != size) die("stated size is not the orbit size");
        if (have && self <= prev) die("tuple not strictly larger than the previous one (duplicate or disorder)");
        prev = self; have = 1;
        if (m1 >= 0 && (I[0] != 0 || I[1] != m1 || I[2] != m2)) die("tuple outside the chunk");
        n++; total += (u64)size;
    }
    double f = wd ? (double)wn / (double)wd : 0;
    printf("lines=%ld size_sum=%llu max_bound=%lld/%lld (%.6f) PASS\n", n, total, (i64)wn, (i64)wd, f);
    return 0;
}
