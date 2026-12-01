/*
 * abmt_check.c -- standalone checker for object/PROOF.md (Theorem B and its corollary).
 *
 * Written for this package from the statement in object/PROOF.md and from Fidler's Definitions 1-2 as quoted
 * there (section 1); it shares no code with the claim's own programs (how-we-built-it/check/).
 * C99, standard library only.  Compile: cc -O2 -o abmt_check abmt_check.c
 *
 * Mode "abmt T M NMAX [nega|negb]":
 *   For n = 1..NMAX vertices, L1 = identity, L2..LM every multiset of permutations (non-decreasing permutation
 *   indices), every split (A,B) of the n vertices (2^n splits), the (T,M)-ABMT is built and the proof of
 *   Theorem B is EXECUTED as an algorithm (recursively, on the inner ABMTs it constructs):
 *     step 0 (empty sides), step 1 (t = 1: first vertex of A in each list, else a vertex b beating all of A in every
 *     list), step 2 (t = m via Fact S, with the edge identity of Fact S asserted), step 3 (the (a,b) domination
 *     scheme with a = C(m-1,t), b = C(m-1,t-2): dA and dB computed exactly over every index and every subset),
 *     step 4 (Case I / Case II asserted exhaustive; both branches executed when both hold), steps 5 and 6 (inner
 *     ABMT on the induced lists L2..Lm; L1 split asserted; edge identity asserted pair by pair; Lemma M asserted
 *     by exhausting every candidate witness; the inner result is asserted NOT to be the excluded alternative
 *     (the maximality contradiction); the cover identity and the Pascal size bound asserted).
 *   Every returned set is checked against the edges of its ABMT, with the size bound C(m,t) (A side) or
 *   C(m,t-1) (B side); the top-level answer is re-checked by an independent recount of the lists.
 *   "nega" / "negb" lower the scheme parameter a / b by one at every level (negative control: must fail).
 * Mode "prod K NMAX [above]":
 *   For every K-majority tournament T on n = 1..NMAX vertices (2K-1 lists, L1 = identity, the others every
 *   multiset), the 2-product lists (copy v* inserted directly after v in every list) are built; asserted:
 *   the (K,2K-1)-ABMT (V,V*) has exactly the edges of Fidler's 2-product (u->v* iff u->v iff u*->v for u != v,
 *   and v->v*); for EVERY C subset of V, "C dominates V* in the ABMT" iff "C is a dominating set of T"; the proof
 *   algorithm is run on (V,V*) and its answer, projected to V, is a dominating set of T of size <= C(2K-1,K).
 *   "above" inserts the copy directly ABOVE v instead (a wrong product; negative control: must fail).
 * Output: count lines (see run_checks.sh) and "fails=" totals; up to 5 lines "FAILED CHECK ..." on failures.
 * Exit status 0 if fails == 0, else 1.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MAXV 10
#define MAXL 5

static int TOPM;                       /* number of lists at the top level */
static int NV;                         /* number of vertices of the current ABMT */
static int pos[MAXL][MAXV];            /* pos[l][v]: 0-based place of v in list l */
static int wins[MAXL + 1][MAXV][MAXV]; /* wins[s][u][v]: number of lists l >= s in which u beats v */
static int neg_a = 0, neg_b = 0;
static int bad;                        /* first failure code of the current instance, 0 if none */
static const char *badwhy;
static int top_case;                   /* 0 trivial/base, 1 Case I only, 2 Case II only, 3 both */
static long printed = 0;

static long binom(int n, int k) {
    long r = 1;
    int i;
    if (k < 0 || k > n) return 0;
    for (i = 1; i <= k; i++) r = r * (n - k + i) / i;
    return r;
}
static int pc(unsigned x) { int c = 0; while (x) { c += x & 1u; x >>= 1; } return c; }
static void fail(int code, const char *why) { if (!bad) { bad = code; badwhy = why; } }

/* edge directions of the (t, .)-ABMT (P,Q) on lists s..TOPM-1: p->q iff wins[s][p][q] >= t, else q->p.
   in[v] = set of vertices with an edge into v. */
