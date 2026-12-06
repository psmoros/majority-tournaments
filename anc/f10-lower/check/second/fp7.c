/* fp7.c -- second program for F(10) >= 8, i.e. (k,t) = (10,7).
 * Origin: structure parsing, admissible-row list, block-structure group and the float-adjugate-with-exact-check
 * idea follow the second program of the F(8) >= 7 proof (../../f8-lower/check/second/fpenum.c). Everything else (orderly generation with bitset canonicity, instance-orbit counting under
 * the row-set stabiliser, the membership LP with exact integer reconstruction of primal and dual certificates,
 * extra-row handling) is written here from the definitions of FP*(N, theta) in PROOF.md
 * Section 4.
 *
 * Instance of FP*(N, theta) (+ NX extra rows): block structure E on N items (blocks = chains, position 0 = bottom);
 * N distinct cut sets G_j (>= 2 items, at most one per block) with nonsingular 0/1 matrix M; integers
 * 1 <= c_j <= |G_j| - 1; x = M^{-1}(c - theta 1) in (0,1)^N, strictly increasing along chains. Allowed family
 * Y = top-segment sets L with |L cap G_j| <= c_j (and, with extra rows, |L cap E| <= c*(E) = ceil(x(E) + theta)
 * for the chosen further cut sets E with |E| >= 2, c*(E) < |E|). Question: x in conv{1_L : L in Y}.
 *
 * Membership: LP  max x.w  s.t. w(L) <= 1 (L in Y), w >= 0  (dual of  min sum lambda  s.t.  sum lambda_L 1_L >= x).
 * Floating simplex (Bland's rule) only proposes an optimal basis. From the basis the program reconstructs, in exact
 * integer arithmetic, lambda (weights on the tight sets) and mu (slack on zero coordinates) with
 * sum_i lambda_i 1_{L_i} - sum_{e in Z} mu_e 1_e = x exactly, checks lambda, mu >= 0, and accepts membership iff
 * sum lambda <= 1 (then sum lambda_L 1_L >= x with total weight <= 1; put the rest on the empty set, and Lemma 4.2
 * (trimming) gives x in conv(Y)). Otherwise it reconstructs w exactly and accepts a FAILURE only if w >= 0,
 * w(L) <= 1 for every L in Y (all checked) and w.x > 1 (exact dual certificate). Anything else: UNDECIDED.
 *
 * Generation modes: ORD (orderly): DFS over increasing tuples of row masks; a prefix is kept iff its rows are linearly
 * independent (GF(p) elimination, p = 2^31-1 > Hadamard bound 7^(7/2) < 908 for 0/1 minors) and it is canonical:
 * no group element g makes sorted(g P) lexicographically smaller than P (bitset test: for equal-size sets A != B,
 * sorted(A) < sorted(B) iff min(A xor B) lies in A). Prefix lemma (PROOF.md Lemma 4.5 (d)) makes this complete.
 * LAB (labelled): every N-subset of independent rows, instance-level canonicity over the whole group (cross-check).
 *
 * usage: fp7 SIZES THP THQ NX MODE(ord|lab) OUTFILE CERTFILE W WID [certsample]
 *        fp7 single THP THQ N NX m_1..m_N c_1..c_N      (one instance on the block structure 1^N)
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>

#define MAXN 7
#define MAXG 5040
#define PR 2147483647LL
typedef unsigned __int128 u128;
typedef long long ll;

static int N, nb, bsize[MAXN], blk[MAXN], pos[MAXN], NX = 0, lab = 0;
static int nrows, rows[128], rsz[128];
static ll thp, thq;
static int ngrp, grp[MAXG][MAXN];
static unsigned char gmap[MAXG][128];
static int ntops, tops[128];
static int ncuts, cuts[128];
static int sel[MAXN];
static FILE *fo, *fc;
static int W = 1, WID = 0, countonly = 0; static ll splitcnt = 0, splitdone = 0; static ll certsample = 1;
static ll c_nodes = 0, c_rowsets = 0, c_leaves = 0, c_validlab = 0, c_inst = 0, c_orbsum = 0, c_fallback = 0;
static ll c_pass = 0, c_fail = 0, c_undec = 0, c_passall = 0, c_xtests = 0, c_xfail = 0, c_lp = 0, c_noelig = 0;
static u128 img[MAXN + 1][MAXG];
static u128 Sb[MAXN + 1];
static int stabl[MAXG], nstab;

static inline u128 bit(int m) { return ((u128)1) << m; }

/* ---------------- exact small linear algebra ---------------- */
static ll bareiss(ll m[MAXN][MAXN], int n) {
  ll a[MAXN][MAXN]; int i, j, k; ll prev = 1, sign = 1;
  if (n == 0) return 1;
  for (i = 0; i < n; i++) for (j = 0; j < n; j++) a[i][j] = m[i][j];
  for (k = 0; k < n - 1; k++) {
    if (a[k][k] == 0) { int r = -1; for (i = k + 1; i < n; i++) if (a[i][k]) { r = i; break; }
      if (r < 0) return 0; for (j = 0; j < n; j++) { ll t = a[k][j]; a[k][j] = a[r][j]; a[r][j] = t; } sign = -sign; }
    for (i = k + 1; i < n; i++) for (j = k + 1; j < n; j++) a[i][j] = (a[i][j] * a[k][k] - a[i][k] * a[k][j]) / prev;
    prev = a[k][k];
  }
  return sign * a[n - 1][n - 1];
}
/* adjugate pair: M A = d I exactly with d = det M != 0, d > 0 after sign normalisation. returns 0 if singular */
static int adjpair(ll M[MAXN][MAXN], int n, ll A[MAXN][MAXN], ll *dout) {
  double a[MAXN][2 * MAXN]; int i, j, k; double det = 1.0; int ok = 1; ll d;
  for (i = 0; i < n; i++) for (j = 0; j < 2 * n; j++) a[i][j] = (j < n) ? (double)M[i][j] : (j - n == i ? 1.0 : 0.0);
  for (k = 0; k < n && ok; k++) {
    int r = k; for (i = k + 1; i < n; i++) if (fabs(a[i][k]) > fabs(a[r][k])) r = i;
    if (fabs(a[r][k]) < 1e-9) { ok = 0; break; }
    if (r != k) { for (j = 0; j < 2 * n; j++) { double t = a[k][j]; a[k][j] = a[r][j]; a[r][j] = t; } det = -det; }
    det *= a[k][k]; double pv = a[k][k];
    for (j = 0; j < 2 * n; j++) a[k][j] /= pv;
    for (i = 0; i < n; i++) if (i != k && a[i][k] != 0.0) { double f = a[i][k]; for (j = 0; j < 2 * n; j++) a[i][j] -= f * a[k][j]; }
  }
  if (ok) { d = llround(det); if (d == 0) ok = 0; }
  if (ok) {
    for (i = 0; i < n; i++) for (j = 0; j < n; j++) A[i][j] = llround(a[i][n + j] * (double)d);
    for (i = 0; i < n && ok; i++) for (j = 0; j < n && ok; j++) { ll s = 0; for (k = 0; k < n; k++) s += M[i][k] * A[k][j]; if (s != (i == j ? d : 0)) ok = 0; }
  }
  if (!ok) {
    c_fallback++;
    d = bareiss(M, n); if (d == 0) return 0;
    for (i = 0; i < n; i++) for (j = 0; j < n; j++) { ll sub[MAXN][MAXN]; int r2 = 0;
        for (int r = 0; r < n; r++) { if (r == j) continue; int c2 = 0; for (int c = 0; c < n; c++) { if (c == i) continue; sub[r2][c2++] = M[r][c]; } r2++; }
        ll cf = bareiss(sub, n - 1); A[i][j] = ((i + j) & 1) ? -cf : cf; }
    for (i = 0; i < n; i++) for (j = 0; j < n; j++) { ll s = 0; for (k = 0; k < n; k++) s += M[i][k] * A[k][j];
        if (s != (i == j ? d : 0)) { fprintf(stderr, "adjugate check failed\n"); exit(3); } }
  }
  if (d < 0) { d = -d; for (i = 0; i < n; i++) for (j = 0; j < n; j++) A[i][j] = -A[i][j]; }
  *dout = d; return 1;
}

