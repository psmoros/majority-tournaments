/* chk5.c -- lens explicit-s4, run 2026-11-30-0811.
   Brute-force checker for a five-voter (or any odd 2k-1 voter) profile.
   Input: file with m lines (m odd), each a permutation of 0..n-1, best first.
   Tournament: a -> b iff a precedes b in at least (m+1)/2 lines.
   Output counts:
     unbeaten   = vertices with no in-neighbour            (S_1 violations)
     s2viol     = 2-sets with no common beater             (S_2 violations)
     s3viol     = 3-sets with no common beater             (S_3 violations)
     cyc3viol   = cyclic triples with no common beater
     s4viol     = 4-sets with no common beater             (S_4 violations)   [only if maxt>=4]
     ns4viol    = no-source 4-sets with no common beater   (a source beats the other three)
   Usage: chk5 FILE [maxt=4] [print_witnesses=0]
   A common beater of D is v with v -> d for all d in D (automatically v not in D). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

typedef uint64_t u64;
static int n, m, W;
static u64 *inb;   /* inb[a*W..] : bitset of vertices beating a */
static u64 *outb;  /* outb[a*W..]: bitset of vertices a beats */
static int beats(int a, int b) { return (outb[a * W + (b >> 6)] >> (b & 63)) & 1; }

int main(int argc, char **argv) {
    if (argc < 2) { fprintf(stderr, "usage: chk5 FILE [maxt] [wit]\n"); return 2; }
    int maxt = argc > 2 ? atoi(argv[2]) : 4;
    int wit = argc > 3 ? atoi(argv[3]) : 0;
    FILE *f = fopen(argv[1], "r");
    if (!f) { perror("open"); return 2; }
    /* read lines */
    int cap = 1 << 20; int *buf = malloc(sizeof(int) * cap); int cnt = 0;
    int lines = 0; int linelen[64]; char *line = NULL; size_t lc = 0; ssize_t r;
    while ((r = getline(&line, &lc, f)) > 0) {
        char *p = line, *e; int k = 0;
        for (;;) { long v = strtol(p, &e, 10); if (e == p) break; buf[cnt++] = (int)v; k++; p = e; }
        if (k == 0) continue;
        linelen[lines++] = k;
    }
    fclose(f);
    m = lines; n = linelen[0];
    if (m % 2 == 0) { fprintf(stderr, "even number of orders\n"); return 2; }
    for (int i = 0; i < m; i++) if (linelen[i] != n) { fprintf(stderr, "line length mismatch\n"); return 2; }
    int *pos = malloc(sizeof(int) * m * n);
    for (int i = 0; i < m; i++) {
        int *seen = calloc(n, sizeof(int));
        for (int r2 = 0; r2 < n; r2++) {
            int v = buf[i * n + r2];
            if (v < 0 || v >= n || seen[v]) { fprintf(stderr, "line %d not a permutation of 0..n-1\n", i); return 2; }
            seen[v] = 1; pos[i * n + v] = r2;
        }
        free(seen);
    }
    W = (n + 63) / 64;
    inb = calloc((size_t)n * W, sizeof(u64)); outb = calloc((size_t)n * W, sizeof(u64));
    int k = (m + 1) / 2;
    for (int a = 0; a < n; a++) for (int b = a + 1; b < n; b++) {
        int c = 0; for (int i = 0; i < m; i++) c += pos[i * n + a] < pos[i * n + b];
        int w = c >= k ? a : b, l = c >= k ? b : a;
        outb[w * W + (l >> 6)] |= 1ULL << (l & 63);
        inb[l * W + (w >> 6)] |= 1ULL << (w & 63);
    }
    long long unbeaten = 0, s2 = 0, s3 = 0, c3 = 0, s4 = 0, ns4 = 0;
    for (int a = 0; a < n; a++) { int z = 1; for (int w = 0; w < W; w++) if (inb[a * W + w]) z = 0; if (z) { unbeaten++; if (wit) printf("unbeaten %d\n", a); } }
    u64 *t2 = malloc(sizeof(u64) * W), *t3 = malloc(sizeof(u64) * W);
    for (int a = 0; a < n && maxt >= 2; a++) for (int b = a + 1; b < n; b++) {
        int nz = 0; for (int w = 0; w < W; w++) { t2[w] = inb[a * W + w] & inb[b * W + w]; nz |= t2[w] != 0; }
        if (!nz) s2++;
        if (maxt < 3) continue;
        for (int c = b + 1; c < n; c++) {
            int nz3 = 0; for (int w = 0; w < W; w++) { t3[w] = t2[w] & inb[c * W + w]; nz3 |= t3[w] != 0; }
            int cyc = (beats(a, b) && beats(b, c) && beats(c, a)) || (beats(b, a) && beats(c, b) && beats(a, c));
            if (!nz3) { s3++; if (cyc) { c3++; if (wit) printf("cyc3 %d %d %d\n", a, b, c); } }
            if (maxt < 4) continue;
            for (int d = c + 1; d < n; d++) {
                int nz4 = 0; for (int w = 0; w < W; w++) if (t3[w] & inb[d * W + w]) { nz4 = 1; break; }
                if (nz4) continue;
                s4++;
                int q[4] = {a, b, c, d}, src = 0;
                for (int x = 0; x < 4 && !src; x++) {
                    int all = 1; for (int y = 0; y < 4; y++) if (y != x && !beats(q[x], q[y])) { all = 0; break; }
                    if (all) src = 1;
                }
                if (!src) { ns4++; if (wit) printf("ns4 %d %d %d %d\n", a, b, c, d); }
            }
        }
    }
    printf("voters %d n %d unbeaten %lld s2viol %lld s3viol %lld cyc3viol %lld", m, n, unbeaten, s2, s3, c3);
    if (maxt >= 4) printf(" s4viol %lld ns4viol %lld", s4, ns4);
    printf("\n");
    printf("S1 %s S2 %s S3 %s", unbeaten ? "no" : "yes", maxt >= 2 ? (s2 ? "no" : "yes") : "?", maxt >= 3 ? (s3 ? "no" : "yes") : "?");
    if (maxt >= 4) printf(" S4 %s RELAXED %s", s4 ? "no" : "yes", (unbeaten || c3 || ns4) ? "no" : "yes");
    printf("\n");
    return 0;
}
