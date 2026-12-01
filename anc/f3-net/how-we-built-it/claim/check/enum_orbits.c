/* enum_orbits.c -- lens enum-c, run 2026-11-30-0811 (Q33).
 *
 * Brute-force orbit enumeration of order types of t labelled points in 5
 * coordinates under S_t x S_5.
 *
 * Convention (fixed by the run lead): a strict order of t points is the string
 * of point labels 0..t-1 from the HIGHEST coordinate value to the LOWEST.  A
 * type is its 5 strings sorted ascending; the canonical representative is the
 * lexicographically smallest such sorted 5-tuple over all t! relabellings.
 *
 * Method: permutations are indexed 0..P-1 in lexicographic order of their
 * strings, so comparing indices == comparing strings.  For every one of the
 * P^5 tuples and every one of the P relabellings sigma, apply sigma letterwise
 * to each string, sort the 5 indices ascending (this quotients out all 120
 * coordinate permutations), encode as a base-P number (first = most
 * significant, so numeric order == lexicographic order of the tuple), keep the
 * minimum.  count[min]++ gives orbit sizes.
 *
 * Independent per-orbit check: the stabiliser of the representative is
 * computed by brute force over all P*120 group elements and orbit size *
 * |Stab| must equal P*120.
 *
 * Usage: enum_orbits t outfile        (t = 3 or 4)
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

static int t, P;
static int perm[24][4];          /* perm[k][r] = label at rank r (r=0 highest) */
static int relab[24][24];        /* relab[s][k] = index of sigma_s applied to perm k */
static int pi5[120][5];          /* all permutations of 5 coordinates */

static int perm_index(const int *q) {
    for (int k = 0; k < P; k++) {
        int ok = 1;
        for (int r = 0; r < t; r++) if (perm[k][r] != q[r]) { ok = 0; break; }
        if (ok) return k;
    }
    fprintf(stderr, "perm_index fail\n"); exit(1);
}

/* lexicographic generation of permutations of 0..n-1 */
static int gen_perms(int n, int out[][5], int maxn) {
    int a[5]; for (int i = 0; i < n; i++) a[i] = i;
    int cnt = 0;
    for (;;) {
        if (cnt >= maxn) { fprintf(stderr, "too many\n"); exit(1); }
        for (int i = 0; i < n; i++) out[cnt][i] = a[i];
        cnt++;
        int i = n - 2; while (i >= 0 && a[i] > a[i+1]) i--;
        if (i < 0) break;
        int j = n - 1; while (a[j] < a[i]) j--;
        int tmp = a[i]; a[i] = a[j]; a[j] = tmp;
        for (int l = i+1, r = n-1; l < r; l++, r--) { tmp = a[l]; a[l] = a[r]; a[r] = tmp; }
    }
    return cnt;
}

static inline void sort5(int *b) {
    for (int i = 1; i < 5; i++) { int v = b[i], j = i - 1; while (j >= 0 && b[j] > v) { b[j+1] = b[j]; j--; } b[j+1] = v; }
}

static inline uint32_t enc(const int *b) {
    uint32_t k = 0; for (int i = 0; i < 5; i++) k = k * P + b[i]; return k;
}

int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "usage: %s t outfile\n", argv[0]); return 1; }
    t = atoi(argv[1]);
    if (t != 3 && t != 4) { fprintf(stderr, "t must be 3 or 4\n"); return 1; }
    int tmp[24][5];
    P = gen_perms(t, tmp, 24);
    for (int k = 0; k < P; k++) for (int r = 0; r < t; r++) perm[k][r] = tmp[k][r];
    for (int s = 0; s < P; s++) for (int k = 0; k < P; k++) {
        int q[4]; for (int r = 0; r < t; r++) q[r] = perm[s][perm[k][r]];  /* sigma_s(label) = perm[s][label] */
        relab[s][k] = perm_index(q);
    }
    int n5 = gen_perms(5, pi5, 120);
    if (n5 != 120) { fprintf(stderr, "n5\n"); return 1; }
    uint64_t N = 1; for (int i = 0; i < 5; i++) N *= P;
    uint32_t *count = calloc(N, sizeof(uint32_t));
    if (!count) { fprintf(stderr, "alloc\n"); return 1; }

    int a[5], b[5];
    for (uint64_t x = 0; x < N; x++) {
        uint64_t y = x; for (int i = 4; i >= 0; i--) { a[i] = y % P; y /= P; }
        uint32_t best = UINT32_MAX;
        for (int s = 0; s < P; s++) {
            for (int i = 0; i < 5; i++) b[i] = relab[s][a[i]];
            sort5(b);
            uint32_t k = enc(b);
            if (k < best) best = k;
        }
        count[best]++;
    }
    /* output + checks */
    FILE *f = fopen(argv[2], "w");
    if (!f) { fprintf(stderr, "open\n"); return 1; }
    uint64_t norb = 0, tot = 0; int G = P * 120; int bad = 0;
    uint64_t hist[2881]; memset(hist, 0, sizeof hist);
    for (uint64_t x = 0; x < N; x++) if (count[x]) {
        norb++; tot += count[x];
        uint64_t y = x; for (int i = 4; i >= 0; i--) { a[i] = y % P; y /= P; }
        /* brute-force stabiliser: (sigma,pi) fixes a iff relab[s][a[pi[i]]] == a[i] for all i */
        int stab = 0;
        for (int s = 0; s < P; s++) for (int p = 0; p < 120; p++) {
            int ok = 1;
            for (int i = 0; i < 5; i++) if (relab[s][a[pi5[p][i]]] != a[i]) { ok = 0; break; }
            stab += ok;
        }
        if ((uint64_t)stab * count[x] != (uint64_t)G) { bad++; fprintf(stderr, "orbit-stabiliser FAIL at %llu: size %u stab %d\n", (unsigned long long)x, count[x], stab); }
        if (count[x] <= 2880) hist[count[x]]++;
        for (int i = 0; i < 5; i++) {
            for (int r = 0; r < t; r++) fputc('0' + perm[a[i]][r], f);
            fputc(i < 4 ? ' ' : ' ', f);
        }
        fprintf(f, "%u\n", count[x]);
    }
    fclose(f);
    printf("t=%d P=%d |G|=%d tuples=%llu\n", t, P, G, (unsigned long long)N);
    printf("orbits=%llu sum_of_orbit_sizes=%llu (expected %llu) %s\n", (unsigned long long)norb,
           (unsigned long long)tot, (unsigned long long)N, tot == N ? "OK" : "MISMATCH");
    printf("orbit-stabiliser check (size*|Stab|==|G| for every orbit): %s (failures=%d)\n", bad ? "FAIL" : "OK", bad);
    printf("orbit size histogram (size: number of orbits):\n");
    for (int s = 1; s <= 2880; s++) if (hist[s]) printf("  %d: %llu\n", s, (unsigned long long)hist[s]);
    free(count);
    return 0;
}