/* ---------------- membership LP ---------------- */
/* x = num[e]/QD. Allowed family given as list Y of masks. Returns 1 member, -1 failure (dual verified), 0 undecided.
 * On return certificate text in cbuf. */
static char cbuf[4096];
static int member(const ll *num, ll QD, const int *Y, int m) {
  static double T[130][MAXN], b[130], cst[MAXN]; static int rowv[130], colv[MAXN];
  int i, j, n = N, it;
  c_lp++;
  for (i = 0; i < m; i++) { for (j = 0; j < n; j++) T[i][j] = (Y[i] >> j) & 1; b[i] = 1.0; rowv[i] = n + i; }
  for (j = 0; j < n; j++) { cst[j] = (double)num[j] / (double)QD; colv[j] = j; }
  for (it = 0; it < 5000; it++) {
    int s = -1; for (j = 0; j < n; j++) if (cst[j] > 1e-11 && (s < 0 || colv[j] < colv[s])) s = j;
    if (s < 0) break;
    int r = -1; double best = 0;
    for (i = 0; i < m; i++) if (T[i][s] > 1e-11) { double q = b[i] / T[i][s];
        if (r < 0 || q < best - 1e-12 || (q < best + 1e-12 && rowv[i] < rowv[r])) { r = i; best = q; } }
    if (r < 0) { snprintf(cbuf, sizeof cbuf, "unbounded?"); return 0; }
    double p = T[r][s];
    for (i = 0; i < m; i++) if (i != r && T[i][s] != 0.0) { double f = T[i][s] / p;
        for (j = 0; j < n; j++) if (j != s) T[i][j] -= f * T[r][j]; b[i] -= f * b[r]; T[i][s] = -f; }
    { double f = cst[s] / p; for (j = 0; j < n; j++) if (j != s) cst[j] -= f * T[r][j]; cst[s] = -f; }
    for (j = 0; j < n; j++) if (j != s) T[r][j] /= p; b[r] /= p; T[r][s] = 1.0 / p;
    int t = rowv[r]; rowv[r] = colv[s]; colv[s] = t;
  }
  /* nonbasic: colv. tight sets and zero coordinates */
  int Lt[MAXN], nL = 0, Z[MAXN], nZ = 0;
  for (j = 0; j < n; j++) { if (colv[j] < n) Z[nZ++] = colv[j]; else Lt[nL++] = Y[colv[j] - n]; }
  /* primal system B y = num : columns 1_{L_i} (i < nL), -u_e (e in Z) */
  ll B[MAXN][MAXN], A[MAXN][MAXN], d;
  for (i = 0; i < n; i++) { for (j = 0; j < nL; j++) B[i][j] = (Lt[j] >> i) & 1; for (j = 0; j < nZ; j++) B[i][nL + j] = (Z[j] == i) ? -1 : 0; }
  if (!adjpair(B, n, A, &d)) { snprintf(cbuf, sizeof cbuf, "singular basis"); return 0; }
  ll Yv[MAXN]; int okp = 1; __int128 sl = 0;
  for (i = 0; i < n; i++) { ll s = 0; for (j = 0; j < n; j++) s += A[i][j] * num[j]; Yv[i] = s; if (s < 0) okp = 0; }
  for (i = 0; i < nL; i++) sl += Yv[i];
  /* exact re-check of B Yv = d num */
  for (i = 0; i < n; i++) { __int128 s = 0; for (j = 0; j < n; j++) s += (__int128)B[i][j] * Yv[j]; if (s != (__int128)d * num[i]) { fprintf(stderr, "primal reconstruction failed\n"); exit(6); } }
  __int128 den = (__int128)d * QD;
  if (okp && sl <= den) {
    /* certificate: weights Yv[i]/(d QD) on L_i; coverage = x + mu >= x; total <= 1 */
    int o = snprintf(cbuf, sizeof cbuf, "P %lld", (ll)den);
    for (i = 0; i < nL; i++) if (Yv[i] > 0) o += snprintf(cbuf + o, sizeof cbuf - o, " %d:%lld", Lt[i], Yv[i]);
    return 1;
  }
  /* dual system: rows 1_{L_i}^T w = 1 ; w_e = 0 for e in Z */
  ll Bd[MAXN][MAXN], Ad[MAXN][MAXN], dd;
  for (i = 0; i < nL; i++) for (j = 0; j < n; j++) Bd[i][j] = (Lt[i] >> j) & 1;
  for (i = 0; i < nZ; i++) for (j = 0; j < n; j++) Bd[nL + i][j] = (Z[i] == j);
  if (!adjpair(Bd, n, Ad, &dd)) { snprintf(cbuf, sizeof cbuf, "singular dual basis"); return 0; }
  ll Wv[MAXN]; int okd = 1;
  for (i = 0; i < n; i++) { ll s = 0; for (j = 0; j < nL; j++) s += Ad[i][j]; Wv[i] = s; if (s < 0) okd = 0; }
  for (i = 0; i < m && okd; i++) { ll s = 0; for (j = 0; j < n; j++) if ((Y[i] >> j) & 1) s += Wv[j]; if (s > dd) okd = 0; }
  __int128 wx = 0; for (j = 0; j < n; j++) wx += (__int128)Wv[j] * num[j];
  if (okd && wx > (__int128)dd * QD) {
    int o = snprintf(cbuf, sizeof cbuf, "D %lld", dd);
    for (j = 0; j < n; j++) o += snprintf(cbuf + o, sizeof cbuf - o, " %lld", Wv[j]);
    return -1;
  }
  snprintf(cbuf, sizeof cbuf, "U okp=%d okd=%d", okp, okd);
  return 0;
}

