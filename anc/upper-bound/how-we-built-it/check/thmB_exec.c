/* thmB_exec.c -- lens binom-reprove (run 2026-11-30-2246, sibling folder 2026-11-30-2354).
 * Executes the proof of Theorem B in PROOF.md as an algorithm on every small ABMT and
 * asserts every step. Written from scratch in this lens (no code of other lenses read or reused).
 *
 * Theorem B: every (t,m)-ABMT (A,B) has C in A, |C| <= C(m,t), C -> B, or D in B, |D| <= C(m,t-1), D -> A.
 * Proof steps executed: Step 0 (empty sides), Step 1 (t=1), Step 2 (t=m), Step 3 (scheme in L_1 with
 * a = C(m-1,t), b = C(m-1,t-2), maxima delta_A, delta_B computed exactly by brute force over all subsets),
 * Lemma M (maximality: the excluded inner alternative has NO witness, checked by brute force, and the index
 * identity that makes such a witness feasible for delta+1), Step 4 (Case I / Case II, exhaustiveness asserted;
 * when both hold BOTH branches are executed and checked), Steps 5/6 (inner ABMT edge identity, recursive call,
 * returned side, size, cover identity, final domination against the edges).
 *
 * usage: thmB_exec t m nmax [ordered] [NEG_A NEG_B]
 *   enumerates n = 1..nmax, L_1 = identity, L_2..L_m all multisets (or all ordered tuples if ordered=1) of
 *   permutations, every split of V into (A,B) (all 2^n masks, empty sides included).
 *   NEG_A/NEG_B: subtract from the scheme parameters a/b at every level (negative control; must fail).
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <setjmp.h>
#include <time.h>

#define MAXN 6
#define MAXM 6
static int NEG_A = 0, NEG_B = 0;
static jmp_buf jb;
static const char *failwhy;
static long long c_caseI_only = 0, c_caseII_only = 0, c_both = 0, c_t1 = 0, c_tm = 0, c_empty = 0;
static long long c_excl_checked = 0; /* candidate witnesses of the excluded alternative examined */
static long long c_vA = 0, c_vB = 0, c_eq = 0; /* Fidler-case bookkeeping at the top level of the step */
static long long BIN[20][20];

#define ASSERT(c, why) do { if (!(c)) { failwhy = (why); longjmp(jb, 1); } } while (0)

static int pc(unsigned x) { return __builtin_popcount(x); }

/* out[x] = mask of vertices y with edge (x,y) in the (t,m)-ABMT (A, V\A) on lists L[0..m-1] */
static void edges(int t, int m, const int *const *L, unsigned V, unsigned A, unsigned *out) {
    unsigned B = V & ~A;
    for (int x = 0; x < MAXN; x++) out[x] = 0;
    for (int a = 0; a < MAXN; a++) if (A >> a & 1)
        for (int b = 0; b < MAXN; b++) if (B >> b & 1) {
            int c = 0;
            for (int i = 0; i < m; i++) if (L[i][a] < L[i][b]) c++;
            if (c >= t) out[a] |= 1u << b; else out[b] |= 1u << a;
        }
}
static int dom(unsigned S, unsigned target, const unsigned *out) {
    unsigned u = 0;
    for (int x = 0; x < MAXN; x++) if (S >> x & 1) u |= out[x];
    return (target & ~u) == 0;
}
/* feasibility of index d for side X (dominating side), other side Y, parameter p; witness in *w */
static int feas(int d, int p, unsigned X, unsigned Y, const int *idx, const unsigned *out, unsigned *w) {
    unsigned cand = 0, target = 0;
    for (int x = 0; x < MAXN; x++) {
        if ((X >> x & 1) && idx[x] >= d) cand |= 1u << x;
        if ((Y >> x & 1) && idx[x] < d) target |= 1u << x;
    }
    if (p < 0) return 0;
    unsigned s = cand;
    for (;;) { /* all submasks of cand, including 0 */
        if (pc(s) <= p && dom(s, target, out)) { if (w) *w = s; return 1; }
        if (s == 0) break;
        s = (s - 1) & cand;
    }
    return 0;
}

