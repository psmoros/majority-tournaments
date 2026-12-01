/* enum.c -- lens enum-indep, run 2026-11-30-2246.
 * Written from the definition in the lens brief only (no earlier code read).
 *
 * Enumerates no-source order types of t points in 7 coordinates up to
 * S_t (relabel points) x S_7 (permute coordinates), t in {3,4,5}.
 *
 * Conventions (from the brief):
 *  P = permutations of range(t) in lexicographic order; P[i] lists points
 *  LOWEST -> HIGHEST.  A type is a 7-tuple of indices into P.  a above b in
 *  coordinate c iff a appears after b in P[i_c].  a beats b iff a above b in
 *  >= 4 of 7 coordinates.  No-source: no point beats all t-1 others.
 *  Relabelling g maps list P[i] to [g(x) for x in P[i]].  Canonical form =
 *  lexicographically least ascending-sorted 7-tuple over all t! relabellings.
 *  Orbit size = (#distinct sorted relabelled tuples) * 7! / prod_v mult(v)!.
 *
 * Method (own design): brute force over sorted tuples with a canonicity test.
 *  Key fact: the relabelling g = P[v]^{-1} sends entry v to index 0 (the
 *  identity order), so every orbit has a sorted representative starting with
 *  0, hence the canonical tuple has i0 = 0.  We loop over sorted tuples
 *  (0, i1 <= ... <= i6).  A relabelling h yields a sorted tuple starting with
 *  0 iff h maps some entry v to 0, i.e. h = P[v]^{-1}; so only the <= 7
 *  relabellings h_v (v a distinct entry) can beat T.  The stabiliser of the
 *  multiset T is exactly {h_v : h_v(T) = T} (each element sends some entry to 0).
 *
 * Usage:
 *   enum T MODE OUTDIR [M1LO M1HI]
 *     MODE = ns  : no-source orbits only
 *     MODE = all : all orbits (validation of the canonicity routine)
 *   Work is split by m1 = i1.  For each m1 in [M1LO, M1HI] (default all) the
 *   program claims it with mkdir(OUTDIR/claim_m1_XXX); if the claim exists it
 *   skips that m1 (so two processes can share one range).  On finishing an m1
 *   it writes OUTDIR/m1_XXX.tsv (via a tmp file and rename) with one row per
 *   m2 having >= 1 orbit: m1 m2 orbits labelled_sum hashsum.
 *   hashsum = sum of (i0 + 120 i1 + ... + 120^6 i6) mod 2^64 (base 120 for
 *   every t, as specified for t = 5).
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <time.h>
#include <errno.h>
#include <sys/stat.h>
#include <sys/types.h>
#include <unistd.h>

#define MAXN 120
#define K 7

static int t, n;                 /* t points, n = t! orders */
static int P[MAXN][5];           /* P[i][pos] = label at position pos (pos 0 = lowest) */
static int POS[MAXN][5];         /* POS[i][label] = position of label in P[i] */
static uint8_t act[MAXN][MAXN];  /* act[g][i] = index of relabelled order g.P[i] */
static uint8_t invi[MAXN];       /* invi[v] = index of P[v]^{-1} as a permutation */
static uint64_t W[MAXN];         /* packed pair bits, one nibble per pair a<b */
static uint64_t ONES;            /* bit 0 of each used nibble */
static uint64_t SM[5], SW[5];    /* source mask/want per point */
static uint64_t POW120[K];
static uint64_t FACT[8] = {1,1,2,6,24,120,720,5040};

static int perm_index(const int *p) {
    for (int i = 0; i < n; i++) {
        int ok = 1;
        for (int k = 0; k < t; k++) if (P[i][k] != p[k]) { ok = 0; break; }
        if (ok) return i;
    }
    fprintf(stderr, "perm_index failed\n"); exit(2);
}