/* ---------------- instance processing ---------------- */
static ll Am[MAXN][MAXN], Dd, QD; static int cc[MAXN];
static ll smin[MAXN + 1][MAXN], smax[MAXN + 1][MAXN];
static int posmask[128];

static int buildY(const int *G, const int *cap, int ng, int *Y) {
  int m = 0;
  for (int t = 0; t < ntops; t++) { int L = tops[t], ok = 1;
    for (int j = 0; j < ng && ok; j++) if (__builtin_popcount(L & G[j]) > cap[j]) ok = 0;
    if (ok) Y[m++] = L; }
  return m;
}

static void emit(const ll *num, int stabsz, const char *tag, const char *cert, int force) {
  if (!fc) return;
  if (!force && (c_inst % certsample) != 0) return;
  fprintf(fc, "I");
  for (int i = 0; i < N; i++) fprintf(fc, " %d", rows[sel[i]]);
  fprintf(fc, " |"); for (int i = 0; i < N; i++) fprintf(fc, " %d", cc[i]);
  fprintf(fc, " | %s | %s\n", tag, cert);
}

static void test_instance(const ll *num, int stabsz) {
  int G[MAXN + 2], cap[MAXN + 2], Y[130], m, i;
  for (i = 0; i < N; i++) { G[i] = rows[sel[i]]; cap[i] = cc[i]; }
  if (NX == 0) {
    m = buildY(G, cap, N, Y);
    int r = member(num, QD, Y, m);
    if (r == 1) { c_pass++; emit(num, stabsz, "T", cbuf, 0); }
    else if (r == -1) { c_fail++; emit(num, stabsz, "T", cbuf, 1); fprintf(fo, "FAIL instance (see cert)\n"); }
    else { c_undec++; emit(num, stabsz, "T", cbuf, 1); fprintf(fo, "UNDECIDED %s\n", cbuf); }
    return;
  }
  /* eligible further cut sets */
  int el[128], ecap[128], ne = 0;
  for (int k = 0; k < ncuts; k++) { int E = cuts[k]; ll S = (ll)thp * Dd; for (int e = 0; e < N; e++) if ((E >> e) & 1) S += num[e];
    ll cs = (S + QD - 1) / QD; /* S > 0 */
    if (cs < __builtin_popcount(E)) { el[ne] = E; ecap[ne] = (int)cs; ne++; } }
  if (ne == 0) c_noelig++;
  /* all at once */
  int GA[MAXN + 128], CA[MAXN + 128];
  for (i = 0; i < N; i++) { GA[i] = G[i]; CA[i] = cap[i]; }
  for (i = 0; i < ne; i++) { GA[N + i] = el[i]; CA[N + i] = ecap[i]; }
  m = buildY(GA, CA, N + ne, Y);
  int r = member(num, QD, Y, m);
  if (r == 1) { c_pass++; c_passall++; emit(num, stabsz, "A", cbuf, 0); return; }
  /* per choice: one set (NX = 1) or every pair E1 <= E2 (NX = 2) */
  int allok = 1, und = 0;
  for (int a = 0; a < ne; a++) for (int bq = (NX == 2 ? a : a); bq < (NX == 2 ? ne : a + 1); bq++) {
    G[N] = el[a]; cap[N] = ecap[a]; G[N + 1] = el[bq]; cap[N + 1] = ecap[bq];
    m = buildY(G, cap, N + (NX == 2 ? 2 : 1), Y);
    c_xtests++;
    int rr = member(num, QD, Y, m);
    char tg[64]; snprintf(tg, sizeof tg, "E %d %d", el[a], NX == 2 ? el[bq] : -1);
    if (rr == 1) emit(num, stabsz, tg, cbuf, 1);
    else if (rr == -1) { allok = 0; c_xfail++; emit(num, stabsz, tg, cbuf, 1); fprintf(fo, "FAIL extra %s\n", tg); }
    else { und = 1; emit(num, stabsz, tg, cbuf, 1); fprintf(fo, "UNDECIDED extra %s %s\n", tg, cbuf); }
  }
  if (ne == 0) { /* no further set: only T rows (already tested above as the all-at-once family) */
    if (r == -1) { allok = 0; c_xfail++; emit(num, stabsz, "T", cbuf, 1); fprintf(fo, "FAIL noextra\n"); }
    else { und = 1; emit(num, stabsz, "T", cbuf, 1); }
  }
  if (und) c_undec++; else if (allok) c_pass++; else c_fail++;
}

