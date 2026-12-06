/* fpenum.c -- second program for F(8) >= 7, i.e. (k,t) = (8,6).
 * Exhaustive generation of FP*(N, theta) instances, written from the STATEMENT of FP*(N, theta) only.
 *
 * Instance: a block structure on N items (blocks = chains, items ordered by position inside a block),
 * N distinct rows (cut sets: >= 2 items, at most one item per block) with nonsingular incidence matrix M,
 * integers c_j with 1 <= c_j <= |G_j| - 1, such that x = M^{-1}(c - theta 1) lies in (0,1)^N and is strictly
 * increasing with position inside every block.
 *
 * Generation: ALL N-subsets of the admissible rows (no symmetry reduction in the generation), ALL c in the box.
 * Pruning used (both are exact): (1) a partial row set that is linearly dependent is never extended
 * (rank over GF(2^31-1) equals rank over Q here because every minor of a 0/1 matrix with <= 6 rows has
 * absolute value <= 9 < p); (2) a partial c vector is not extended when some coordinate of x can no longer
 * reach (0,1) for any completion (exact integer interval bounds).  Mode "noprune" disables both
 * (every N-subset, exact Bareiss determinant, every c in the box) for cross-checking.
 *
 * After generation every valid labelled instance is tested for being canonical (lexicographically least
 * sorted list of (rowmask, c) codes over the automorphism group of the block structure = item permutations
 * preserving "same block" and the position inside the block). Canonical instances are printed with their
 * stabiliser size; the orbit-stabiliser sum must equal the labelled count (printed check).
 *
 * usage: fpenum SIZES THP THQ OUTFILE [noprune] [first_row_lo first_row_hi]
 *   SIZES like 2,1,1,1,1 ; theta = THP/THQ
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>

#define MAXN 6
#define PR 2147483647LL

static int N, nb, bsize[MAXN], blk[MAXN], pos[MAXN];
static int nrows, rows[64], rsz[64];
static long long thp, thq;
static int ngrp, grp[720][MAXN];
static unsigned char gmap[720][64];
static int noprune = 0;
static FILE *fo;
static int sel[MAXN];
static long long cnt_indep = 0, cnt_valid = 0, cnt_canon = 0, sum_orbit = 0, cnt_leafc = 0, cnt_fallback = 0;
static long long cnt_valid_by_first[64];
static long long sum_stabR_valid = 0, sum_stabR_nonsing = 0;
static int rowstab(void) { int g, i, j, st = 0; int codes[MAXN], img[MAXN];
  for (i = 0; i < N; i++) codes[i] = rows[sel[i]];
  for (g = 0; g < ngrp; g++) { for (i = 0; i < N; i++) img[i] = gmap[g][rows[sel[i]]];
    for (i = 1; i < N; i++) { int v = img[i]; j = i - 1; while (j >= 0 && img[j] > v) { img[j + 1] = img[j]; j--; } img[j + 1] = v; }
    int eq = 1; for (i = 0; i < N; i++) if (img[i] != codes[i]) { eq = 0; break; } st += eq; }
  return st; }
static long long bas[MAXN][MAXN]; static int piv[MAXN];

static long long mpow(long long a, long long e) { long long r = 1; a %= PR; if (a < 0) a += PR;
  while (e) { if (e & 1) r = r * a % PR; a = a * a % PR; e >>= 1; } return r; }

static long long bareiss(long long m[MAXN][MAXN], int n) { /* exact det, small entries */
  long long a[MAXN][MAXN]; int i, j, k; long long prev = 1, sign = 1;
  for (i = 0; i < n; i++) for (j = 0; j < n; j++) a[i][j] = m[i][j];
  for (k = 0; k < n - 1; k++) {
    if (a[k][k] == 0) { int r = -1; for (i = k + 1; i < n; i++) if (a[i][k]) { r = i; break; }
      if (r < 0) return 0; for (j = 0; j < n; j++) { long long t = a[k][j]; a[k][j] = a[r][j]; a[r][j] = t; } sign = -sign; }
    for (i = k + 1; i < n; i++) for (j = k + 1; j < n; j++) a[i][j] = (a[i][j] * a[k][k] - a[i][k] * a[k][j]) / prev;
    prev = a[k][k];
  }
  return sign * a[n - 1][n - 1];
}