/* returns side 0 (subset of A = first side dominating B) or 1 (subset of B dominating A); *res = the set */
static int solve(int t, int m, const int *const *L, unsigned V, unsigned A, unsigned *res, int top) {
    unsigned B = V & ~A;
    unsigned out[MAXN];
    if (B == 0) { c_empty++; *res = 0; return 0; }
    if (A == 0) { c_empty++; *res = 0; return 1; }
    edges(t, m, L, V, A, out);
    if (t == 1) { /* Step 1 */
        c_t1++;
        unsigned C = 0;
        for (int i = 0; i < m; i++) {
            int best = -1;
            for (int x = 0; x < MAXN; x++) if ((A >> x & 1) && (best < 0 || L[i][x] < L[i][best])) best = x;
            C |= 1u << best;
        }
        ASSERT(pc(C) <= BIN[m][1], "t=1 size");
        if (dom(C, B, out)) { *res = C; return 0; }
        int bb = -1;
        for (int y = 0; y < MAXN; y++) if ((B >> y & 1) && !dom(C, 1u << y, out)) { bb = y; break; }
        ASSERT(bb >= 0, "t=1 undominated b exists");
        for (int i = 0; i < m; i++) for (int x = 0; x < MAXN; x++) if (A >> x & 1) ASSERT(L[i][bb] < L[i][x], "t=1 b beats all A in all lists");
        ASSERT(dom(1u << bb, A, out), "t=1 {b}->A");
        *res = 1u << bb; return 1;
    }
    if (t == m) { /* Step 2, via Fact S: (m,m)-ABMT (A,B) = (1,m)-ABMT (B,A) */
        c_tm++;
        unsigned D = 0;
        for (int i = 0; i < m; i++) {
            int best = -1;
            for (int x = 0; x < MAXN; x++) if ((B >> x & 1) && (best < 0 || L[i][x] < L[i][best])) best = x;
            D |= 1u << best;
        }
        ASSERT(pc(D) <= BIN[m][m - 1], "t=m size");
        if (dom(D, A, out)) { *res = D; return 1; }
        int aa = -1;
        for (int y = 0; y < MAXN; y++) if ((A >> y & 1) && !dom(D, 1u << y, out)) { aa = y; break; }
        ASSERT(aa >= 0, "t=m undominated a exists");
        for (int i = 0; i < m; i++) for (int x = 0; x < MAXN; x++) if (B >> x & 1) ASSERT(L[i][aa] < L[i][x], "t=m a beats all B in all lists");
        ASSERT(dom(1u << aa, B, out), "t=m {a}->B");
        *res = 1u << aa; return 0;
    }
    /* Step 3: scheme in L_1 */
    int n = pc(V);
    int idx[MAXN];
    for (int x = 0; x < MAXN; x++) {
        idx[x] = 0;
        if (V >> x & 1) { idx[x] = 1; for (int y = 0; y < MAXN; y++) if ((V >> y & 1) && L[0][y] < L[0][x]) idx[x]++; }
    }
    int a = (int)BIN[m - 1][t] - NEG_A, b = (int)BIN[m - 1][t - 2] - NEG_B;
    int dA = 0, dB = 0; unsigned CA = 0, DB = 0;
    for (int d = n; d >= 1; d--) if (feas(d, a, A, B, idx, out, &CA)) { dA = d; break; }
    for (int d = n; d >= 1; d--) if (feas(d, b, B, A, idx, out, &DB)) { dB = d; break; }
    ASSERT(dA >= 1 && dB >= 1, "d=1 feasible");
    if (dA < n) ASSERT(!feas(dA + 1, a, A, B, idx, out, NULL), "dA maximal");
    if (dB < n) ASSERT(!feas(dB + 1, b, B, A, idx, out, NULL), "dB maximal");
    /* Step 4 */
    int caseI = 1, caseII = 1;
    for (int y = 0; y < MAXN; y++) {
        if ((B >> y & 1) && idx[y] <= dB && !(idx[y] < dA)) caseI = 0;
        if ((A >> y & 1) && idx[y] <= dA && !(idx[y] < dB)) caseII = 0;
    }
    ASSERT(caseI || caseII, "case split exhaustive");
    if (caseI && caseII) c_both++; else if (caseI) c_caseI_only++; else c_caseII_only++;
    if (top) { /* Fidler's labels, bookkeeping only */
        int v = -1; for (int x = 0; x < MAXN; x++) if ((V >> x & 1) && idx[x] == (dA >= dB ? dB : dA)) v = x;
        if (dA == dB) c_eq++; else if (A >> v & 1) c_vA++; else c_vB++;
    }
    unsigned resI = 0, resII = 0;
    if (caseI) { /* Step 5 */
        unsigned Ap = 0, Bp = 0, B1 = 0, Alow = 0;
        for (int x = 0; x < MAXN; x++) {
            if ((A >> x & 1) && idx[x] <= dB) Ap |= 1u << x;
            if ((A >> x & 1) && idx[x] < dB + 1) Alow |= 1u << x;
            if ((B >> x & 1) && idx[x] > dB) Bp |= 1u << x;
            if ((B >> x & 1) && idx[x] < dA) B1 |= 1u << x;
        }
        ASSERT(Alow == Ap, "I: A' = {y in A: idx < dB+1}");
        for (int u = 0; u < MAXN; u++) if (Ap >> u & 1) for (int w = 0; w < MAXN; w++) if (Bp >> w & 1) ASSERT(L[0][u] < L[0][w], "I: A' above B' in L1");
        unsigned out2[MAXN];
        edges(t - 1, m - 1, L + 1, Ap | Bp, Ap, out2);
        for (int u = 0; u < MAXN; u++) if (Ap >> u & 1) for (int w = 0; w < MAXN; w++) if (Bp >> w & 1) {
            ASSERT(((out2[u] >> w) & 1) == ((out[u] >> w) & 1), "I: edge identity u->w");
            ASSERT(((out2[w] >> u) & 1) == ((out[w] >> u) & 1), "I: edge identity w->u");
        }
        /* Lemma M_B: the excluded inner alternative (D in B', |D| <= C(m-1,t-2), D -> A') has no witness */
        int innerB = (int)BIN[m - 1][t - 2];
        unsigned s = Bp;
        for (;;) {
            if (pc(s) <= innerB) {
                c_excl_checked++;
                ASSERT(!dom(s, Ap, out), "I: maximality contradiction (excluded alternative has a witness)");
            }
            if (s == 0) break; s = (s - 1) & Bp;
        }
        unsigned S; int side = solve(t - 1, m - 1, L + 1, Ap | Bp, Ap, &S, 0);
        ASSERT(side == 0, "I: inner returned the excluded side");
        ASSERT((S & ~Ap) == 0, "I: A3 subset A'");
        ASSERT(pc(S) <= BIN[m - 1][t - 1], "I: |A3| bound");
        ASSERT(dom(S, Bp, out2) && dom(S, Bp, out), "I: A3 -> B'");
        ASSERT((CA & ~A) == 0 && pc(CA) <= a && dom(CA, B1, out), "I: C_A witness");
        ASSERT((B & ~(B1 | Bp)) == 0, "I: cover B = B1 u B'");
        resI = CA | S;
        ASSERT(dom(resI, B, out), "I: output dominates B");
        ASSERT(pc(resI) <= BIN[m][t], "I: output size <= C(m,t)");
    }
    if (caseII) { /* Step 6 (mirror) */
        unsigned App = 0, Bpp = 0, A2 = 0, Blow = 0;
        for (int x = 0; x < MAXN; x++) {
            if ((A >> x & 1) && idx[x] > dA) App |= 1u << x;
            if ((B >> x & 1) && idx[x] <= dA) Bpp |= 1u << x;
            if ((B >> x & 1) && idx[x] < dA + 1) Blow |= 1u << x;
            if ((A >> x & 1) && idx[x] < dB) A2 |= 1u << x;
        }
        ASSERT(Blow == Bpp, "II: B'' = {y in B: idx < dA+1}");
        for (int w = 0; w < MAXN; w++) if (Bpp >> w & 1) for (int u = 0; u < MAXN; u++) if (App >> u & 1) ASSERT(L[0][w] < L[0][u], "II: B'' above A'' in L1");
        unsigned out2[MAXN];
        edges(m - t, m - 1, L + 1, Bpp | App, Bpp, out2); /* H = (m-t,m-1)-ABMT (B'',A'') */
        for (int u = 0; u < MAXN; u++) if (App >> u & 1) for (int w = 0; w < MAXN; w++) if (Bpp >> w & 1) {
            ASSERT(((out2[u] >> w) & 1) == ((out[u] >> w) & 1), "II: edge identity u->w");
            ASSERT(((out2[w] >> u) & 1) == ((out[w] >> u) & 1), "II: edge identity w->u");
        }
        int innerA = (int)BIN[m - 1][m - t - 1];
        ASSERT(innerA == (int)BIN[m - 1][t], "II: C(m-1,m-t-1)=C(m-1,t)");
        unsigned s = App;
        for (;;) {
            if (pc(s) <= innerA) {
                c_excl_checked++;
                ASSERT(!dom(s, Bpp, out), "II: maximality contradiction (excluded alternative has a witness)");
            }
            if (s == 0) break; s = (s - 1) & App;
        }
        unsigned S; int side = solve(m - t, m - 1, L + 1, Bpp | App, Bpp, &S, 0);
        ASSERT(side == 0, "II: inner returned the excluded side");
        ASSERT((S & ~Bpp) == 0, "II: B3 subset B''");
        ASSERT(pc(S) <= BIN[m - 1][m - t] && BIN[m - 1][m - t] == BIN[m - 1][t - 1], "II: |B3| bound");
        ASSERT(dom(S, App, out2) && dom(S, App, out), "II: B3 -> A''");
        ASSERT((DB & ~B) == 0 && pc(DB) <= b && dom(DB, A2, out), "II: D_B witness");
        ASSERT((A & ~(A2 | App)) == 0, "II: cover A = A2 u A''");
        resII = DB | S;
        ASSERT(dom(resII, A, out), "II: output dominates A");
        ASSERT(pc(resII) <= BIN[m][t - 1], "II: output size <= C(m,t-1)");
    }
    if (caseI) { *res = resI; return 0; }
    *res = resII; return 1;
}