static void inmasks(int t, int s, unsigned P, unsigned Q, unsigned *in) {
    int p, q;
    for (p = 0; p < NV; p++) in[p] = 0;
    for (p = 0; p < NV; p++) if (P >> p & 1u)
        for (q = 0; q < NV; q++) if (Q >> q & 1u) {
            if (wins[s][p][q] >= t) in[q] |= 1u << p; else in[p] |= 1u << q;
        }
}
/* X -> Y: every y in Y has an in-neighbour in X (vacuous for empty Y; empty X dominates only empty Y) */
static int dom(unsigned X, unsigned Y, const unsigned *in) {
    int y;
    for (y = 0; y < NV; y++) if ((Y >> y & 1u) && !(in[y] & X)) return 0;
    return 1;
}
/* first submask of pool with at most cap elements that dominates Y; returns 1 and the set in *w if one exists */
static int find_dom(unsigned pool, long cap, unsigned Y, const unsigned *in, unsigned *w) {
    unsigned x = 0;
    for (;;) {                           /* all submasks of pool, increasing */
        if (pc(x) <= cap && dom(x, Y, in)) { *w = x; return 1; }
        if (x == pool) break;
        x = (x - pool) & pool;
    }
    return 0;
}

typedef struct { int side; unsigned mask; } Res;   /* side 0: subset of P dominating Q; side 1: subset of Q dominating P */

static Res prove(int t, int m, int s, unsigned P, unsigned Q, int depth);

static void check_res(Res r, int t, int m, unsigned P, unsigned Q, const unsigned *in, const char *where) {
    if (r.side == 0) {
        if ((r.mask & ~P) || pc(r.mask) > binom(m, t) || !dom(r.mask, Q, in)) fail(20, where);
    } else {
        if ((r.mask & ~Q) || pc(r.mask) > binom(m, t - 1) || !dom(r.mask, P, in)) fail(21, where);
    }
}

