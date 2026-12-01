/* cert5r.c = cert5.c with ROW GENERATION (lens k4-census, run 2026-11-30-1805): fast per-orbit tail certificate for 5-point types in 7 coords.
 * For each representative (enum7 format: 7 permutation indices + orbit size) it
 *  1. lists the minimal admissible pieces (DFS copied from attempts/k4-net/code/pieces.c),
 *  2. solves in doubles the p-side LP  max z  s.t.  z <= sum_i sum_{h<=r_i} d_{i,h-1}  (every minimal piece r),
 *     sum_i sum_{q<=rank_i(j)} d_{i,q} <= 1 (every point j), d >= 0   (dictionary simplex, Dantzig rule, rhs
 *     perturbed against cycling). Its optimal duals are lambda (piece rows) and u >= 0 (point rows),
 *  3. rounds to an EXACT integer certificate over L = 10^6: integer weights w_r (sum L), integer u_j, then lifts
 *     every u_j by the largest violation of G_i(h) <= U_i(h); all in int64. Certified iff sum u_j <= C*L.
 * The certificate (lambda, u) proves V <= sum u on the closure of the type (tail lemma, see report).
 * Row generation: LP on a working set S of pieces (start: the K0 pieces with smallest sum r_i); the restricted
 * LP value z_S is >= LPval and its duals already give a valid certificate, so stop as soon as z_S <= ZSTOP;
 * else add the (up to ADD) most violated pieces at the current optimum d and re-solve; optimal if none violated.
 * usage: cert5r REPS C_NUM(out of 10^6) SMAX [CERTOUT]   (first pass: only pieces with sum r_i <= SMAX;
 *        if that LP fails or its bound exceeds C, a second pass uses all minimal pieces)   -> summary line; optional certificate lines for verify_k4.py
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <time.h>
#define D 7
#define T 5
#define KK 4
#define MAXP 4096
static int ARR[120][5], RK[120][5];
static int rk[T][D], sord[D][T];
static int PC[MAXP][D], NPC;
static int R[D], COV[T], NEEDT[T], SMAX = 99, SUMR;
static void dfs(int i) {
    if (i == D) {
        for (int j = 0; j < T; j++) if (COV[j] < KK) return;
        for (int j = 0; j < T; j++) if (NEEDT[j] && COV[j] != KK) return;
        if (NPC < MAXP) memcpy(PC[NPC], R, sizeof R);
        NPC++; return;
    }
    int rem = D - i - 1;
    for (int r = 0; r <= T; r++) {
        int ok = 1;
        for (int q = 0; q < r; q++) COV[sord[i][q]]++;
        if (r > 0) NEEDT[sord[i][r - 1]]++;
        for (int j = 0; j < T && ok; j++) { if (COV[j] + rem < KK) ok = 0; if (NEEDT[j] && COV[j] > KK) ok = 0; }
        if (ok && SUMR + r <= SMAX) { R[i] = r; SUMR += r; dfs(i + 1); SUMR -= r; }
        for (int q = 0; q < r; q++) COV[sord[i][q]]--;
        if (r > 0) NEEDT[sord[i][r - 1]]--;
    }
}
/* dictionary simplex, rows = NPC + T, cols = 36 */
#define NC 36
static double A[MAXP + T][NC], beta[MAXP + T], gam[NC];
static int basic[MAXP + T], nonb[NC]; /* var ids: 0..35 original, 36+k slack of row k */
static int simplex(int m, double *zval) {
    for (int it = 0; it < 5000; it++) {
        int e = -1; double best = 1e-11;
        for (int c = 0; c < NC; c++) if (gam[c] > best) { best = gam[c]; e = c; }
        if (e < 0) return it;
        int l = -1; double rat = 1e300;
        for (int k = 0; k < m; k++) if (A[k][e] > 1e-11) { double q = beta[k] / A[k][e]; if (q < rat - 1e-15) { rat = q; l = k; } }
        if (l < 0) return -1; /* unbounded: impossible here */
        double piv = A[l][e];
        for (int c = 0; c < NC; c++) A[l][c] /= piv;
        A[l][e] = 1.0 / piv; beta[l] /= piv;
        for (int k = 0; k < m; k++) if (k != l) {
            double f = A[k][e]; if (f == 0.0) continue;
            for (int c = 0; c < NC; c++) A[k][c] -= f * A[l][c];
            A[k][e] = -f * A[l][e]; beta[k] -= f * beta[l];
        }
        { double f = gam[e]; for (int c = 0; c < NC; c++) gam[c] -= f * A[l][c]; gam[e] = -f * A[l][e]; *zval += f * beta[l]; }
        int tmp = basic[l]; basic[l] = nonb[e]; nonb[e] = tmp;
    }
    return -2;
}
static void unrank(void) {
    for (int a = 0; a < 120; a++) {
        int used[5] = {0}, x = a, rad[5], o[5];
        for (int q = 4; q >= 0; q--) { rad[q] = x % (5 - q); x /= (5 - q); }
        for (int q = 0; q < 5; q++) { int c = rad[q], v; for (v = 0; v < 5; v++) if (!used[v]) { if (c == 0) break; c--; } o[q] = v; used[v] = 1; }
        for (int q = 0; q < 5; q++) { ARR[a][q] = o[q]; RK[a][o[q]] = q; }
    }
}

