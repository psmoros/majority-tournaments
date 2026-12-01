/* cert5w2.c = cert5w.c + stage B2 (MODE&4: row generation inside the pool, seeded with the first 32 admissible pool
 * pieces = latest support first; up to 4 rounds adding the ADD most violated admissible pool pieces).
 * cert5w.c (lens k4-speed, run 2026-11-30-1805). Derived from attempts/k4-census/code/cert5r.c
 * (sha256 5ab63cbfcb50cfb3b3aed44d24d11705c66c31b6f3234e8e414fcb59e5fff187; DFS, simplex and rounding copied).
 * Same tail-lemma certificate and same output line format as cert5r (verify_k4.py reads it). Adds:
 *  A. (MODE&1) reuse of the previous orbit's certificate: if all its support pieces are admissible for the new
 *     type, keep its weights, start from its base u (rounded LP duals) and lift u greedily (coordinate by
 *     coordinate, raise u of the top point by the largest deficit) until every tail inequality holds; accept if
 *     sum u <= C.  No LP.
 *  B. (MODE&2) LP restricted to the still-admissible pieces of a small pool (supports of recent certificates);
 *     accept if the restricted value z_S <= C - 0.003 (z_S >= LPval, its duals are a valid certificate).
 *  C. cert5r's path: all minimal pieces by DFS, row generation seeded with the stage-B rows (or the K0 pieces
 *     of smallest sum), early stop; fallback: LP over all minimal pieces.
 *  Every emitted certificate line is re-checked by check_line() below, which parses the TEXT of the line and
 *  checks it in exact integer arithmetic with its own permutation table (independent of the code above):
 *  no source, pieces in {0..5}^7 admissible, weights >= 0 summing to den, all u with denominator den,
 *  G_i(h) <= U_i(h) for all i,h, sum u <= 99/100. A failing line counts in checkfail (must be 0).
 *  The SHA-256 (CommonCrypto) of the stream of certificate lines is printed, so certificates need not be stored.
 *  Deterministic: the pool starts empty at the start of the input; build with -ffp-contract=off (no FMA
 *  contraction, no fast-math), so the same REPS file gives the same certificate stream and hash.
 * usage: cert5w REPS CNUM K0 ADD MODE POOLCAP [CERTOUT|-] [DEADLINE_EPOCH]
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <time.h>
#include <CommonCrypto/CommonDigest.h>
#define D 7
#define T 5
#define KK 4
#define MAXP 4096
#define NC 36
static int ARR[120][5], RK[120][5];
static int rk[T][D], sord[D][T];
static int PC[MAXP][D], NPC;
static int R[D], COV[T], NEEDT[T];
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
        if (ok) { R[i] = r; dfs(i + 1); }
        for (int q = 0; q < r; q++) COV[sord[i][q]]--;
        if (r > 0) NEEDT[sord[i][r - 1]]--;
    }
}
static double A[MAXP + T][NC], beta[MAXP + T], gam[NC];
static int basic[MAXP + T], nonb[NC];
static int simplex(int m, double *zval) {
    for (int it = 0; it < 5000; it++) {
        int e = -1; double best = 1e-11;
        for (int c = 0; c < NC; c++) if (gam[c] > best) { best = gam[c]; e = c; }
        if (e < 0) return it;
        int l = -1; double rat = 1e300;
        for (int k = 0; k < m; k++) if (A[k][e] > 1e-11) { double q = beta[k] / A[k][e]; if (q < rat - 1e-15) { rat = q; l = k; } }
        if (l < 0) return -1;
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
/* ---------------- working set of pieces (vectors, not indices) ---------------- */
static int WS[MAXP][D], NWS;
static int stampv[279936], curstamp = 0;
static inline int code7(const int *r) { int c = 0; for (int i = D - 1; i >= 0; i--) c = c * 6 + r[i]; return c; }
static int ws_add(const int *r) { int c = code7(r); if (stampv[c] == curstamp) return 0; stampv[c] = curstamp; memcpy(WS[NWS++], r, sizeof(int) * D); return 1; }
static int admissible(const int *r) {
    for (int j = 0; j < T; j++) { int cv = 0; for (int i = 0; i < D; i++) cv += rk[j][i] < r[i]; if (cv < KK) return 0; }
    return 1;
}
static int build_solve(int ns, double *z) {
    int m = ns + T;
    for (int a = 0; a < ns; a++) {
        A[a][0] = 1.0;
        for (int i = 0; i < D; i++) for (int q = 0; q < T; q++) A[a][1 + i * T + q] = (q < WS[a][i]) ? -1.0 : 0.0;
        unsigned cc = (unsigned)code7(WS[a]);
        beta[a] = 1e-9 * (1.0 + (double)((cc * 2654435761u) % 1000) / 1000.0);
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
static const long long L = 1000000;
/* greedy lift: coordinate by coordinate, raise u of the top point of coordinate i by the largest deficit */
static void lift(long long G[D][T + 1], long long *u) {
    for (int i = 0; i < D; i++) {
        long long def = 0;
        for (int h = 1; h <= T; h++) {
            long long U = 0; for (int j = 0; j < T; j++) if (rk[j][i] >= h - 1) U += u[j];
            if (G[i][h] - U > def) def = G[i][h] - U;
        }
        if (def > 0) u[sord[i][T - 1]] += def;
    }
}
/* current certificate */
static int CP[MAXP][D], NCP; static long long CW[MAXP], CU[T], CUB[T];
/* previous certificate (stage A) and pool (stage B) */
static int PP[MAXP][D], NPP; static long long PW[MAXP], PUB[T]; static int have_prev = 0;
#define MAXPOOL 512
static int POOL[MAXPOOL][D], NPOOL = 0, POOLCAP = 48;
/* round the LP duals of the working set into an exact certificate; returns bound or -1 */
static long long round_cert(int ns) {
    static double y[MAXP + T];
    int m = ns + T;
    for (int k = 0; k < m; k++) y[k] = 0.0;
    for (int c = 0; c < NC; c++) if (nonb[c] >= NC) y[nonb[c] - NC] = -gam[c] > 0 ? -gam[c] : 0.0;
    static long long w[MAXP]; long long sw = 0; int kmax = -1;
    for (int a = 0; a < ns; a++) { w[a] = llround(y[a] * L); if (w[a] < 0) w[a] = 0; sw += w[a]; if (kmax < 0 || w[a] > w[kmax]) kmax = a; }
    if (kmax < 0 || w[kmax] + (L - sw) < 0) return -1;
    w[kmax] += L - sw;
    NCP = 0;
    for (int a = 0; a < ns; a++) if (w[a]) { memcpy(CP[NCP], WS[a], sizeof(int) * D); CW[NCP] = w[a]; NCP++; }
    for (int j = 0; j < T; j++) { CUB[j] = llround(y[ns + j] * L); CU[j] = CUB[j]; }
    long long G[D][T + 1]; memset(G, 0, sizeof G);
    for (int a = 0; a < NCP; a++) for (int i = 0; i < D; i++) for (int h = 1; h <= CP[a][i]; h++) G[i][h] += CW[a];
    lift(G, CU);
    long long b = 0; for (int j = 0; j < T; j++) b += CU[j];
    return b;
}
/* ---------------- independent exact check of one certificate line (parses the text) ---------------- */
static int P2[120][5];
static void perms_lex(void) { /* lexicographic order by next_permutation, independent of unrank() */
    int p[5] = {0, 1, 2, 3, 4};
    for (int n = 0; n < 120; n++) {
        memcpy(P2[n], p, sizeof p);
        int i = 3; while (i >= 0 && p[i] > p[i + 1]) i--;
        if (i < 0) break;
        int j = 4; while (p[j] < p[i]) j--;
        int t = p[i]; p[i] = p[j]; p[j] = t;
        for (int a = i + 1, b = 4; a < b; a++, b--) { t = p[a]; p[a] = p[b]; p[b] = t; }
    }
}
static long long rdnum(const char **s) {
    while (**s == ' ') (*s)++;
    int neg = 0; if (**s == '-') { neg = 1; (*s)++; }
    if (**s < '0' || **s > '9') return -999999999999LL;
    long long v = 0; while (**s >= '0' && **s <= '9') { v = v * 10 + (**s - '0'); (*s)++; }
    return neg ? -v : v;
}
static int expect(const char **s, char ch) { while (**s == ' ') (*s)++; if (**s != ch) return 0; (*s)++; return 1; }
static int check_line(const char *s) {
    int idx[D], rr[T][D];
    for (int i = 0; i < D; i++) { long long v = rdnum(&s); if (v < 0 || v > 119) return 0; idx[i] = (int)v; }
    if (!expect(&s, '|')) return 0;
    long long size = rdnum(&s); if (size <= 0) return 0;
    if (!expect(&s, '|')) return 0;
    long long den = rdnum(&s); if (den <= 0) return 0;
    if (!expect(&s, '|')) return 0;
    long long un[T], bsum = 0;
    for (int j = 0; j < T; j++) { un[j] = rdnum(&s); if (un[j] == -999999999999LL) return 0; if (!expect(&s, '/')) return 0; if (rdnum(&s) != den) return 0; bsum += un[j]; }
    if (!expect(&s, '|')) return 0;
    for (int i = 0; i < D; i++) for (int q = 0; q < T; q++) rr[P2[idx[i]][q]][i] = q;
    for (int a = 0; a < T; a++) { int src = 1; for (int b = 0; b < T; b++) if (b != a) { int ab = 0; for (int i = 0; i < D; i++) ab += rr[a][i] > rr[b][i]; if (ab < KK) src = 0; } if (src) return 0; }
    long long G[D][T + 1]; memset(G, 0, sizeof G); long long wsum = 0; int np = 0;
    while (*s == ' ') s++;
    while (*s && *s != '\n') {
        int r[D];
        for (int i = 0; i < D; i++) { if (*s < '0' || *s > '5') return 0; r[i] = *s - '0'; s++; }
        if (*s != ':') return 0; s++;
        long long w = rdnum(&s); if (w < 0) return 0;
        for (int j = 0; j < T; j++) { int cv = 0; for (int i = 0; i < D; i++) cv += rr[j][i] < r[i]; if (cv < KK) return 0; }
        for (int i = 0; i < D; i++) for (int h = 1; h <= r[i]; h++) G[i][h] += w;
        wsum += w; np++;
        if (*s == ';') s++; else if (*s && *s != '\n') return 0;
    }
    if (np == 0 || wsum != den) return 0;
    for (int i = 0; i < D; i++) for (int h = 1; h <= T; h++) { long long U = 0; for (int j = 0; j < T; j++) if (rr[j][i] >= h - 1) U += un[j]; if (G[i][h] > U) return 0; }
    if (bsum * 100 > 99 * den) return 0;
    return 1;
}
static char *fmt_ll(char *p, long long v) { char b[24]; int n = 0; if (v < 0) { *p++ = '-'; v = -v; } do { b[n++] = '0' + v % 10; v /= 10; } while (v); while (n) *p++ = b[--n]; return p; }
int main(int argc, char **argv) {
    if (argc < 7) { fprintf(stderr, "usage: cert5w REPS CNUM K0 ADD MODE POOLCAP [CERTOUT|-] [DEADLINE_EPOCH]\n"); return 1; }
    FILE *in = strcmp(argv[1], "-") ? fopen(argv[1], "r") : stdin; long long CN = atoll(argv[2]);
    if (!in) { fprintf(stderr, "cannot open %s\n", argv[1]); return 1; }
    int K0 = atoi(argv[3]), ADD = atoi(argv[4]), MODE = atoi(argv[5]); POOLCAP = atoi(argv[6]); if (POOLCAP > MAXPOOL) POOLCAP = MAXPOOL;
    FILE *co = (argc > 7 && strcmp(argv[7], "-")) ? fopen(argv[7], "w") : NULL;
    long long deadline = argc > 8 ? atoll(argv[8]) : 0;
    double ZSTOP = (double)CN / L - 0.003;
    unrank(); perms_lex();
    CC_SHA256_CTX sha; CC_SHA256_Init(&sha);
    long long n = 0, ncert = 0, nnot = 0, nunres = 0, maxb = 0, checkfail = 0, labsum = 0, stA = 0, stB = 0, stC = 0, stF = 0, piv_tot = 0, dfs_n = 0;
    int idx[7]; long long size; char line[65536];
    clock_t t0 = clock(); int incomplete = 0;
    while (fscanf(in, "%d %d %d %d %d %d %d %lld", &idx[0], &idx[1], &idx[2], &idx[3], &idx[4], &idx[5], &idx[6], &size) == 8) {
        if (deadline && (n & 1023) == 0 && time(NULL) >= deadline) { incomplete = 1; break; }
        n++; labsum += size;
        for (int i = 0; i < D; i++) for (int q = 0; q < T; q++) { sord[i][q] = ARR[idx[i]][q]; rk[ARR[idx[i]][q]][i] = q; }
        long long bnd = -1; int stage = 0;
        /* ---- stage A ---- */
        if ((MODE & 1) && have_prev) {
            int ok = 1; for (int a = 0; a < NPP && ok; a++) ok = admissible(PP[a]);
            if (ok) {
                long long G[D][T + 1]; memset(G, 0, sizeof G);
                for (int a = 0; a < NPP; a++) for (int i = 0; i < D; i++) for (int h = 1; h <= PP[a][i]; h++) G[i][h] += PW[a];
                long long u[T]; memcpy(u, PUB, sizeof u); lift(G, u);
                long long b = 0; for (int j = 0; j < T; j++) b += u[j];
                if (b <= CN) {
                    NCP = NPP; for (int a = 0; a < NPP; a++) { memcpy(CP[a], PP[a], sizeof(int) * D); CW[a] = PW[a]; }
                    memcpy(CU, u, sizeof u); memcpy(CUB, PUB, sizeof u); bnd = b; stage = 1;
                }
            }
        }
        if (!stage) {
            double z = 0; int solved = 0, okz = 0;
            curstamp++; NWS = 0;
            if (MODE & 2) for (int a = 0; a < NPOOL; a++) if (admissible(POOL[a])) ws_add(POOL[a]);
            if (MODE & 4) {
                static int adm[MAXPOOL]; int nadm = 0;
                for (int a = 0; a < NPOOL; a++) if (admissible(POOL[a])) adm[nadm++] = a;
                for (int t = 0; t < nadm && NWS < 32; t++) ws_add(POOL[adm[t]]);
                if (NWS >= 8) for (int rb = 0; rb < 4; rb++) {
                    int it = build_solve(NWS, &z); if (it < 0) { solved = 0; break; }
                    solved = 1; piv_tot += it;
                    if (z <= ZSTOP) { okz = 1; break; }
                    double d[NC]; for (int c = 0; c < NC; c++) d[c] = 0.0;
                    for (int k = 0; k < NWS + T; k++) if (basic[k] < NC) d[basic[k]] = beta[k];
                    static double cst2[MAXPOOL]; static int cnd[MAXPOOL]; int nv = 0;
                    for (int t = 0; t < nadm; t++) { int *r = POOL[adm[t]]; if (stampv[code7(r)] == curstamp) continue;
                        double cs = 0; for (int i = 0; i < D; i++) for (int q = 0; q < r[i]; q++) cs += d[1 + i * T + q];
                        if (cs < z - 1e-9) { cst2[nv] = cs; cnd[nv++] = adm[t]; } }
                    if (nv == 0) break;
                    for (int a = 0; a < ADD && nv > 0; a++) { int bi = 0; for (int b = 1; b < nv; b++) if (cst2[b] < cst2[bi]) bi = b;
                        ws_add(POOL[cnd[bi]]); cst2[bi] = cst2[nv - 1]; cnd[bi] = cnd[nv - 1]; nv--; }
                }
            }
            else if ((MODE & 2) && NWS >= 8) {
                int it = build_solve(NWS, &z);
                if (it >= 0) { solved = 1; piv_tot += it; if (z <= ZSTOP) okz = 1; }
            }
            if (okz) { bnd = round_cert(NWS); if (bnd >= 0 && bnd <= CN) stage = 2; else { solved = 0; curstamp++; NWS = 0; } }
            if (!stage) {
                /* ---- stage C ---- */
                NPC = 0; memset(COV, 0, sizeof COV); memset(NEEDT, 0, sizeof NEEDT); dfs(0); dfs_n++;
                if (NPC > MAXP) { fprintf(stderr, "too many pieces\n"); return 1; }
                if (!solved) {
                    for (int sm = 0; sm <= 35 && NWS < K0; sm++) for (int k = 0; k < NPC && NWS < K0; k++) { int ss = 0; for (int i = 0; i < D; i++) ss += PC[k][i]; if (ss == sm) ws_add(PC[k]); }
                }
                int rounds = 0, ok = 0; static double costk[MAXP]; static int cand[MAXP];
                while (1) {
                    rounds++;
                    if (!solved) { int it = build_solve(NWS, &z); if (it < 0) break; piv_tot += it; }
                    solved = 0;
                    if (z <= ZSTOP) { ok = 1; break; }
                    double d[NC]; for (int c = 0; c < NC; c++) d[c] = 0.0;
                    for (int k = 0; k < NWS + T; k++) if (basic[k] < NC) d[basic[k]] = beta[k];
                    int nv = 0;
                    for (int k = 0; k < NPC; k++) if (stampv[code7(PC[k])] != curstamp) {
                        double cst = 0; for (int i = 0; i < D; i++) for (int q = 0; q < PC[k][i]; q++) cst += d[1 + i * T + q];
                        costk[k] = cst; if (cst < z - 1e-9) cand[nv++] = k;
                    }
                    if (nv == 0) { ok = 1; break; }
                    if (rounds > 40 || NWS + ADD >= MAXP) break;
                    for (int a = 0; a < ADD && nv > 0; a++) {
                        int bi = 0; for (int b = 1; b < nv; b++) if (costk[cand[b]] < costk[cand[bi]]) bi = b;
                        ws_add(PC[cand[bi]]); cand[bi] = cand[--nv];
                    }
                }
                if (!ok) { /* fallback: all minimal pieces */
                    curstamp++; NWS = 0; for (int k = 0; k < NPC; k++) ws_add(PC[k]);
                    int it = build_solve(NWS, &z); if (it >= 0) { ok = 1; piv_tot += it; stF++; }
                }
                if (ok) { bnd = round_cert(NWS); stage = 3; }
                if (ok && (bnd < 0 || bnd > CN) && NWS < NPC) { /* early-stop rounding too coarse: full LP */
                    curstamp++; NWS = 0; for (int k = 0; k < NPC; k++) ws_add(PC[k]);
                    int it = build_solve(NWS, &z); if (it >= 0) { piv_tot += it; stF++; bnd = round_cert(NWS); }
                }
            }
        }
        if (stage == 0 || bnd < 0) { nunres++; have_prev = 0; continue; }
        if (stage == 1) stA++; else if (stage == 2) stB++; else stC++;
        /* emit + hash + independent check */
        char *p = line;
        for (int i = 0; i < 7; i++) { p = fmt_ll(p, idx[i]); *p++ = ' '; }
        *p++ = '|'; *p++ = ' '; p = fmt_ll(p, size); *p++ = ' '; *p++ = '|'; *p++ = ' '; p = fmt_ll(p, L); *p++ = ' '; *p++ = '|';
        for (int j = 0; j < T; j++) { *p++ = ' '; p = fmt_ll(p, CU[j]); *p++ = '/'; p = fmt_ll(p, L); }
        *p++ = ' '; *p++ = '|';
        for (int a = 0; a < NCP; a++) { *p++ = a ? ';' : ' '; for (int i = 0; i < D; i++) *p++ = '0' + CP[a][i]; *p++ = ':'; p = fmt_ll(p, CW[a]); }
        *p++ = '\n'; *p = 0;
        CC_SHA256_Update(&sha, line, (CC_LONG)(p - line));
        if (co) fputs(line, co);
        int chk = check_line(line);
        if (!chk) checkfail++;
        if (bnd > maxb) maxb = bnd;
        if (bnd <= CN && chk) ncert++; else nnot++;
        /* update previous certificate and pool */
        NPP = NCP; for (int a = 0; a < NCP; a++) { memcpy(PP[a], CP[a], sizeof(int) * D); PW[a] = CW[a]; }
        memcpy(PUB, CUB, sizeof PUB); have_prev = 1;
        if (stage != 1) {
            static int NP2[MAXPOOL][D]; int nn = 0; curstamp++;
            for (int a = 0; a < NCP && nn < POOLCAP; a++) { int c = code7(CP[a]); if (stampv[c] != curstamp) { stampv[c] = curstamp; memcpy(NP2[nn++], CP[a], sizeof(int) * D); } }
            for (int a = 0; a < NPOOL && nn < POOLCAP; a++) { int c = code7(POOL[a]); if (stampv[c] != curstamp) { stampv[c] = curstamp; memcpy(NP2[nn++], POOL[a], sizeof(int) * D); } }
            memcpy(POOL, NP2, sizeof(int) * D * nn); NPOOL = nn;
        }
    }
    unsigned char dg[32]; CC_SHA256_Final(dg, &sha); char hex[65]; for (int i = 0; i < 32; i++) sprintf(hex + 2 * i, "%02x", dg[i]);
    double secs = (double)(clock() - t0) / CLOCKS_PER_SEC;
    printf("%s n=%lld labelled=%lld certified(<=%lld/1e6)=%lld not=%lld unresolved=%lld checkfail=%lld max_exact_bound=%lld/1000000 stageA=%lld stageB=%lld stageC=%lld fallback=%lld dfs=%lld mean_pivots=%.1f cpu=%.2fs per_orbit=%.4fms sha256=%s\n",
           incomplete ? "INCOMPLETE" : "COMPLETE", n, labsum, CN, ncert, nnot, nunres, checkfail, maxb, stA, stB, stC, stF, dfs_n, (double)piv_tot / (n ? n : 1), secs, 1e3 * secs / (n ? n : 1), hex);
    if (co) fclose(co);
    return incomplete ? 3 : 0;
}
