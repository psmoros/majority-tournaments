/* enum7.c (lens k4-census, run 2026-11-30-1805). Written here; canonical-form idea from census5.c (same run).
 * Orbits of t-point order types in D = 7 coordinates under S_t (points) x S_7 (coordinates), t in {3,4,5}.
 * An order = permutation listing the points from LOWEST to HIGHEST value (index = lexicographic rank).
 * Canonical form of a multiset M of 7 orders: lexicographically smallest sorted tuple sort(sigma_v(M)) over the
 * values v in M, where sigma_v relabels points so that order v becomes the identity (index 0). Every relabelling
 * whose sorted image starts with 0 is one of these, so this is the min over all t! relabellings.
 * Orderly generation: M = (0 = m0 <= m1 <= ... <= m6); at depth l prune if for some chosen value v the sorted
 * images of m0..ml under sigma_v are lexicographically smaller than (m0..ml) (images of later elements can only
 * lower the sorted sequence, so no extension can be canonical).
 * Beat: a beats b iff a is above b (higher rank) in >= 4 of the 7 orders. Source = beats all others.
 * Usage: enum7 t mode lo hi [repfile [sampleevery [m2lo m2hi]]]   (repfile "-" = stdout; summary then to stderr)
 *   mode 0: all orbits (count all + no-source); mode 1: prune partial types that already have a source.
 *   lo..hi-1: range of m1 (chunk). repfile: write no-source representatives (7 indices + orbit size) every
 *   sampleevery-th one (default 1 = all).
 * Output: orbits, labelled sum, no-source orbits, no-source labelled sum, nodes, for the chunk.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define D 7
static int T, NP;
static int ARR[120][5], RK[120][5];
static int IMG[120][120];
static long long FACT[8] = {1,1,2,6,24,120,720,5040};

static int idx_of(const int *o) {
    int r = 0, used[5] = {0};
    for (int q = 0; q < T; q++) {
        int c = 0; for (int v = 0; v < o[q]; v++) if (!used[v]) c++;
        r = r * (T - q) + c; used[o[q]] = 1;
    }
    return r;
}
static void gen(void) {
    int o[5]; NP = (int)FACT[T];
    for (int a = 0; a < NP; a++) { /* unrank lexicographic */
        int used[5] = {0}, x = a, rad[5];
        for (int q = T - 1; q >= 0; q--) { rad[q] = x % (T - q); x /= (T - q); }
        for (int q = 0; q < T; q++) { int c = rad[q], v; for (v = 0; v < T; v++) if (!used[v]) { if (c == 0) break; c--; } o[q] = v; used[v] = 1; }
        for (int q = 0; q < T; q++) { ARR[a][q] = o[q]; RK[a][o[q]] = q; }
        if (idx_of(o) != a) { fprintf(stderr, "rank error\n"); exit(1); }
    }
    for (int c = 0; c < NP; c++) for (int m = 0; m < NP; m++) {
        for (int q = 0; q < T; q++) o[q] = RK[c][ARR[m][q]];
        IMG[c][m] = idx_of(o);
    }
}

static int M[D];
static long long n_orb, n_lab, n_ns, n_nslab, nodes, n_written;
static int mode, sampleevery = 1, m2lo = 0, m2hi = 1 << 20; static FILE *sumf;
static FILE *rep;
static int CNT[D + 1][5][5]; /* CNT[l][a][b] = # coords among 0..l-1 with a above b */

static void isort(int *x, int n) { for (int i = 1; i < n; i++) { int v = x[i], j = i - 1; while (j >= 0 && x[j] > v) { x[j + 1] = x[j]; j--; } x[j + 1] = v; } }

/* returns -1 if some chosen value gives a smaller prefix (prune), else 0; at full depth also computes stab */
static int test_prefix(int l, int *stab) {
    int K[D]; int st = 0;
    for (int a = 0; a <= l; a++) {
        if (a > 0 && M[a] == M[a - 1]) continue;
        int v = M[a];
        for (int b = 0; b <= l; b++) K[b] = IMG[v][M[b]];
        isort(K, l + 1);
        int cmp = 0;
        for (int b = 0; b <= l; b++) if (K[b] != M[b]) { cmp = K[b] < M[b] ? -1 : 1; break; }
        if (cmp < 0) return -1;
        if (cmp == 0) st++;
    }
    if (stab) *stab = st;
    return 0;
}
static int has_source(int l) { /* after coords 0..l-1 counted in CNT[l]; full if l == D */
    for (int a = 0; a < T; a++) {
        int ok = 1;
        for (int b = 0; b < T && ok; b++) if (b != a && CNT[l][a][b] < 4) ok = 0;
        if (ok) return 1;
    }
    return 0;
}
static void addcoord(int l, int m) { /* CNT[l+1] = CNT[l] + order m */
    for (int a = 0; a < T; a++) for (int b = 0; b < T; b++) CNT[l + 1][a][b] = CNT[l][a][b] + (RK[m][a] > RK[m][b]);
}
static void dfs(int l, int lo, int hi) { /* choose M[l] */
    int start = M[l - 1];
    for (int m = start; m < NP; m++) {
        if (l == 1 && (m < lo || m >= hi)) continue;
        if (l == 2 && (m < m2lo || m >= m2hi)) continue;
        M[l] = m; nodes++;
        if (test_prefix(l, NULL) < 0) continue;
        addcoord(l, m);
        if (mode == 1 && has_source(l + 1)) continue;
        if (l == D - 1) {
            int stab; test_prefix(l, &stab);
            long long mult = 1; int run = 1;
            for (int a = 1; a < D; a++) { if (M[a] == M[a - 1]) run++; else { mult *= FACT[run]; run = 1; } }
            mult *= FACT[run];
            long long lab = (FACT[T] / stab) * (FACT[D] / mult);
            if (FACT[T] % stab) { fprintf(stderr, "stab error\n"); exit(1); }
            n_orb++; n_lab += lab;
            if (!has_source(D)) {
                n_ns++; n_nslab += lab;
                if (rep && (n_ns % sampleevery == 0)) {
                    for (int a = 0; a < D; a++) fprintf(rep, "%d ", M[a]);
                    fprintf(rep, "%lld\n", lab); n_written++;
                }
            }
        } else dfs(l + 1, lo, hi);
    }
}
int main(int argc, char **argv) {
    if (argc < 5) { fprintf(stderr, "usage\n"); return 1; }
    T = atoi(argv[1]); mode = atoi(argv[2]);
    int lo = atoi(argv[3]), hi = atoi(argv[4]);
    sumf = stdout;
    if (argc > 5) { if (!strcmp(argv[5], "-")) { rep = stdout; sumf = stderr; } else rep = fopen(argv[5], "w"); }
    if (argc > 8) { m2lo = atoi(argv[7]); m2hi = atoi(argv[8]); }
    if (argc > 6) sampleevery = atoi(argv[6]);
    gen();
    M[0] = 0;
    memset(CNT, 0, sizeof CNT);
    addcoord(0, 0);
    dfs(1, lo, hi);
    fprintf(sumf, "t=%d mode=%d m1=[%d,%d) m2=[%d,%d) orbits=%lld labelled=%lld nosource_orbits=%lld nosource_labelled=%lld nodes=%lld written=%lld\n",
           T, mode, lo, hi, m2lo, m2hi, n_orb, n_lab, n_ns, n_nslab, nodes, n_written);
    if (rep && rep != stdout) fclose(rep); else if (rep) fflush(rep);
    return 0;
}