static int Sset[MAXP], inS[MAXP];
static double costk[MAXP];
static int build_solve(int ns, double *z) {
    int m = ns + T;
    for (int a = 0; a < ns; a++) {
        int k = Sset[a];
        A[a][0] = 1.0;
        for (int i = 0; i < D; i++) for (int q = 0; q < T; q++) A[a][1 + i * T + q] = (q < PC[k][i]) ? -1.0 : 0.0;
        beta[a] = 1e-9 * (1.0 + (double)((k * 2654435761u) % 1000) / 1000.0);
    }
    for (int j = 0; j < T; j++) {
        double *row = A[ns + j]; row[0] = 0.0;
        for (int i = 0; i < D; i++) for (int q = 0; q < T; q++) row[1 + i * T + q] = (q <= rk[j][i]) ? 1.0 : 0.0;
        beta[ns + j] = 1.0;
    }
    for (int c = 0; c < NC; c++) { gam[c] = (c == 0) ? 1.0 : 0.0; nonb[c] = c; }
    for (int k = 0; k < m; k++) basic[k] = NC + k;
    *z = 0; return simplex(m, z);
}
int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "usage: cert5r REPS CNUM K0 ADD [CERTOUT]\n"); return 1; }
    FILE *in = strcmp(argv[1], "-") ? fopen(argv[1], "r") : stdin; long long CN = atoll(argv[2]);
    int K0 = atoi(argv[3]), ADD = atoi(argv[4]); FILE *co = argc > 5 ? fopen(argv[5], "w") : NULL;
    const long long L = 1000000; double ZSTOP = (double)CN / L - 0.003;
    unrank();
    long long n = 0, ncert = 0, nfail = 0, nlpfail = 0, maxb = 0, piv_tot = 0, npc_tot = 0, rounds_tot = 0, rows_tot = 0, nearly = 0; int idx[7]; long long size;
    double maxz = 0; clock_t t0 = clock();
    while (fscanf(in, "%d %d %d %d %d %d %d %lld", &idx[0], &idx[1], &idx[2], &idx[3], &idx[4], &idx[5], &idx[6], &size) == 8) {
        n++;
        for (int i = 0; i < D; i++) for (int q = 0; q < T; q++) { sord[i][q] = ARR[idx[i]][q]; rk[ARR[idx[i]][q]][i] = q; }
        NPC = 0; SUMR = 0; SMAX = 99; memset(COV, 0, sizeof COV); memset(NEEDT, 0, sizeof NEEDT); dfs(0);
        if (NPC > MAXP) { fprintf(stderr, "too many pieces\n"); return 1; }
        npc_tot += NPC;
        /* initial working set: K0 pieces with smallest sum r_i (stable by index) */
        int ns = 0; for (int k = 0; k < NPC; k++) inS[k] = 0;
        for (int sm = 0; sm <= 35 && ns < K0; sm++) for (int k = 0; k < NPC && ns < K0; k++) { int ss = 0; for (int i = 0; i < D; i++) ss += PC[k][i]; if (ss == sm) { Sset[ns++] = k; inS[k] = 1; } }
        double z = 0; int its = 0, ok = 0, rounds = 0;
        while (1) {
            rounds++;
            int it = build_solve(ns, &z);
            if (it < 0) break;
            its += it;
            if (z <= ZSTOP) { ok = 1; break; }
            /* primal d */
            double d[NC]; for (int c = 0; c < NC; c++) d[c] = 0.0;
            for (int k = 0; k < ns + T; k++) if (basic[k] < NC) d[basic[k]] = beta[k];
            int nv = 0;
            for (int k = 0; k < NPC; k++) if (!inS[k]) {
                double cst = 0; for (int i = 0; i < D; i++) for (int q = 0; q < PC[k][i]; q++) cst += d[1 + i * T + q];
                costk[k] = cst; if (cst < z - 1e-9) nv++;
            }
            if (nv == 0) { ok = 1; break; }
            if (rounds > 40 || ns + ADD >= MAXP) break;
            for (int a = 0; a < ADD && nv > 0; a++) { /* add most violated */
                int best = -1; for (int k = 0; k < NPC; k++) if (!inS[k] && costk[k] < z - 1e-9 && (best < 0 || costk[k] < costk[best])) best = k;
                if (best < 0) break;
                Sset[ns++] = best; inS[best] = 1; nv--;
            }
        }
        rounds_tot += rounds; rows_tot += ns;
        if (!ok) { nlpfail++; continue; }
        piv_tot += its; if (z > maxz) maxz = z;
        static double y[MAXP + T];
        int m = ns + T;
        for (int k = 0; k < m; k++) y[k] = 0.0;
        for (int c = 0; c < NC; c++) if (nonb[c] >= NC) y[nonb[c] - NC] = -gam[c] > 0 ? -gam[c] : 0.0;
        static long long w[MAXP]; long long sw = 0; int kmax = -1;
        for (int a = 0; a < ns; a++) { w[a] = llround(y[a] * L); if (w[a] < 0) w[a] = 0; sw += w[a]; if (kmax < 0 || w[a] > w[kmax]) kmax = a; }
        if (kmax < 0 || w[kmax] + (L - sw) < 0) { nfail++; continue; }
        w[kmax] += L - sw;
        long long u[T], viol = 0;
        for (int j = 0; j < T; j++) u[j] = llround(y[ns + j] * L);
        long long G[D][T + 1]; memset(G, 0, sizeof G);
        for (int a = 0; a < ns; a++) if (w[a]) for (int i = 0; i < D; i++) for (int h = 1; h <= PC[Sset[a]][i]; h++) G[i][h] += w[a];
        for (int i = 0; i < D; i++) for (int h = 1; h <= T; h++) {
            long long U = 0; for (int j = 0; j < T; j++) if (rk[j][i] >= h - 1) U += u[j];
            if (G[i][h] - U > viol) viol = G[i][h] - U;
        }
        long long bnd = 0; for (int j = 0; j < T; j++) { u[j] += viol; bnd += u[j]; }
        for (int a = 0; a < ns; a++) if (w[a]) for (int j = 0; j < T; j++) { int cv = 0; for (int i = 0; i < D; i++) cv += rk[j][i] < PC[Sset[a]][i]; if (cv < KK) { fprintf(stderr, "inadmissible\n"); return 1; } }
        if (bnd > maxb) maxb = bnd;
        if (bnd <= CN) ncert++; else nfail++;
        if (co) {
            for (int i = 0; i < 7; i++) fprintf(co, "%d ", idx[i]);
            fprintf(co, "| %lld | %lld |", size, L);
            for (int j = 0; j < T; j++) fprintf(co, " %lld/%lld", u[j], L);
            fprintf(co, " |"); int first = 1;
            for (int a = 0; a < ns; a++) if (w[a]) { fprintf(co, "%s", first ? " " : ";"); first = 0; for (int i = 0; i < D; i++) fprintf(co, "%d", PC[Sset[a]][i]); fprintf(co, ":%lld", w[a]); }
            fprintf(co, "\n");
        }
    }
    double secs = (double)(clock() - t0) / CLOCKS_PER_SEC;
    printf("K0=%d ADD=%d n=%lld certified(<=%lld/1e6)=%lld not=%lld unresolved=%lld max_restricted_z=%.9f max_exact_bound=%lld/1000000 mean_pieces=%.1f mean_rows=%.1f mean_rounds=%.2f mean_pivots=%.1f cpu=%.2fs per_orbit=%.3fms\n",
           K0, ADD, n, CN, ncert, nfail, nlpfail, maxz, maxb, (double)npc_tot / (n ? n : 1), (double)rows_tot / (n ? n : 1), (double)rounds_tot / (n ? n : 1), (double)piv_tot / (n ? n : 1), secs, 1e3 * secs / (n ? n : 1));
    if (co) fclose(co);
    return 0;
}