static int lexless_codes(int *a, int *b, int n) { for (int i = 0; i < n; i++) if (a[i] != b[i]) return a[i] < b[i]; return 0; }
static void sort7(int *v, int n) { for (int i = 1; i < n; i++) { int t = v[i], j = i - 1; while (j >= 0 && v[j] > t) { v[j + 1] = v[j]; j--; } v[j + 1] = t; } }

static void valid_c(ll *P) {
  int i, g;
  c_validlab++;
  int stabc = 0;
  if (!lab) {
    /* orderly: S canonical; c canonical under Stab(S) acting on row positions */
    for (int q = 0; q < nstab; q++) { g = stabl[q]; int cp[MAXN];
      for (i = 0; i < N; i++) cp[posmask[gmap[g][rows[sel[i]]]]] = cc[i];
      int cmp = 0; for (i = 0; i < N; i++) if (cp[i] != cc[i]) { cmp = cp[i] < cc[i] ? -1 : 1; break; }
      if (cmp < 0) return; if (cmp == 0) stabc++; }
  } else {
    int codes[MAXN], im[MAXN];
    for (i = 0; i < N; i++) codes[i] = (rows[sel[i]] << 3) | cc[i];
    sort7(codes, N);
    for (g = 0; g < ngrp; g++) { for (i = 0; i < N; i++) im[i] = (gmap[g][rows[sel[i]]] << 3) | cc[i];
      sort7(im, N); if (lexless_codes(im, codes, N)) return; if (memcmp(im, codes, sizeof(int) * N) == 0) stabc++; }
  }
  if (ngrp % stabc) { fprintf(stderr, "stabiliser does not divide group\n"); exit(4); }
  c_inst++; c_orbsum += ngrp / stabc;
  test_instance(P, stabc);
}

