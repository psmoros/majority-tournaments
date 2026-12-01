/* chkdef.c -- lens sat-select (run 2026-11-30-1307).  Exhaustive S_4 checker written from the definition.
   Input: file with 5 lines, each a permutation of the same n labels (0..n-1), best first.
   a beats b iff a is ahead of b in at least 3 of the 5 lines.
   S_4: every 4-set {a,b,c,d} has some x (automatically outside the set) beating a, b, c and d.
   Method (different from vfind/rchk2): for each triple a<b<c, the common-beater bitset C = in(a)&in(b)&in(c);
   for each d>c, the 4-set is violated iff C & in(d) is empty (word by word, early exit at the first nonzero word).
   Prints "n N part P/NP s4 COUNT" and the first 20 violated 4-sets.
   Usage: chkdef FILE [PART=0 NPARTS=1]  (PART splits the outer index a mod NPARTS) */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
int main(int argc, char **argv) {
    if (argc < 2) return 2;
    int part = argc > 2 ? atoi(argv[2]) : 0, np = argc > 3 ? atoi(argv[3]) : 1;
    FILE *f = fopen(argv[1], "r"); if (!f) return 2;
    int *L[5]; int len[5]; int m = 0; static char line[1 << 22];
    while (m < 5 && fgets(line, sizeof line, f)) {
        int cap = 1024, k = 0; int *a = malloc(sizeof(int) * cap); char *p = line, *e;
        for (;;) { long v = strtol(p, &e, 10); if (e == p) break; if (k == cap) { cap *= 2; a = realloc(a, sizeof(int) * cap); } a[k++] = (int)v; p = e; }
        if (k) { L[m] = a; len[m] = k; m++; } }
    fclose(f);
    if (m != 5) { fprintf(stderr, "need 5 lines\n"); return 2; }
    int n = len[0];
    for (int i = 1; i < 5; i++) if (len[i] != n) { fprintf(stderr, "length mismatch\n"); return 2; }
    int *rank = malloc(sizeof(int) * 5 * n);
    for (int i = 0; i < 5; i++) { for (int v = 0; v < n; v++) rank[i * n + v] = -1;
        for (int r = 0; r < n; r++) { int v = L[i][r]; if (v < 0 || v >= n || rank[i * n + v] >= 0) { fprintf(stderr, "not a permutation\n"); return 2; } rank[i * n + v] = r; } }
    int W = (n + 63) / 64; uint64_t *in = calloc((size_t)n * W, 8);
    for (int x = 0; x < n; x++) for (int y = 0; y < n; y++) {
        if (x == y) continue; int ahead = 0;
        for (int i = 0; i < 5; i++) if (rank[i * n + x] < rank[i * n + y]) ahead++;
        if (ahead >= 3) in[(size_t)y * W + x / 64] |= (uint64_t)1 << (x % 64);   /* x beats y */
    }
    uint64_t *C = malloc(8 * W); long long viol = 0; int shown = 0;
    for (int a = part; a < n; a += np) for (int b = a + 1; b < n; b++) for (int c = b + 1; c < n; c++) {
        for (int w = 0; w < W; w++) C[w] = in[(size_t)a * W + w] & in[(size_t)b * W + w] & in[(size_t)c * W + w];
        for (int d = c + 1; d < n; d++) { const uint64_t *id = in + (size_t)d * W; int hit = 0;
            for (int w = 0; w < W; w++) if (C[w] & id[w]) { hit = 1; break; }
            if (!hit) { viol++; if (shown < 20) { printf("viol %d %d %d %d\n", a, b, c, d); shown++; } } }
    }
    printf("n %d part %d/%d s4 %lld\n", n, part, np, viol);
    return 0;
}