static Res prove(int t, int m, int s, unsigned P, unsigned Q, int depth) {
    Res r = {0, 0};
    unsigned in[MAXV], V = P | Q;
    int idx[MAXV], v, w, l, n1;
    if (bad) return r;
    if (m != TOPM - s || t < 1 || t > m) { fail(1, "bad (t,m) in recursion"); return r; }
    inmasks(t, s, P, Q, in);
    /* step 0 */
    if (Q == 0) { r.side = 0; r.mask = 0; check_res(r, t, m, P, Q, in, "step 0"); return r; }
    if (P == 0) { r.side = 1; r.mask = 0; check_res(r, t, m, P, Q, in, "step 0"); return r; }
    /* step 1: t = 1 */
    if (t == 1) {
        unsigned C = 0;
        for (l = s; l < TOPM; l++) {
            int best = -1;
            for (v = 0; v < NV; v++) if ((P >> v & 1u) && (best < 0 || pos[l][v] < pos[l][best])) best = v;
            C |= 1u << best;
        }
        if (pc(C) > m) fail(2, "step 1: more than m first vertices");
        if (dom(C, Q, in)) { r.side = 0; r.mask = C; }
        else {
            int b = -1;
            for (v = 0; v < NV; v++) if ((Q >> v & 1u) && !(in[v] & C)) { b = v; break; }
            for (v = 0; v < NV; v++) if ((P >> v & 1u) && wins[s][b][v] != m) fail(3, "step 1: b does not beat all of A in every list");
            r.side = 1; r.mask = 1u << b;
        }
        check_res(r, t, m, P, Q, in, "step 1");
        if (depth == 0) top_case = 0;
        return r;
    }
    /* step 2: t = m, Fact S: identical to the (1,m)-ABMT (Q,P) */
    if (t == m) {
        Res r2;
        for (v = 0; v < NV; v++) if (P >> v & 1u)
            for (w = 0; w < NV; w++) if (Q >> w & 1u)
                if ((wins[s][v][w] >= t) != !(wins[s][w][v] >= 1)) fail(4, "step 2: Fact S edge identity");
        r2 = prove(1, m, s, Q, P, depth + 1);
        if (bad) return r;
        r.side = 1 - r2.side; r.mask = r2.mask;
        check_res(r, t, m, P, Q, in, "step 2");
        if (depth == 0) top_case = 0;
        return r;
    }
    /* 2 <= t <= m-1: step 3, the (a,b) domination scheme in list s */
    {
        long a = binom(m - 1, t) - neg_a, b = binom(m - 1, t - 2) - neg_b;
        int dA = 0, dB = 0, d, caseI = 1, caseII = 1, haveI = 0;
        unsigned CA = 0, DB = 0, wtn;
        Res resI = {0, 0}, resII = {0, 0};
        n1 = 0;
        for (v = 0; v < NV; v++) if (V >> v & 1u) {
            idx[v] = 1;
            for (w = 0; w < NV; w++) if ((V >> w & 1u) && pos[s][w] < pos[s][v]) idx[v]++;
            n1++;
        }
        for (d = n1; d >= 1; d--) {        /* greatest A-feasible index */
            unsigned pool = 0, Y = 0;
            for (v = 0; v < NV; v++) {
                if ((P >> v & 1u) && idx[v] >= d) pool |= 1u << v;
                if ((Q >> v & 1u) && idx[v] < d) Y |= 1u << v;
            }
            if (find_dom(pool, a, Y, in, &wtn)) { dA = d; CA = wtn; break; }
        }
        for (d = n1; d >= 1; d--) {        /* greatest B-feasible index */
            unsigned pool = 0, Y = 0;
            for (v = 0; v < NV; v++) {
                if ((Q >> v & 1u) && idx[v] >= d) pool |= 1u << v;
                if ((P >> v & 1u) && idx[v] < d) Y |= 1u << v;
            }
            if (find_dom(pool, b, Y, in, &wtn)) { dB = d; DB = wtn; break; }
        }
        if (dA < 1 || dB < 1) { fail(5, "step 3: index 1 not feasible"); return r; }
        /* step 4: Case I / Case II */
        for (v = 0; v < NV; v++) {
            if ((Q >> v & 1u) && idx[v] <= dB && !(idx[v] < dA)) caseI = 0;
            if ((P >> v & 1u) && idx[v] <= dA && !(idx[v] < dB)) caseII = 0;
        }
        if (!caseI && !caseII) { fail(6, "step 4: neither Case I nor Case II"); return r; }
        if (depth == 0) top_case = caseI && caseII ? 3 : (caseI ? 1 : 2);
        if (caseI) {                       /* step 5 */
            unsigned A1 = 0, B1p = 0, Ble = 0, B1 = 0, Cset;
            Res g;
            unsigned inG[MAXV];
            for (v = 0; v < NV; v++) {
                if ((P >> v & 1u) && idx[v] <= dB) A1 |= 1u << v;
                if ((Q >> v & 1u) && idx[v] > dB) B1p |= 1u << v;
                if ((Q >> v & 1u) && idx[v] <= dB) Ble |= 1u << v;
                if ((Q >> v & 1u) && idx[v] < dA) B1 |= 1u << v;
            }
            for (v = 0; v < NV; v++) if (A1 >> v & 1u)
                for (w = 0; w < NV; w++) if (B1p >> w & 1u) {
                    if (!(pos[s][v] < pos[s][w])) fail(7, "step 5: A' does not beat B' in L1");
                    if ((wins[s][v][w] >= t) != (wins[s + 1][v][w] >= t - 1)) fail(8, "step 5: edge identity");
                }
            if (find_dom(B1p, b, A1, in, &wtn)) fail(9, "step 5: Lemma M_B has a witness");
            g = prove(t - 1, m - 1, s + 1, A1, B1p, depth + 1);
            if (bad) return r;
            if (g.side != 0) fail(10, "step 5: inner ABMT returned the excluded alternative (maximality contradiction failed)");
            inmasks(t - 1, s + 1, A1, B1p, inG);
            if ((g.mask & ~A1) || pc(g.mask) > binom(m - 1, t - 1) || !dom(g.mask, B1p, inG) || !dom(g.mask, B1p, in))
                fail(11, "step 5: inner A-side set");
            if ((Ble & ~B1) || !dom(CA, B1, in) || pc(CA) > a) fail(12, "step 5: cover of B");
            Cset = CA | g.mask;
            if ((Cset & ~P) || !dom(Cset, Q, in) || pc(CA) + pc(g.mask) > binom(m - 1, t) + binom(m - 1, t - 1)
                || binom(m - 1, t) + binom(m - 1, t - 1) != binom(m, t)) fail(13, "step 5: union or size");
            resI.side = 0; resI.mask = Cset; haveI = 1;
            check_res(resI, t, m, P, Q, in, "step 5 result");
        }
        if (bad) return r;
        if (caseII) {                      /* step 6 */
            unsigned A2p = 0, B2 = 0, Ale = 0, A2 = 0, Dset;
            Res h;
            unsigned inH[MAXV];
            for (v = 0; v < NV; v++) {
                if ((P >> v & 1u) && idx[v] > dA) A2p |= 1u << v;
                if ((Q >> v & 1u) && idx[v] <= dA) B2 |= 1u << v;
                if ((P >> v & 1u) && idx[v] <= dA) Ale |= 1u << v;
                if ((P >> v & 1u) && idx[v] < dB) A2 |= 1u << v;
            }
            for (w = 0; w < NV; w++) if (B2 >> w & 1u)
                for (v = 0; v < NV; v++) if (A2p >> v & 1u) {
                    if (!(pos[s][w] < pos[s][v])) fail(14, "step 6: B'' does not beat A'' in L1");
                    if ((wins[s][v][w] < t) != (wins[s + 1][w][v] >= m - t)) fail(15, "step 6: edge identity");
                }
            if (find_dom(A2p, a, B2, in, &wtn)) fail(16, "step 6: Lemma M_A has a witness");
            h = prove(m - t, m - 1, s + 1, B2, A2p, depth + 1);
            if (bad) return r;
            if (h.side != 0) fail(17, "step 6: inner ABMT returned the excluded alternative (maximality contradiction failed)");
            inmasks(m - t, s + 1, B2, A2p, inH);
            if ((h.mask & ~B2) || pc(h.mask) > binom(m - 1, m - t) || !dom(h.mask, A2p, inH) || !dom(h.mask, A2p, in))
                fail(18, "step 6: inner B-side set");
            if ((Ale & ~A2) || !dom(DB, A2, in) || pc(DB) > b) fail(19, "step 6: cover of A");
            Dset = DB | h.mask;
            if ((Dset & ~Q) || !dom(Dset, P, in) || pc(DB) + pc(h.mask) > binom(m - 1, t - 2) + binom(m - 1, t - 1)
                || binom(m - 1, t - 2) + binom(m - 1, t - 1) != binom(m, t - 1)) fail(22, "step 6: union or size");
            resII.side = 1; resII.mask = Dset;
            check_res(resII, t, m, P, Q, in, "step 6 result");
        }
        return haveI ? resI : resII;
    }
}