static void cloop(int k, ll *P) {
  int e;
  for (e = 0; e < N; e++) if (P[e] + smax[k][e] <= 0 || P[e] + smin[k][e] >= QD) return;
  if (k == N) {
    c_leaves++;
    for (e = 0; e < N; e++) if (P[e] <= 0 || P[e] >= QD) return;
    for (e = 0; e < N; e++) for (int f = 0; f < N; f++) if (blk[e] == blk[f] && pos[f] == pos[e] + 1 && !(P[e] < P[f])) return;
    valid_c(P);
    return;
  }
  ll Q[MAXN];
  for (int c = 1; c <= rsz[sel[k]] - 1; c++) { ll dv = thq * c - thp; cc[k] = c;
    for (e = 0; e < N; e++) Q[e] = P[e] + Am[e][k] * dv;
    cloop(k + 1, Q); }
}

static void leaf(void) {
  ll M[MAXN][MAXN]; int i, j, e, k;
  for (i = 0; i < N; i++) for (j = 0; j < N; j++) M[i][j] = (rows[sel[i]] >> j) & 1;
  if (!adjpair(M, N, Am, &Dd)) { fprintf(stderr, "independent rows but singular\n"); exit(5); }
  c_rowsets++;
  QD = thq * Dd;
  for (i = 0; i < N; i++) posmask[rows[sel[i]]] = i;
  nstab = 0;
  if (!lab) for (int g = 0; g < ngrp; g++) if (img[N][g] == Sb[N]) stabl[nstab++] = g;
  for (e = 0; e < N; e++) smin[N][e] = smax[N][e] = 0;
  for (k = N - 1; k >= 0; k--) { ll dlo = thq - thp, dhi = thq * (rsz[sel[k]] - 1) - thp;
    for (e = 0; e < N; e++) { ll a = Am[e][k] * dlo, b2 = Am[e][k] * dhi;
      smin[k][e] = smin[k + 1][e] + (a < b2 ? a : b2); smax[k][e] = smax[k + 1][e] + (a < b2 ? b2 : a); } }
  ll P[MAXN] = {0};
  cloop(0, P);
}

