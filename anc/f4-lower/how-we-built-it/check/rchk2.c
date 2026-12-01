/* rchk2.c (rchk.c + early exit when all d>c are covered) -- lens net-designer, run 2026-11-30-0811.  Written independently of explicit-s4's chk5.c
   (different algorithm: per triple, union of out-neighbourhoods of the triple's common beaters).
   Input: file with 5 lines (any odd m), each a permutation of 0..n-1, best first.
   a -> b iff a precedes b in at least (m+1)/2 lines.
   Output: unbeaten (S_1 violations), cyc3 (cyclic triples with no common beater),
           ns4 (no-source 4-sets with no common beater), s4 (all 4-sets with no common beater),
           and with flag 1 per-vertex counts of ns4 violations written to stderr as "v count".
   Usage: rchk FILE [pervertex=0] [part=0] [nparts=1]   (parts split the outer index a mod nparts) */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef uint64_t u64;
static int n, m, W;
static u64 *inb, *outb;
#define BEATS(a,b) ((outb[(size_t)(a)*W + ((b)>>6)] >> ((b)&63)) & 1)
int main(int argc, char **argv) {
    if (argc < 2) return 2;
    int perv = argc > 2 ? atoi(argv[2]) : 0;
    int part = argc > 3 ? atoi(argv[3]) : 0, nparts = argc > 4 ? atoi(argv[4]) : 1;
    FILE *f = fopen(argv[1], "r"); if (!f) { perror("open"); return 2; }
    static int buf[64 * 200000]; int cnt = 0, lens[64]; m = 0;
    char line[4000000];
    while (fgets(line, sizeof line, f)) {
        char *p = line, *e; int k = 0;
        for (;;) { long v = strtol(p, &e, 10); if (e == p) break; buf[cnt++] = (int)v; k++; p = e; }
        if (k) lens[m++] = k;
    }
    fclose(f);
    n = lens[0];
    for (int i = 0; i < m; i++) if (lens[i] != n) { fprintf(stderr, "len mismatch\n"); return 2; }
    if (m % 2 == 0) { fprintf(stderr, "even m\n"); return 2; }
    int *pos = malloc(sizeof(int) * m * n);
    for (int i = 0; i < m; i++) {
        char *seen = calloc(n, 1);
        for (int r = 0; r < n; r++) { int v = buf[i * n + r]; if (v < 0 || v >= n || seen[v]) { fprintf(stderr, "not perm\n"); return 2; } seen[v] = 1; pos[i * n + v] = r; }
        free(seen);
    }
    W = (n + 63) / 64;
    inb = calloc((size_t)n * W, 8); outb = calloc((size_t)n * W, 8);
    for (int a = 0; a < n; a++) for (int b = 0; b < n; b++) if (a != b) {
        int c = 0; for (int i = 0; i < m; i++) c += pos[i * n + a] < pos[i * n + b];
        if (2 * c > m) { outb[(size_t)a * W + (b >> 6)] |= 1ULL << (b & 63); inb[(size_t)b * W + (a >> 6)] |= 1ULL << (a & 63); }
    }
    long long unb = 0, cyc3 = 0, ns4 = 0, s4 = 0;
    long long *pv = calloc(n, sizeof(long long));
    if (part == 0) for (int a = 0; a < n; a++) { int z = 1; for (int w = 0; w < W; w++) if (inb[(size_t)a * W + w]) z = 0; unb += z; }
    u64 *B = malloc(8 * W), *U = malloc(8 * W);
    for (int a = part; a < n; a += nparts) for (int b = a + 1; b < n; b++) for (int c = b + 1; c < n; c++) {
        int any = 0;
        for (int w = 0; w < W; w++) { B[w] = inb[(size_t)a * W + w] & inb[(size_t)b * W + w] & inb[(size_t)c * W + w]; any |= B[w] != 0; U[w] = 0; }
        int ab = BEATS(a, b), bc = BEATS(b, c), ca = BEATS(c, a);
        int cyc = (ab == bc) && (bc == ca);
        if (!any && cyc) cyc3++;
        /* early exit: stop OR-ing once every d > c is covered (checked every 4 beaters) */
        int w0 = (c + 1) >> 6, cntb = 0, full = 0;
        u64 m0 = (c + 1) & 63 ? ~((1ULL << ((c + 1) & 63)) - 1) : ~0ULL;
        u64 mlast = (n & 63) ? ((1ULL << (n & 63)) - 1) : ~0ULL;
        for (int w = 0; w < W && !full; w++) { u64 x = B[w]; while (x && !full) { int v = w * 64 + __builtin_ctzll(x); x &= x - 1; const u64 *o = outb + (size_t)v * W; for (int k = w0; k < W; k++) U[k] |= o[k];
            if ((++cntb & 3) == 0) { full = 1; for (int k = w0; k < W && full; k++) { u64 need = ~0ULL; if (k == w0) need &= m0; if (k == W - 1) need &= mlast; if ((U[k] & need) != need) full = 0; } } } }
        if (full) continue;
        for (int d = c + 1; d < n; d++) {
            if ((U[d >> 6] >> (d & 63)) & 1) continue;
            s4++;
            int q[4] = {a, b, c, d}, src = 0;
            for (int x = 0; x < 4 && !src; x++) { int all = 1; for (int y = 0; y < 4; y++) if (y != x && !BEATS(q[x], q[y])) { all = 0; break; } src = all; }
            if (!src) { ns4++; if (perv) for (int x = 0; x < 4; x++) pv[q[x]]++; if (perv > 1) printf("ns4 %d %d %d %d\n", a, b, c, d); }
        }
    }
    printf("n %d part %d/%d unbeaten %lld cyc3 %lld ns4 %lld s4 %lld RELAXED %s\n", n, part, nparts, unb, cyc3, ns4, s4, (unb || cyc3 || ns4) ? "no" : "yes");
    if (perv) for (int v = 0; v < n; v++) fprintf(stderr, "%d %lld\n", v, pv[v]);
    return 0;
}