/* adjugate-like pair (A, d): M A = d I exactly, d > 0 */
static int adjpair(long long M[MAXN][MAXN], long long A[MAXN][MAXN], long long *dout) {
  double a[MAXN][2 * MAXN]; int i, j, k, n = N; double det = 1.0;
  for (i = 0; i < n; i++) for (j = 0; j < 2 * n; j++) a[i][j] = (j < n) ? (double)M[i][j] : (j - n == i ? 1.0 : 0.0);
  for (k = 0; k < n; k++) {
    int r = k; for (i = k + 1; i < n; i++) if (fabs(a[i][k]) > fabs(a[r][k])) r = i;
    if (fabs(a[r][k]) < 1e-9) return 0;
    if (r != k) { for (j = 0; j < 2 * n; j++) { double t = a[k][j]; a[k][j] = a[r][j]; a[r][j] = t; } det = -det; }
    det *= a[k][k]; double pv = a[k][k];
    for (j = 0; j < 2 * n; j++) a[k][j] /= pv;
    for (i = 0; i < n; i++) if (i != k && a[i][k] != 0.0) { double f = a[i][k]; for (j = 0; j < 2 * n; j++) a[i][j] -= f * a[k][j]; }
  }
  long long d = llround(det); int ok = 1;
  if (d == 0) ok = 0;
  if (ok) { for (i = 0; i < n; i++) for (j = 0; j < n; j++) A[i][j] = llround(a[i][n + j] * (double)d);
    for (i = 0; i < n && ok; i++) for (j = 0; j < n && ok; j++) { long long s = 0; for (k = 0; k < n; k++) s += M[i][k] * A[k][j];
        if (s != (i == j ? d : 0)) ok = 0; } }
  if (!ok) { /* exact fallback: cofactors */
    cnt_fallback++;
    d = bareiss(M, n); if (d == 0) return 0;
    for (i = 0; i < n; i++) for (j = 0; j < n; j++) { long long sub[MAXN][MAXN]; int r2 = 0, c2;
        for (int r = 0; r < n; r++) { if (r == j) continue; c2 = 0; for (int c = 0; c < n; c++) { if (c == i) continue; sub[r2][c2++] = M[r][c]; } r2++; }
        long long cf = bareiss(sub, n - 1); A[i][j] = ((i + j) & 1) ? -cf : cf; }
    for (i = 0; i < n; i++) for (j = 0; j < n; j++) { long long s = 0; for (k = 0; k < n; k++) s += M[i][k] * A[k][j];
        if (s != (i == j ? d : 0)) { fprintf(stderr, "adj check failed\n"); exit(3); } }
  }
  if (d < 0) { d = -d; for (i = 0; i < n; i++) for (j = 0; j < n; j++) A[i][j] = -A[i][j]; }
  *dout = d; return 1;
}

static long long Am[MAXN][MAXN], Dd, QD; static int cc[MAXN];
static long long smin[MAXN + 1][MAXN], smax[MAXN + 1][MAXN];

static void canon_and_emit(long long *num) {
  int codes[MAXN], img[MAXN], i, j, g, stab = 0, canon = 1;
  for (i = 0; i < N; i++) codes[i] = (rows[sel[i]] << 3) | cc[i];
  for (g = 0; g < ngrp; g++) {
    for (i = 0; i < N; i++) img[i] = (gmap[g][rows[sel[i]]] << 3) | cc[i];
    for (i = 1; i < N; i++) { int v = img[i]; j = i - 1; while (j >= 0 && img[j] > v) { img[j + 1] = img[j]; j--; } img[j + 1] = v; }
    int cmp = 0; for (i = 0; i < N; i++) { if (img[i] != codes[i]) { cmp = img[i] < codes[i] ? -1 : 1; break; } }
    if (cmp < 0) { canon = 0; break; }
    if (cmp == 0) stab++;
  }
  if (!canon) return;
  cnt_canon++; sum_orbit += ngrp / stab;
  if (ngrp % stab) { fprintf(stderr, "stab does not divide\n"); exit(4); }
  fprintf(fo, "I");
  for (i = 0; i < N; i++) fprintf(fo, " %d", rows[sel[i]]);
  fprintf(fo, " |"); for (i = 0; i < N; i++) fprintf(fo, " %d", cc[i]);
  fprintf(fo, " | %lld |", QD); for (i = 0; i < N; i++) fprintf(fo, " %lld", num[i]);
  fprintf(fo, " | %d\n", stab);
}