static void setup(void) {
    /* lexicographic permutations of 0..t-1, as itertools.permutations(range(t)) */
    int a[5];
    for (int k = 0; k < t; k++) a[k] = k;
    n = 0;
    for (;;) {
        for (int k = 0; k < t; k++) P[n][k] = a[k];
        n++;
        /* next_permutation */
        int i = t - 2;
        while (i >= 0 && a[i] >= a[i+1]) i--;
        if (i < 0) break;
        int j = t - 1;
        while (a[j] <= a[i]) j--;
        int tmp = a[i]; a[i] = a[j]; a[j] = tmp;
        for (int l = i+1, r = t-1; l < r; l++, r--) { tmp = a[l]; a[l] = a[r]; a[r] = tmp; }
    }
    if ((uint64_t)n != FACT[t]) { fprintf(stderr, "bad n\n"); exit(2); }
    for (int i = 0; i < n; i++) for (int k = 0; k < t; k++) POS[i][P[i][k]] = k;
    /* action table */
    for (int g = 0; g < n; g++) for (int i = 0; i < n; i++) {
        int q[5];
        for (int k = 0; k < t; k++) q[k] = P[g][P[i][k]];   /* label x -> g(x) = P[g][x] */
        act[g][i] = (uint8_t)perm_index(q);
    }
    for (int v = 0; v < n; v++) {
        int q[5];
        for (int k = 0; k < t; k++) q[P[v][k]] = k;          /* inverse permutation */
        invi[v] = (uint8_t)perm_index(q);
        if (act[invi[v]][v] != 0) { fprintf(stderr, "inverse check failed\n"); exit(2); }
    }
    /* pair words */
    int pid[5][5]; int np = 0;
    for (int x = 0; x < t; x++) for (int y = x+1; y < t; y++) pid[x][y] = np++;
    ONES = 0;
    for (int k = 0; k < np; k++) ONES |= (uint64_t)1 << (4*k);
    for (int i = 0; i < n; i++) {
        uint64_t w = 0;
        for (int x = 0; x < t; x++) for (int y = x+1; y < t; y++)
            if (POS[i][x] > POS[i][y]) w |= (uint64_t)1 << (4*pid[x][y]);  /* x above y */
        W[i] = w;
    }
    /* point p is a source iff for every q != p: p beats q.
       nibble (x<y) counts coords with x above y; x beats y iff count >= 4 iff bit2 set. */
    for (int p = 0; p < t; p++) {
        SM[p] = 0; SW[p] = 0;
        for (int q = 0; q < t; q++) {
            if (q == p) continue;
            int x = p < q ? p : q, y = p < q ? q : p;
            uint64_t b = (uint64_t)1 << (4*pid[x][y]);
            SM[p] |= b;
            if (p == x) SW[p] |= b;      /* need x (=p) beats y: bit set */
            /* else need y (=p) beats x: bit clear */
        }
    }
    POW120[0] = 1;
    for (int k = 1; k < K; k++) POW120[k] = POW120[k-1] * 120u;
}

static inline int has_source(uint64_t w) {
    uint64_t B = (w >> 2) & ONES;
    for (int p = 0; p < t; p++) if ((B & SM[p]) == SW[p]) return 1;
    return 0;
}

/* returns 0 if not canonical; else stabiliser order (>=1) */
static inline int canon_stab(const int *T) {
    /* multiplicities */
    int m0 = 0;
    while (m0 < K && T[m0] == 0) m0++;
    int stab = 1;   /* identity, v = 0 */
    int k = m0;
    while (k < K) {
        int v = T[k], mv = 0;
        while (k < K && T[k] == v) { k++; mv++; }
        if (mv > m0) return 0;
        if (mv < m0) continue;
        const uint8_t *h = act[invi[v]];
        int u[K];
        for (int j = 0; j < K; j++) u[j] = h[T[j]];
        /* insertion sort */
        for (int a = 1; a < K; a++) {
            int x = u[a], b = a - 1;
            while (b >= 0 && u[b] > x) { u[b+1] = u[b]; b--; }
            u[b+1] = x;
        }
        int cmp = 0;
        for (int j = 0; j < K; j++) { if (u[j] != T[j]) { cmp = u[j] < T[j] ? -1 : 1; break; } }
        if (cmp < 0) return 0;
        if (cmp == 0) stab++;
    }
    return stab;
}

