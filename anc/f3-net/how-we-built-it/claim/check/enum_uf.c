/* Enumerator 2 (lens enum-py): orbits of (t!)^5 five-tuples of strict orders of t points under
   S_t (relabel points) x S_5 (permute coordinates), computed as connected components of the graph whose
   edges join a tuple to its image under four generators: swap coordinates 0,1; rotate coordinates;
   swap points 0,1; cycle points 0->1->...->t-1->0. No canonical-form function is used: each component's
   representative is its smallest element in the lexicographic order of 5-tuples of order strings
   (= smallest base-m code with coordinate 0 most significant, orders indexed in lexicographic order).
   Output lines: "s0 s1 s2 s3 s4 size", sorted by representative.
   Build: clang -O2 -o enum_uf enum_uf.c ; run: ./enum_uf t > out */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int t, m;
static int ord[24][4];          /* order k: labels highest first */
static int *par;

static int find(int x) { while (par[x] != x) { par[x] = par[par[x]]; x = par[x]; } return x; }
static void uni(int a, int b) { a = find(a); b = find(b); if (a != b) { if (a < b) par[b] = a; else par[a] = b; } }

static int idx_of(const int *s) {
    for (int k = 0; k < m; k++) { int ok = 1; for (int q = 0; q < t; q++) if (ord[k][q] != s[q]) { ok = 0; break; } if (ok) return k; }
    return -1;
}

int main(int argc, char **argv) {
    t = atoi(argv[1]);
    /* permutations in lexicographic order */
    int a[4]; for (int q = 0; q < t; q++) a[q] = q;
    m = 0;
    while (1) {
        memcpy(ord[m++], a, sizeof(a));
        int i = t - 2; while (i >= 0 && a[i] > a[i + 1]) i--;
        if (i < 0) break;
        int j = t - 1; while (a[j] < a[i]) j--;
        int tmp = a[i]; a[i] = a[j]; a[j] = tmp;
        for (int l = i + 1, r = t - 1; l < r; l++, r--) { tmp = a[l]; a[l] = a[r]; a[r] = tmp; }
    }
    int g1[4], g2[4]; /* swap 0,1 ; cycle */
    for (int q = 0; q < t; q++) { g1[q] = q; g2[q] = (q + 1) % t; }
    g1[0] = 1; g1[1] = 0;
    int T1[24], T2[24];
    for (int k = 0; k < m; k++) {
        int s[4];
        for (int q = 0; q < t; q++) s[q] = g1[ord[k][q]];
        T1[k] = idx_of(s);
        for (int q = 0; q < t; q++) s[q] = g2[ord[k][q]];
        T2[k] = idx_of(s);
    }
    long N = (long)m * m * m * m * m;
    par = malloc(sizeof(int) * N);
    for (long x = 0; x < N; x++) par[x] = (int)x;
    for (long x = 0; x < N; x++) {
        int d[5]; long y = x;
        for (int c = 4; c >= 0; c--) { d[c] = (int)(y % m); y /= m; }
        int e[5]; long z;
        /* swap coordinates 0,1 */
        memcpy(e, d, sizeof(d)); e[0] = d[1]; e[1] = d[0];
        z = 0; for (int c = 0; c < 5; c++) z = z * m + e[c]; uni((int)x, (int)z);
        /* rotate coordinates */
        for (int c = 0; c < 5; c++) e[c] = d[(c + 1) % 5];
        z = 0; for (int c = 0; c < 5; c++) z = z * m + e[c]; uni((int)x, (int)z);
        /* relabel points: swap 0,1 */
        z = 0; for (int c = 0; c < 5; c++) z = z * m + T1[d[c]]; uni((int)x, (int)z);
        /* relabel points: cycle */
        z = 0; for (int c = 0; c < 5; c++) z = z * m + T2[d[c]]; uni((int)x, (int)z);
    }
    long *cnt = calloc(N, sizeof(long));
    long norb = 0, tot = 0;
    for (long x = 0; x < N; x++) cnt[find((int)x)]++;
    for (long x = 0; x < N; x++) if (par[x] == x) {   /* roots are component minima (union keeps the smaller) */
        int d[5]; long y = x;
        for (int c = 4; c >= 0; c--) { d[c] = (int)(y % m); y /= m; }
        for (int c = 0; c < 5; c++) { for (int q = 0; q < t; q++) putchar('0' + ord[d[c]][q]); putchar(' '); }
        printf("%ld\n", cnt[x]);
        norb++; tot += cnt[x];
    }
    fprintf(stderr, "t=%d m=%d tuples=%ld orbits=%ld sum_sizes=%ld\n", t, m, N, norb, tot);
    return 0;
}