/* independent final check (plain loops, recount of beats): set S on given side dominates the other side */
static int final_check(int t, int m, const int *const *L, int n, unsigned A, int side, unsigned S) {
    unsigned B = ((1u << n) - 1) & ~A;
    unsigned X = side == 0 ? A : B, Y = side == 0 ? B : A;
    if (S & ~X) return 0;
    if (pc(S) > (side == 0 ? BIN[m][t] : BIN[m][t - 1])) return 0;
    for (int y = 0; y < n; y++) if (Y >> y & 1) {
        int ok = 0;
        for (int x = 0; x < n && !ok; x++) if (S >> x & 1) {
            int a = side == 0 ? x : y, bb = side == 0 ? y : x, c = 0;
            for (int i = 0; i < m; i++) if (L[i][a] < L[i][bb]) c++;
            int a_to_b = c >= t;
            if (side == 0 && a_to_b) ok = 1;
            if (side == 1 && !a_to_b) ok = 1;
        }
        if (!ok) return 0;
    }
    return 1;
}

static int perms[720][MAXN], P = 0;
static void genperms(int n) {
    int a[MAXN]; for (int i = 0; i < n; i++) a[i] = i;
    P = 0;
    for (;;) { /* lexicographic */
        for (int i = 0; i < n; i++) perms[P][a[i]] = i; /* perms[p][x] = position of x */
        P++;
        int i = n - 2; while (i >= 0 && a[i] > a[i + 1]) i--;
        if (i < 0) break;
        int j = n - 1; while (a[j] < a[i]) j--;
        int tmp = a[i]; a[i] = a[j]; a[j] = tmp;
        for (int l = i + 1, r = n - 1; l < r; l++, r--) { tmp = a[l]; a[l] = a[r]; a[r] = tmp; }
    }
}