/* ---------- enumeration ---------- */
static int perms[120][5], nperm;
static void gen_perms(int n) {
    int a[5], i, j, k, tmp;
    for (i = 0; i < n; i++) a[i] = i;
    nperm = 0;
    for (;;) {                             /* lexicographic order */
        memcpy(perms[nperm++], a, sizeof a);
        for (i = n - 2; i >= 0 && a[i] > a[i + 1]; i--) ;
        if (i < 0) break;
        for (j = n - 1; a[j] < a[i]; j--) ;
        tmp = a[i]; a[i] = a[j]; a[j] = tmp;
        for (j = i + 1, k = n - 1; j < k; j++, k--) { tmp = a[j]; a[j] = a[k]; a[k] = tmp; }
    }
}
static void fill_wins(void) {
    int s, u, v, l;
    for (s = 0; s <= TOPM; s++)
        for (u = 0; u < NV; u++)
            for (v = 0; v < NV; v++) {
                int c = 0;
                for (l = s; l < TOPM; l++) if (u != v && pos[l][u] < pos[l][v]) c++;
                wins[s][u][v] = c;
            }
}
static int next_multiset(int *ix, int len, int top) {   /* non-decreasing sequences over 0..top-1 */
    int i = len - 1, j;
    while (i >= 0 && ix[i] == top - 1) i--;
    if (i < 0) return 0;
    ix[i]++;
    for (j = i + 1; j < len; j++) ix[j] = ix[i];
    return 1;
}
static void report_fail(const char *mode, int n, unsigned A) {
    int l, v;
    if (printed >= 5) return;
    printed++;
    printf("FAILED CHECK (%s n=%d A=0x%x): code %d: %s; lists:", mode, n, A, bad, badwhy);
    for (l = 0; l < TOPM; l++) {
        printf(" ");
        for (v = 0; v < NV; v++) { int u; for (u = 0; u < NV; u++) if (pos[l][u] == v) printf("%d", u); }
    }
    printf("\n");
}

