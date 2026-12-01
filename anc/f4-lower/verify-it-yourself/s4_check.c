/* s4_check.c -- standalone check of the clone profile of object/PROOF.md Section 6 (written for this package from
 * the definitions there, not from the claim's programs).
 *
 * Input: object/orders_n800.txt, 5 lines, each a permutation of 0..n-1 listed BEST FIRST (w is above w' in order i
 * iff w appears earlier in line i).  T5: w -> w' iff w is above w' in at least 3 of the 5 orders.
 * Checks:
 *  (1) every line is a permutation of 0..n-1 (same n on every line, exactly 5 lines);
 *  (2) P5 = P7: with sigma = (0,1,...,n-1) best first and P7 = P5 + sigma + reverse(sigma), for every pair w != w'
 *      the P7 count of orders with w above w' is the P5 count plus 1, so the 4-of-7 tournament equals T5;
 *  (3) S_4: every 4-set U of candidates has a vertex z (necessarily outside U) with z -> u for every u in U;
 *      all C(n,4) 4-sets are examined (a 4-set whose first three members have no common beater fails as a whole).
 * Output: counts and a last line PASS or FAIL.  usage: s4_check FILE */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MAXN 1024
#define NW (MAXN / 64)

static int pos[7][MAXN];
static uint64_t beaten_by[MAXN][NW]; /* beaten_by[v] = bitset of z with z -> v */

int main(int argc, char **argv) {
    if (argc != 2) { fprintf(stderr, "usage: s4_check FILE\n"); puts("FAIL"); return 1; }
    FILE *f = fopen(argv[1], "r");
    if (!f) { perror(argv[1]); puts("FAIL"); return 1; }
    static char line[1 << 17];
    int n = -1, nl = 0;
    while (fgets(line, sizeof line, f)) {
        if (strspn(line, " \t\r\n") == strlen(line)) continue;
        if (nl >= 5) { printf("more than 5 orders\n"); puts("FAIL"); return 1; }
        int cnt = 0, x, off; char *p = line;
        static int seen[MAXN];
        memset(seen, 0, sizeof seen);
        while (sscanf(p, "%d%n", &x, &off) == 1) {
            if (x < 0 || x >= MAXN || seen[x] || cnt >= MAXN) { printf("order %d: bad or repeated entry\n", nl); puts("FAIL"); return 1; }
            seen[x] = 1; pos[nl][x] = cnt++; p += off;
        }
        if (n < 0) n = cnt;
        if (cnt != n) { printf("order %d has %d entries, expected %d\n", nl, cnt, n); puts("FAIL"); return 1; }
        for (int w = 0; w < n; w++) if (!seen[w]) { printf("order %d is not a permutation of 0..%d\n", nl, n - 1); puts("FAIL"); return 1; }
        nl++;
    }
    fclose(f);
    if (nl != 5 || n < 5) { printf("expected 5 orders of at least 5 candidates, got %d\n", nl); puts("FAIL"); return 1; }
    printf("orders 5, candidates %d, every order a permutation: yes\n", n);
    for (int w = 0; w < n; w++) { pos[5][w] = w; pos[6][w] = n - 1 - w; }

    long long pairs = 0, mism = 0;
    for (int a = 0; a < n; a++)
        for (int b = 0; b < n; b++) {
            if (a == b) continue;
            int c5 = 0, c7 = 0;
            for (int i = 0; i < 5; i++) c5 += pos[i][a] < pos[i][b];
            for (int i = 0; i < 7; i++) c7 += pos[i][a] < pos[i][b];
            if (a < b) { pairs++; if (c7 != c5 + 1 || (c5 >= 3) != (c7 >= 4)) mism++; }
            if (c5 >= 3) beaten_by[b][a >> 6] |= 1ULL << (a & 63);
        }
    printf("P5 = P7: pairs %lld, mismatches %lld\n", pairs, mism);

    int nw = (n + 63) / 64;
    long long sets = 0, fails = 0;
    for (int a = 0; a < n; a++)
        for (int b = a + 1; b < n; b++) {
            uint64_t m2[NW];
            for (int k = 0; k < nw; k++) m2[k] = beaten_by[a][k] & beaten_by[b][k];
            for (int c = b + 1; c < n; c++) {
                uint64_t m3[NW]; int any = 0;
                for (int k = 0; k < nw; k++) { m3[k] = m2[k] & beaten_by[c][k]; any |= m3[k] != 0; }
                long long rest = n - 1 - c;
                if (!any) { sets += rest; fails += rest; continue; }
                for (int d = c + 1; d < n; d++) {
                    int ok = 0;
                    for (int k = 0; k < nw; k++) if (m3[k] & beaten_by[d][k]) { ok = 1; break; }
                    sets++; if (!ok) fails++;
                }
            }
        }
    long long want = (long long)n * (n - 1) * (n - 2) / 6 * (n - 3) / 4;
    printf("S_4: 4-sets examined %lld (C(%d,4) = %lld), 4-sets without a common beater %lld\n", sets, n, want, fails);
    int ok = (mism == 0 && fails == 0 && sets == want);
    puts(ok ? "PASS" : "FAIL");
    return ok ? 0 : 1;
}