static uint64_t orbit_size(const int *T, int stab) {
    uint64_t den = 1;
    int k = 0;
    while (k < K) { int v = T[k], m = 0; while (k < K && T[k] == v) { k++; m++; } den *= FACT[m]; }
    return ((uint64_t)n / (uint64_t)stab) * (5040u / den);
}

int main(int argc, char **argv) {
    if (argc < 4) { fprintf(stderr, "usage: enum T ns|all OUTDIR [M1LO M1HI]\n"); return 1; }
    t = atoi(argv[1]);
    int allmode = strcmp(argv[2], "all") == 0;
    if (!allmode && strcmp(argv[2], "ns") != 0) { fprintf(stderr, "mode\n"); return 1; }
    const char *outdir = argv[3];
    if (t < 3 || t > 5) { fprintf(stderr, "t in 3..5\n"); return 1; }
    setup();
    if ((uint64_t)n * n > 0 && n - 1 > 255) return 1;
    int lo = 0, hi = n - 1;
    if (argc >= 6) { lo = atoi(argv[4]); hi = atoi(argv[5]); }
    mkdir(outdir, 0755);
    uint64_t cnt[MAXN], lab[MAXN], hsh[MAXN];
    int T[K];
    T[0] = 0;
    for (int m1 = lo; m1 <= hi; m1++) {
        char path[1024], tmp[1100], claim[1024];
        snprintf(path, sizeof path, "%s/m1_%03d.tsv", outdir, m1);
        snprintf(claim, sizeof claim, "%s/claim_m1_%03d", outdir, m1);
        struct stat st;
        if (stat(path, &st) == 0) continue;            /* already done */
        if (mkdir(claim, 0755) != 0) continue;         /* claimed by another process */
        time_t t0 = time(NULL);
        memset(cnt, 0, sizeof cnt); memset(lab, 0, sizeof lab); memset(hsh, 0, sizeof hsh);
        T[1] = m1;
        uint64_t w1 = W[0] + W[m1];
        uint64_t visited = 0;
        for (int i2 = m1; i2 < n; i2++) { T[2] = i2; uint64_t w2 = w1 + W[i2];
        for (int i3 = i2; i3 < n; i3++) { T[3] = i3; uint64_t w3 = w2 + W[i3];
        for (int i4 = i3; i4 < n; i4++) { T[4] = i4; uint64_t w4 = w3 + W[i4];
        for (int i5 = i4; i5 < n; i5++) { T[5] = i5; uint64_t w5 = w4 + W[i5];
        for (int i6 = i5; i6 < n; i6++) {
            visited++;
            if (!allmode && has_source(w5 + W[i6])) continue;
            T[6] = i6;
            int s = canon_stab(T);
            if (!s) continue;
            cnt[i2]++;
            lab[i2] += orbit_size(T, s);
            uint64_t h = 0;
            for (int j = 0; j < K; j++) h += (uint64_t)T[j] * POW120[j];
            hsh[i2] += h;
        }}}}}
        snprintf(tmp, sizeof tmp, "%s.tmp%d", path, (int)getpid());
        FILE *f = fopen(tmp, "w");
        if (!f) { perror("fopen"); return 3; }
        uint64_t co = 0;
        for (int m2 = 0; m2 < n; m2++) if (cnt[m2]) {
            fprintf(f, "%d\t%d\t%llu\t%llu\t%llu\n", m1, m2, (unsigned long long)cnt[m2],
                    (unsigned long long)lab[m2], (unsigned long long)hsh[m2]);
            co += cnt[m2];
        }
        fclose(f);
        if (rename(tmp, path) != 0) { perror("rename"); return 3; }
        time_t t1 = time(NULL);
        char tb[64]; struct tm g; gmtime_r(&t1, &g); strftime(tb, sizeof tb, "%Y-%m-%dT%H:%M:%SZ", &g);
        fprintf(stderr, "%s pid %d t=%d mode=%s m1=%d visited=%llu orbits=%llu secs=%ld\n", tb, (int)getpid(), t,
                allmode ? "all" : "ns", m1, (unsigned long long)visited, (unsigned long long)co, (long)(t1 - t0));
        fflush(stderr);
    }
    return 0;
}