static long run_abmt(int t, int m, int nmax) {
    long tot = 0, totf = 0;
    int n;
    TOPM = m;
    for (n = 1; n <= nmax; n++) {
        long cnt = 0, nf = 0, cs[4] = {0, 0, 0, 0};
        int ix[MAXL], l, v;
        unsigned A, full = (1u << n) - 1;
        gen_perms(n);
        NV = n;
        for (l = 0; l < m - 1; l++) ix[l] = 0;
        for (v = 0; v < n; v++) pos[0][v] = v;           /* L1 = identity */
        do {
            for (l = 1; l < m; l++) for (v = 0; v < n; v++) pos[l][perms[ix[l - 1]][v]] = v;
            fill_wins();
            for (A = 0; A <= full; A++) {
                Res r;
                unsigned B = full & ~A;
                bad = 0; top_case = 0;
                r = prove(t, m, 0, A, B, 0);
                if (!bad) {                                /* independent recount from the lists */
                    unsigned X = r.mask, Y = r.side == 0 ? B : A;
                    int y, x, ok = 1;
                    if (pc(X) > (r.side == 0 ? binom(m, t) : binom(m, t - 1))) ok = 0;
                    for (y = 0; y < n && ok; y++) if (Y >> y & 1u) {
                        int hit = 0;
                        for (x = 0; x < n; x++) if (X >> x & 1u) {
                            int c = 0;
                            for (l = 0; l < m; l++) if (pos[l][x] < pos[l][y]) c++;
                            if (r.side == 0 ? (c >= t) : (m - c < t)) hit = 1;
                        }
                        if (!hit) ok = 0;
                    }
                    if (!ok) fail(30, "top-level recount");
                }
                cnt++;
                if (bad) { nf++; report_fail("abmt", n, A); }
                else cs[top_case]++;
            }
        } while (next_multiset(ix, m - 1, nperm));
        printf("abmt t=%d m=%d n=%d abmts=%ld base=%ld caseI_only=%ld caseII_only=%ld both=%ld fails=%ld\n",
               t, m, n, cnt, cs[0], cs[1], cs[2], cs[3], nf);
        tot += cnt; totf += nf;
    }
    printf("abmt t=%d m=%d n<=%d%s total=%ld fails=%ld\n", t, m, nmax,
           neg_a ? " [negative control a-1]" : (neg_b ? " [negative control b-1]" : ""), tot, totf);
    return totf;
}

