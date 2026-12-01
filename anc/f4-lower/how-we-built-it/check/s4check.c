/* s4check.c (lens breaker-proof; written from the definitions, not from the 1714 checkers).
 * Reads 5 orders of n candidates, each listed BEST FIRST (the PROOF_k4 Section 6 reading of orders_n800.txt).
 * w beats w' iff w is listed before w' in >= 3 of the 5 orders.  Also builds P7 = P5 + identity + reverse and checks
 * the 4-of-7 tournament equals the 3-of-5 one on every pair.  S_4: every 4-set has a common beater (outside it;
 * automatic since nobody beats itself).  usage: s4check FILE part nparts   (a-values with a % nparts == part). */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#define MAXN 1024
#define W ((MAXN + 63) / 64)
static int ord[7][MAXN], pos[7][MAXN], n;
static uint64_t in[MAXN][W];
int main(int argc, char **argv) {
    FILE *f = fopen(argv[1], "r"); int part = atoi(argv[2]), np = atoi(argv[3]);
    int x, cnt[5] = {0};
    for (int i = 0; i < 5; i++) { /* each line one order */
        char line[1 << 16]; if (!fgets(line, sizeof line, f)) { fprintf(stderr, "short file\n"); return 1; }
        char *p = line; int off;
        while (sscanf(p, "%d%n", &x, &off) == 1) { ord[i][cnt[i]++] = x; p += off; }
    }
    n = cnt[0];
    for (int i = 0; i < 5; i++) { if (cnt[i] != n) { fprintf(stderr, "length mismatch\n"); return 1; }
        int seen[MAXN] = {0}; for (int q = 0; q < n; q++) { if (ord[i][q] < 0 || ord[i][q] >= n || seen[ord[i][q]]++) { fprintf(stderr, "not a permutation\n"); return 1; } pos[i][ord[i][q]] = q; } }
    for (int q = 0; q < n; q++) { pos[5][q] = q; pos[6][q] = n - 1 - q; }   /* sigma = 0 < 1 < ... (best first), and reverse */
    long long diff = 0, arcs = 0;
    for (int a = 0; a < n; a++) for (int b = 0; b < n; b++) if (a != b) {
        int c5 = 0, c7 = 0; for (int i = 0; i < 5; i++) c5 += pos[i][a] < pos[i][b];
        c7 = c5; for (int i = 5; i < 7; i++) c7 += pos[i][a] < pos[i][b];
        if ((c5 >= 3) != (c7 >= 4)) diff++;
        if (c5 >= 3) { in[b][a >> 6] |= 1ULL << (a & 63); arcs++; }
    }
    long long fail = 0, sets = 0; int nw = (n + 63) / 64;
    for (int a = part; a < n; a += np) for (int b = a + 1; b < n; b++) {
        uint64_t B2[W]; for (int k = 0; k < nw; k++) B2[k] = in[a][k] & in[b][k];
        for (int c = b + 1; c < n; c++) {
            uint64_t B3[W]; int any = 0; for (int k = 0; k < nw; k++) { B3[k] = B2[k] & in[c][k]; any |= B3[k] != 0; }
            if (!any) { fail += n - 1 - c; sets += n - 1 - c; continue; }
            for (int d = c + 1; d < n; d++) { int ok = 0; sets++;
                for (int k = 0; k < nw; k++) if (B3[k] & in[d][k]) { ok = 1; break; }
                if (!ok) fail++; }
        }
    }
    printf("n=%d arcs=%lld (n(n-1)/2=%lld) pairs where 4-of-7(P7) != 3-of-5(P5): %lld | part %d/%d: 4-sets checked=%lld without common beater=%lld\n",
           n, arcs, (long long)n * (n - 1) / 2, diff, part, np, sets, fail);
    return 0;
}