int main(int argc, char **argv) {
    if (argc < 4) { fprintf(stderr, "usage: t m nmax [ordered] [NEG_A NEG_B]\n"); return 2; }
    int t = atoi(argv[1]), m = atoi(argv[2]), nmax = atoi(argv[3]);
    int ordered = argc > 4 ? atoi(argv[4]) : 0;
    if (argc > 6) { NEG_A = atoi(argv[5]); NEG_B = atoi(argv[6]); }
    for (int i = 0; i < 20; i++) for (int j = 0; j < 20; j++) BIN[i][j] = (j < 0 || j > i) ? 0 : (j == 0 || j == i) ? 1 : BIN[i - 1][j - 1] + BIN[i - 1][j];
    printf("thmB_exec t=%d m=%d nmax=%d %s NEG_A=%d NEG_B=%d; bounds C(m,t)=%lld C(m,t-1)=%lld\n", t, m, nmax,
           ordered ? "ordered tuples" : "multisets", NEG_A, NEG_B, BIN[m][t], BIN[m][t - 1]);
    long long grand = 0, grandfail = 0;
    for (int n = 1; n <= nmax; n++) {
        clock_t c0 = clock();
        genperms(n);
        int id[MAXN]; for (int x = 0; x < n; x++) id[x] = x;
        int tup[MAXM]; int k = m - 1;
        for (int i = 0; i < k; i++) tup[i] = 0;
        long long inst = 0, fails = 0, sideA = 0, sideB = 0; int maxsize = 0;
        long long b0 = c_caseI_only, b1 = c_caseII_only, b2 = c_both, ex0 = c_excl_checked;
        long long fA = c_vA, fB = c_vB, fE = c_eq;
        char firstfail[200] = "";
        int nfailkinds = 0; const char *kinds[32]; long long kindcnt[32];
        for (;;) {
            const int *L[MAXM]; L[0] = id;
            for (int i = 0; i < k; i++) L[i + 1] = perms[tup[i]];
            for (unsigned A = 0; A < (1u << n); A++) {
                inst++;
                unsigned S = 0; int side = -1;
                if (setjmp(jb) == 0) {
                    side = solve(t, m, L, (1u << n) - 1, A, &S, 1);
                    if (!final_check(t, m, L, n, A, side, S)) { failwhy = "final independent check"; longjmp(jb, 1); }
                    if (side == 0) sideA++; else sideB++;
                    if (pc(S) > maxsize) maxsize = pc(S);
                } else {
                    fails++;
                    int f = -1; for (int q = 0; q < nfailkinds; q++) if (kinds[q] == failwhy) f = q;
                    if (f < 0 && nfailkinds < 32) { kinds[nfailkinds] = failwhy; kindcnt[nfailkinds] = 0; f = nfailkinds++; }
                    if (f >= 0) kindcnt[f]++;
                    if (!firstfail[0]) {
                        int off = snprintf(firstfail, sizeof firstfail, "%s; A=0x%x lists:", failwhy, A);
                        for (int i = 1; i < m && off < 180; i++) {
                            off += snprintf(firstfail + off, sizeof firstfail - off, " [");
                            for (int r = 0; r < n; r++) for (int x = 0; x < n; x++) if (L[i][x] == r) off += snprintf(firstfail + off, sizeof firstfail - off, "%d", x);
                            off += snprintf(firstfail + off, sizeof firstfail - off, "]");
                        }
                    }
                }
            }
            /* next tuple */
            int i = k - 1;
            while (i >= 0 && tup[i] == P - 1) i--;
            if (i < 0) break;
            tup[i]++;
            for (int j = i + 1; j < k; j++) tup[j] = ordered ? 0 : tup[i];
        }
        double secs = (double)(clock() - c0) / CLOCKS_PER_SEC;
        printf("n=%d perms=%d instances=%lld fails=%lld sideA=%lld sideB=%lld max|out|=%d | steps(all levels): caseI-only=%lld caseII-only=%lld both=%lld excl-witness-candidates=%lld | top-level Fidler labels: dA!=dB&v in A=%lld dA!=dB&v in B=%lld dA=dB=%lld | cpu=%.2fs\n",
               n, P, inst, fails, sideA, sideB, maxsize, c_caseI_only - b0, c_caseII_only - b1, c_both - b2,
               c_excl_checked - ex0, c_vA - fA, c_vB - fB, c_eq - fE, secs);
        for (int q = 0; q < nfailkinds; q++) printf("   fail kind: %s : %lld\n", kinds[q], kindcnt[q]);
        if (firstfail[0]) printf("   first fail: %s\n", firstfail);
        fflush(stdout);
        grand += inst; grandfail += fails;
    }
    printf("TOTAL instances=%lld fails=%lld\n", grand, grandfail);
    return 0;
}