static long run_prod(int k, int nmax, int above) {
    long tot = 0, totf = 0;
    int n, m = 2 * k - 1;
    TOPM = m;
    for (n = 1; n <= nmax; n++) {
        long cnt = 0, nf = 0, ndom = 0;
        int ix[MAXL], l, v, u, i;
        unsigned full = (1u << n) - 1, Vs, C;
        int base[MAXL][5];                 /* base[l][v] = place of v in T's list l */
        gen_perms(n);
        NV = 2 * n;
        for (l = 0; l < m - 1; l++) ix[l] = 0;
        do {
            for (v = 0; v < n; v++) base[0][v] = v;
            for (l = 1; l < m; l++) for (v = 0; v < n; v++) base[l][perms[ix[l - 1]][v]] = v;
            /* 2-product lists: v* = n + v directly after v (or directly before v, if above) */
            for (l = 0; l < m; l++) for (v = 0; v < n; v++) {
                pos[l][v] = 2 * base[l][v] + (above ? 1 : 0);
                pos[l][n + v] = 2 * base[l][v] + (above ? 0 : 1);
            }
            fill_wins();
            bad = 0;
            {
                unsigned in[MAXV];
                int tedge[5][5];
                Res r;
                Vs = full << n;
                inmasks(k, 0, full, Vs, in);
                for (u = 0; u < n; u++) for (v = 0; v < n; v++) {
                    int c = 0;
                    for (l = 0; l < m; l++) if (base[l][u] < base[l][v]) c++;
                    tedge[u][v] = (u != v && c >= k);
                }
                for (u = 0; u < n; u++) {
                    if (!(in[n + u] >> u & 1u)) fail(40, "2-product: v -> v* missing");
                    for (v = 0; v < n; v++) if (u != v) {
                        if (((in[n + v] >> u) & 1u) != (unsigned)tedge[u][v]) fail(41, "2-product: u -> v* differs from u -> v");
                        if (((in[v] >> (n + u)) & 1u) != (unsigned)tedge[u][v]) fail(42, "2-product: u* -> v differs from u -> v");
                    }
                }
                for (C = 0; C <= full; C++) {      /* C -> V* in the ABMT iff C dominates T */
                    int isdom = 1;
                    for (v = 0; v < n; v++) if (!(C >> v & 1u)) {
                        int hit = 0;
                        for (u = 0; u < n; u++) if ((C >> u & 1u) && tedge[u][v]) hit = 1;
                        if (!hit) isdom = 0;
                    }
                    if (isdom != dom(C, Vs, in)) fail(43, "C -> V* is not equivalent to C dominating T");
                    if (!isdom) ndom++;
                }
                if (!bad) {
                    r = prove(k, m, 0, full, Vs, 0);
                    if (!bad) {
                        unsigned W = r.side == 0 ? r.mask : r.mask >> n;
                        if (r.side == 1 && (r.mask & full)) fail(44, "D not inside V*");
                        if (pc(W) > binom(2 * k - 1, k)) fail(45, "projected set too large");
                        for (v = 0; v < n; v++) {
                            int hit = (r.side == 0 && (W >> v & 1u));
                            for (i = 0; i < n; i++) if ((W >> i & 1u) && tedge[i][v]) hit = 1;
                            if (!hit) fail(46, "projected set does not dominate T");
                        }
                    }
                }
            }
            cnt++;
            if (bad) { nf++; report_fail("prod", n, full); }
        } while (next_multiset(ix, m - 1, nperm));
        printf("prod k=%d n=%d tournaments=%ld nondominating_subsets=%ld fails=%ld\n", k, n, cnt, ndom, nf);
        tot += cnt; totf += nf;
    }
    printf("prod k=%d n<=%d%s total=%ld fails=%ld\n", k, nmax, above ? " [negative control: copy above]" : "", tot, totf);
    return totf;
}

int main(int argc, char **argv) {
    long f;
    if (argc >= 5 && strcmp(argv[1], "abmt") == 0) {
        int t = atoi(argv[2]), m = atoi(argv[3]), nmax = atoi(argv[4]);
        if (argc >= 6 && strcmp(argv[5], "nega") == 0) neg_a = 1;
        if (argc >= 6 && strcmp(argv[5], "negb") == 0) neg_b = 1;
        if (m < 1 || m > MAXL || t < 1 || t > m || nmax < 1 || nmax > 5) { fprintf(stderr, "bad arguments\n"); return 2; }
        f = run_abmt(t, m, nmax);
    } else if (argc >= 4 && strcmp(argv[1], "prod") == 0) {
        int k = atoi(argv[2]), nmax = atoi(argv[3]);
        int above = argc >= 5 && strcmp(argv[4], "above") == 0;
        if (k < 1 || 2 * k - 1 > MAXL || nmax < 1 || nmax > 5) { fprintf(stderr, "bad arguments\n"); return 2; }
        f = run_prod(k, nmax, above);
    } else {
        fprintf(stderr, "usage: abmt_check abmt T M NMAX [nega|negb] | abmt_check prod K NMAX [above]\n");
        return 2;
    }
    return f == 0 ? 0 : 1;
}
