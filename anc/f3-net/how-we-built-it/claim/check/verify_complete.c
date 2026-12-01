/* verify_complete.c -- lens enum-c, run 2026-11-30-0811 (Q33).
 *
 * Completeness verifier for an orbit list in the run's canonical convention (PREREG threshold 2):
 * reads LISTFILE (lines: 5 permutation strings of 0..t-1, highest to lowest, then orbit size),
 * regenerates every one of the (t!)^5 tuples, maps each to its canonical form (min over the t!
 * relabellings of the ascending-sorted 5-tuple of strings; strings compared with strcmp, not by
 * index), and checks: every tuple's canonical form is a listed line, every listed line is hit, the
 * number of hits equals the listed size, no line is listed twice, sizes sum to (t!)^5.
 * Usage: verify_complete t LISTFILE
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MAXL 5000
static char perms[24][5];
static int P, t;
static char list[MAXL][5][5];
static long listed_size[MAXL], hits[MAXL];
static int nlist;

static int cmp_str(const void *a, const void *b) { return strcmp((const char *)a, (const char *)b); }

static int cmp_tuple(char a[5][5], char b[5][5]) {
    for (int i = 0; i < 5; i++) { int c = strcmp(a[i], b[i]); if (c) return c; }
    return 0;
}

int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "usage\n"); return 1; }
    t = atoi(argv[1]);
    /* permutations by recursion-free odometer over t^t, keep bijections */
    P = 0;
    int tot = 1; for (int i = 0; i < t; i++) tot *= t;
    for (int x = 0; x < tot; x++) {
        int y = x, used[4] = {0}, ok = 1; char s[5] = {0};
        for (int r = t - 1; r >= 0; r--) { int d = y % t; y /= t; if (used[d]) ok = 0; used[d] = 1; s[r] = '0' + d; }
        if (ok) { memcpy(perms[P], s, 5); P++; }
    }
    FILE *f = fopen(argv[2], "r");
    if (!f) { fprintf(stderr, "open\n"); return 1; }
    char buf[256];
    while (fgets(buf, sizeof buf, f)) {
        char s[5][16]; long sz;
        if (sscanf(buf, "%15s %15s %15s %15s %15s %ld", s[0], s[1], s[2], s[3], s[4], &sz) != 6) continue;
        if (nlist >= MAXL) { fprintf(stderr, "too many lines\n"); return 1; }
        for (int i = 0; i < 5; i++) { if ((int)strlen(s[i]) != t) { fprintf(stderr, "bad length\n"); return 1; } strcpy(list[nlist][i], s[i]); }
        listed_size[nlist] = sz; nlist++;
    }
    fclose(f);
    int dup = 0;
    for (int a = 0; a < nlist; a++) for (int b = a + 1; b < nlist; b++) if (!cmp_tuple(list[a], list[b])) dup++;
    /* sort list lexicographically for binary search (keep sizes aligned) */
    for (int a = 1; a < nlist; a++) {           /* insertion sort, nlist <= 5000 */
        char tmp[5][5]; long ts = listed_size[a]; memcpy(tmp, list[a], sizeof tmp);
        int b = a - 1;
        while (b >= 0 && cmp_tuple(list[b], tmp) > 0) { memcpy(list[b + 1], list[b], sizeof tmp); listed_size[b + 1] = listed_size[b]; b--; }
        memcpy(list[b + 1], tmp, sizeof tmp); listed_size[b + 1] = ts;
    }
    long N = 1; for (int i = 0; i < 5; i++) N *= P;
    long missing = 0;
    int a[5];
    for (long x = 0; x < N; x++) {
        long y = x; for (int i = 4; i >= 0; i--) { a[i] = y % P; y /= P; }
        char best[5][5]; int have = 0;
        for (int s = 0; s < P; s++) {           /* relabelling: label c -> perms[s][c] */
            char img[5][5];
            for (int i = 0; i < 5; i++) {
                for (int r = 0; r < t; r++) img[i][r] = perms[s][perms[a[i]][r] - '0'];
                img[i][t] = 0;
            }
            qsort(img, 5, 5, cmp_str);
            if (!have || cmp_tuple(img, best) < 0) { memcpy(best, img, sizeof best); have = 1; }
        }
        int lo = 0, hi = nlist - 1, pos = -1;
        while (lo <= hi) { int mid = (lo + hi) / 2; int c = cmp_tuple(list[mid], best); if (!c) { pos = mid; break; } if (c < 0) lo = mid + 1; else hi = mid - 1; }
        if (pos < 0) missing++; else hits[pos]++;
    }
    long sumsz = 0, badsize = 0, unhit = 0;
    for (int k = 0; k < nlist; k++) { sumsz += listed_size[k]; if (hits[k] != listed_size[k]) badsize++; if (!hits[k]) unhit++; }
    printf("t=%d tuples=%ld listed orbits=%d duplicates=%d sum of listed sizes=%ld\n", t, N, nlist, dup, sumsz);
    printf("tuples whose canonical form is not listed: %ld; listed lines never hit: %ld; lines with hits != listed size: %ld\n", missing, unhit, badsize);
    int ok = (missing == 0 && unhit == 0 && badsize == 0 && dup == 0 && sumsz == N);
    printf("RESULT: %s\n", ok ? "COMPLETE (every tuple maps to a listed orbit; all sizes match)" : "NOT COMPLETE");
    return ok ? 0 : 1;
}