static ll bas[MAXN][MAXN]; static int piv[MAXN];
static ll mpow(ll a, ll e) { ll r = 1; a %= PR; if (a < 0) a += PR; while (e) { if (e & 1) r = r * a % PR; a = a * a % PR; e >>= 1; } return r; }
static int addrow(int depth, int r) {
  ll v[MAXN]; int j, i;
  for (j = 0; j < N; j++) v[j] = (rows[r] >> j) & 1;
  for (i = 0; i < depth; i++) { ll f = v[piv[i]]; if (f) for (j = 0; j < N; j++) { v[j] = (v[j] - f * bas[i][j]) % PR; if (v[j] < 0) v[j] += PR; } }
  int p = -1; for (j = 0; j < N; j++) if (v[j]) { p = j; break; }
  if (p < 0) return 0;
  ll inv = mpow(v[p], PR - 2);
  for (j = 0; j < N; j++) bas[depth][j] = v[j] * inv % PR;
  piv[depth] = p; return 1;
}
/* canonical test of prefix of length d+1 (adding mask index r); fills img[d+1] */
static int canon_ext(int d, int r) {
  int mk = rows[r]; u128 S1 = Sb[d] | bit(mk);
  for (int g = 0; g < ngrp; g++) { u128 im = img[d][g] | bit(gmap[g][mk]); img[d + 1][g] = im;
    if (im != S1) { u128 D = im ^ S1; u128 low = D & (~D + 1); if (low & im) return 0; } }
  Sb[d + 1] = S1; return 1;
}