static void cloop(int k, long long *P) {
  int e;
  if (!noprune) for (e = 0; e < N; e++) if (P[e] + smax[k][e] <= 0 || P[e] + smin[k][e] >= QD) return;
  if (k == N) {
    cnt_leafc++;
    for (e = 0; e < N; e++) if (P[e] <= 0 || P[e] >= QD) return;
    for (e = 0; e < N; e++) for (int f = 0; f < N; f++) if (blk[e] == blk[f] && pos[f] == pos[e] + 1 && !(P[e] < P[f])) return;
    cnt_valid++; cnt_valid_by_first[sel[0]]++; sum_stabR_valid += rowstab();
    canon_and_emit(P);
    return;
  }
  long long Q[MAXN];
  for (int c = 1; c <= rsz[sel[k]] - 1; c++) {
    long long dv = thq * c - thp; cc[k] = c;
    for (e = 0; e < N; e++) Q[e] = P[e] + Am[e][k] * dv;
    cloop(k + 1, Q);
  }
}

static void leaf(void) {
  long long M[MAXN][MAXN]; int i, j, e, k;
  for (i = 0; i < N; i++) for (j = 0; j < N; j++) M[i][j] = (rows[sel[i]] >> j) & 1;
  if (noprune) { if (bareiss(M, N) == 0) return; }
  if (!adjpair(M, Am, &Dd)) { if (!noprune) { fprintf(stderr, "independent set but singular?\n"); exit(5); } return; }
  cnt_indep++; if (ngrp <= 48) sum_stabR_nonsing += rowstab();
  QD = thq * Dd;
  /* x = Am (thq c - thp) / (thq Dd); column k of Am multiplies row k's d value */
  for (e = 0; e < N; e++) { smin[N][e] = smax[N][e] = 0; }
  for (k = N - 1; k >= 0; k--) {
    long long dlo = thq * 1 - thp, dhi = thq * (rsz[sel[k]] - 1) - thp;
    for (e = 0; e < N; e++) { long long a = Am[e][k] * dlo, b = Am[e][k] * dhi;
      smin[k][e] = smin[k + 1][e] + (a < b ? a : b); smax[k][e] = smax[k + 1][e] + (a < b ? b : a); }
  }
  long long P[MAXN] = {0};
  cloop(0, P);
}

static int addrow(int depth, int r) { /* GF(p) incremental independence; returns 1 if independent */
  long long v[MAXN]; int j, i;
  for (j = 0; j < N; j++) v[j] = (rows[r] >> j) & 1;
  for (i = 0; i < depth; i++) { long long f = v[piv[i]]; if (f) for (j = 0; j < N; j++) { v[j] = (v[j] - f * bas[i][j]) % PR; if (v[j] < 0) v[j] += PR; } }
  int p = -1; for (j = 0; j < N; j++) if (v[j]) { p = j; break; }
  if (p < 0) return 0;
  long long inv = mpow(v[p], PR - 2);
  for (j = 0; j < N; j++) bas[depth][j] = v[j] * inv % PR;
  piv[depth] = p; return 1;
}

static void comb(int depth, int start, int lo, int hi) {
  if (depth == N) { leaf(); return; }
  int a = start, b = nrows - (N - depth);
  if (depth == 0) { if (a < lo) a = lo; if (b > hi) b = hi; }
  for (int r = a; r <= b; r++) {
    sel[depth] = r;
    if (!noprune) { if (!addrow(depth, r)) continue; }
    comb(depth + 1, r + 1, lo, hi);
  }
}