static int SPLITD = 2;
static void comb(int depth, int start) {
  if (depth == N) { leaf(); return; }
  for (int r = start; r <= nrows - (N - depth); r++) {
    sel[depth] = r;
    if (!addrow(depth, r)) continue;
    if (!lab) { if (!canon_ext(depth, r)) continue; }
    c_nodes++;
    if (depth + 1 == SPLITD) { splitcnt++; if ((splitcnt - 1) % W != WID) continue; }
    if (depth + 1 == SPLITD && countonly) continue;
    comb(depth + 1, r + 1);
    if (depth + 1 == SPLITD) { splitdone++; if (splitdone % 25 == 0) { fprintf(fo, "PROG split_nodes_done %lld of_seen %lld instance_orbits %lld pass %lld fail %lld undecided %lld\n", splitdone, splitcnt, c_inst, c_pass, c_fail, c_undec); fflush(fo); } }
  }
}

static int perm[MAXN], used[MAXN];
static void genperm(int k) {
  if (k == N) {
    for (int e = 0; e < N; e++) for (int f = 0; f < N; f++) if ((blk[e] == blk[f]) != (blk[perm[e]] == blk[perm[f]])) return;
    for (int e = 0; e < N; e++) if (pos[perm[e]] != pos[e]) return;
    for (int e = 0; e < N; e++) if (bsize[blk[perm[e]]] != bsize[blk[e]]) return;
    memcpy(grp[ngrp], perm, sizeof(perm)); ngrp++; return;
  }
  for (int v = 0; v < N; v++) if (!used[v]) { used[v] = 1; perm[k] = v; genperm(k + 1); used[v] = 0; }
}

static void setup(const char *sizes) {
  char buf[64]; strncpy(buf, sizes, 63); buf[63] = 0;
  char *t = strtok(buf, ","); N = 0; nb = 0;
  while (t) { int s = atoi(t); bsize[nb] = s; for (int m = 0; m < s; m++) { blk[N] = nb; pos[N] = m; N++; } nb++; t = strtok(NULL, ","); }
  nrows = 0; ncuts = 0; ntops = 0;
  for (int m = 0; m < (1 << N); m++) {
    int pc = __builtin_popcount(m), okb = 1, seen = 0;
    for (int e = 0; e < N; e++) if ((m >> e) & 1) { if ((seen >> blk[e]) & 1) okb = 0; seen |= 1 << blk[e]; }
    if (okb && pc >= 2) { rows[nrows] = m; rsz[nrows] = pc; nrows++; cuts[ncuts++] = m; }
    /* top-segment: if e in L and f is the next item above e in its block, then f in L */
    int top = 1; for (int e = 0; e < N; e++) for (int f = 0; f < N; f++) if (blk[e] == blk[f] && pos[f] == pos[e] + 1 && ((m >> e) & 1) && !((m >> f) & 1)) top = 0;
    if (top) tops[ntops++] = m;
  }
  ngrp = 0; genperm(0);
  for (int g = 0; g < ngrp; g++) for (int m = 0; m < (1 << N); m++) { int im = 0; for (int e = 0; e < N; e++) if ((m >> e) & 1) im |= 1 << grp[g][e]; gmap[g][m] = im; }
  for (int g = 0; g < ngrp; g++) img[0][g] = 0; Sb[0] = 0;
}

int main(int argc, char **argv) {
  if (argc >= 2 && strcmp(argv[1], "single") == 0) {
    thp = atoll(argv[2]); thq = atoll(argv[3]); int n = atoi(argv[4]); NX = atoi(argv[5]);
    char sz[64] = ""; for (int i = 0; i < n; i++) strcat(sz, i ? ",1" : "1");
    setup(sz); fo = stdout; fc = stdout; certsample = 1;
    for (int i = 0; i < N; i++) { int mk = atoi(argv[6 + i]); int r = -1; for (int q = 0; q < nrows; q++) if (rows[q] == mk) r = q; if (r < 0) { printf("bad row\n"); return 1; } sel[i] = r; cc[i] = atoi(argv[6 + N + i]); }
    ll M[MAXN][MAXN]; for (int i = 0; i < N; i++) for (int j = 0; j < N; j++) M[i][j] = (rows[sel[i]] >> j) & 1;
    if (!adjpair(M, N, Am, &Dd)) { printf("singular\n"); return 1; }
    QD = thq * Dd; ll P[MAXN];
    for (int e = 0; e < N; e++) { P[e] = 0; for (int k = 0; k < N; k++) P[e] += Am[e][k] * (thq * cc[k] - thp); }
    printf("theta=%lld/%lld QD=%lld x_num=", thp, thq, QD); for (int e = 0; e < N; e++) printf(" %lld", P[e]); printf("\n");
    for (int e = 0; e < N; e++) if (P[e] <= 0 || P[e] >= QD) printf("note: x outside (0,1) at %d\n", e);
    test_instance(P, 1);
    printf("pass %lld fail %lld undecided %lld\n", c_pass, c_fail, c_undec);
    return 0;
  }
  if (argc < 10) { fprintf(stderr, "usage\n"); return 1; }
  setup(argv[1]);
  thp = atoll(argv[2]); thq = atoll(argv[3]); NX = atoi(argv[4]); lab = (strcmp(argv[5], "lab") == 0);
  fo = fopen(argv[6], "w"); if (!fo) return 2;
  fc = strcmp(argv[7], "-") ? fopen(argv[7], "w") : NULL;
  W = atoi(argv[8]); WID = atoi(argv[9]); if (argc > 10) certsample = atoll(argv[10]); if (argc > 11) SPLITD = atoi(argv[11]);
  fprintf(fo, "# fp7 structure %s N=%d theta=%lld/%lld NX=%d mode=%s rows=%d tops=%d group=%d worker=%d/%d certsample=%lld\n",
          argv[1], N, thp, thq, NX, lab ? "lab" : "ord", nrows, ntops, ngrp, WID, W, certsample);
  { /* pre-pass: number of canonical independent prefixes of length SPLITD (for progress lines only) */
    ll sn = c_nodes; countonly = 1; comb(0, 0); fprintf(fo, "# split_nodes_total %lld (prefix length %d)\n", splitcnt, SPLITD);
    countonly = 0; splitcnt = 0; c_nodes = sn; }
  fflush(fo);
  comb(0, 0);
  fprintf(fo, "DONE structure %s theta=%lld/%lld NX=%d mode=%s worker=%d/%d nodes %lld nonsingular_rowsets %lld c_leaves %lld valid_seen %lld instance_orbits %lld labelled_orbit_sum %lld pass %lld fail %lld undecided %lld pass_allatonce %lld extra_tests %lld extra_fail %lld no_eligible %lld lp_calls %lld adj_fallback %lld\n",
          argv[1], thp, thq, NX, lab ? "lab" : "ord", WID, W, c_nodes, c_rowsets, c_leaves, c_validlab, c_inst, c_orbsum, c_pass, c_fail, c_undec, c_passall, c_xtests, c_xfail, c_noelig, c_lp, c_fallback);
  fclose(fo); if (fc) fclose(fc);
  return 0;
}