static int perm[MAXN], used[MAXN];
static void genperm(int k) {
  if (k == N) {
    for (int e = 0; e < N; e++) for (int f = 0; f < N; f++) {
      if ((blk[e] == blk[f]) != (blk[perm[e]] == blk[perm[f]])) return; }
    for (int e = 0; e < N; e++) if (pos[perm[e]] != pos[e]) return;
    memcpy(grp[ngrp], perm, sizeof(perm)); ngrp++; return;
  }
  for (int v = 0; v < N; v++) if (!used[v]) { used[v] = 1; perm[k] = v; genperm(k + 1); used[v] = 0; }
}

int main(int argc, char **argv) {
  if (argc < 5) { fprintf(stderr, "usage\n"); return 1; }
  char buf[64]; strncpy(buf, argv[1], 63); buf[63] = 0;
  char *t = strtok(buf, ","); N = 0; nb = 0;
  while (t) { int s = atoi(t); bsize[nb] = s; for (int m = 0; m < s; m++) { blk[N] = nb; pos[N] = m; N++; } nb++; t = strtok(NULL, ","); }
  thp = atoll(argv[2]); thq = atoll(argv[3]);
  fo = fopen(argv[4], "w"); if (!fo) return 2;
  int lo = 0, hi = 1 << 30;
  if (argc > 5 && strcmp(argv[5], "noprune") == 0) noprune = 1;
  if (argc > 7) { lo = atoi(argv[6]); hi = atoi(argv[7]); }
  nrows = 0;
  for (int m = 0; m < (1 << N); m++) {
    int pc = __builtin_popcount(m); if (pc < 2) continue;
    int okb = 1, seen = 0; for (int e = 0; e < N; e++) if ((m >> e) & 1) { if ((seen >> blk[e]) & 1) okb = 0; seen |= 1 << blk[e]; }
    if (!okb) continue; rows[nrows] = m; rsz[nrows] = pc; nrows++;
  }
  ngrp = 0; genperm(0);
  for (int g = 0; g < ngrp; g++) for (int m = 0; m < (1 << N); m++) { int im = 0; for (int e = 0; e < N; e++) if ((m >> e) & 1) im |= 1 << grp[g][e]; gmap[g][m] = im; }
  fprintf(fo, "# structure %s N=%d theta=%lld/%lld rows=%d group=%d mode=%s firstrow=[%d,%d]\n", argv[1], N, thp, thq, nrows, ngrp, noprune ? "noprune" : "prune", lo, hi > nrows ? nrows - 1 : hi);
  comb(0, 0, lo, hi);
  fprintf(fo, "# nonsingular_rowsets %lld c_leaves %lld valid_labelled %lld canonical %lld orbit_sum %lld fallback %lld\n",
          cnt_indep, cnt_leafc, cnt_valid, cnt_canon, sum_orbit, cnt_fallback);
  fprintf(fo, "# rowset_orbit_c_pairs %lld (rem %lld) nonsingular_rowset_orbits %lld (rem %lld; 0 if group > 48)\n", sum_stabR_valid / ngrp, sum_stabR_valid % ngrp, sum_stabR_nonsing / ngrp, sum_stabR_nonsing % ngrp);
  fprintf(fo, "# END\n");
  fclose(fo);
  printf("structure %s theta=%lld/%lld rows=%d group=%d mode=%s nonsingular_rowsets %lld c_leaves %lld valid_labelled %lld canonical %lld orbit_sum %lld orbit_check %s fallback %lld rowset_orbit_c_pairs %lld nonsingular_rowset_orbits %lld\n",
         argv[1], thp, thq, nrows, ngrp, noprune ? "noprune" : "prune", cnt_indep, cnt_leafc, cnt_valid, cnt_canon, sum_orbit, sum_orbit == cnt_valid ? "OK" : "FAIL", cnt_fallback, sum_stabR_valid / ngrp, sum_stabR_nonsing / ngrp);
  return 0;
}
