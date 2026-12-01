/* complete4.c -- standalone completeness check for the orbit list of 4-point order types in 5 coordinates.
 *
 * Definition (PREREG): an order type of t = 4 labelled points is a 5-tuple (s_0..s_4) of strict linear orders of
 * the labels {0,1,2,3}; s_i lists the labels from the highest to the lowest value of coordinate i. The group
 * S_4 (relabel points: apply g to every letter) x S_5 (permute coordinates: permute the 5 strings) acts on the
 * 24^5 = 7,962,624 types. Canonical form used here: for every g in S_4 apply g letterwise, sort the 5 strings
 * ascending, and take the lexicographically smallest result over the 24 choices of g (this is the convention
 * of the orbit list: strings sorted ascending, lex-min over relabellings).
 *
 * Implementation: the 24 permutations of "0123" are numbered 0..23 in lexicographic order, so comparing the
 * numbers compares the strings; relabelling is a 24 x 24 lookup table; a sorted 5-tuple of numbers is packed as
 * a base-24 integer (lexicographic order of tuples = numeric order of codes).
 *
 * Usage: complete4 ORBIT_LIST
 * ORBIT_LIST: lines starting with '#' are comments; every other line starts with 5 order strings and the orbit
 * size (further columns are ignored here). Checks, all exact integer arithmetic:
 *   - every listed line has 5 valid permutation strings of 0123 and a positive size; no line is listed twice;
 *   - every listed representative is canonical (its canonical form is itself);
 *   - number of lines == 4095 and the listed sizes sum to 24^5 = 7962624;
 *   - all 24^5 tuples are generated; each one's canonical form is a listed line; the number of tuples hitting
 *     each line equals its listed size.
 * Exit status 0 iff all hold; the last line is then "COMPLETE: yes".
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define NP 24
#define NT (24L * 24 * 24 * 24 * 24)
#define EXPECTED_ORBITS 4095

static char perms[NP][5];          /* perms[k] = k-th permutation of "0123" in lex order */
static int relab[NP][NP];          /* relab[g][s] = index of g applied letterwise to perms[s] */
static int *line_of;               /* line_of[code] = listed line index or -1 */

static int perm_index(const char *s) {
    for (int k = 0; k < NP; k++) if (memcmp(perms[k], s, 4) == 0) return k;
    return -1;
}

static long pack_sorted(int *a) {   /* sort 5 ints ascending (insertion sort) and pack base 24 */
    for (int i = 1; i < 5; i++) { int v = a[i], j = i - 1; while (j >= 0 && a[j] > v) { a[j + 1] = a[j]; j--; } a[j + 1] = v; }
    long c = 0;
    for (int i = 0; i < 5; i++) c = c * NP + a[i];
    return c;
}

static long canon(const int *s) {
    long best = -1;
    int a[5];
    for (int g = 0; g < NP; g++) {
        for (int i = 0; i < 5; i++) a[i] = relab[g][s[i]];
        long c = pack_sorted(a);
        if (best < 0 || c < best) best = c;
    }
    return best;
}

int main(int argc, char **argv) {
    if (argc != 2) { fprintf(stderr, "usage: complete4 ORBIT_LIST\n"); return 2; }
    /* permutations of 0123 in lex order */
    int n = 0;
    for (int a = 0; a < 4; a++) for (int b = 0; b < 4; b++) for (int c = 0; c < 4; c++) for (int d = 0; d < 4; d++) {
        if (a == b || a == c || a == d || b == c || b == d || c == d) continue;
        perms[n][0] = '0' + a; perms[n][1] = '0' + b; perms[n][2] = '0' + c; perms[n][3] = '0' + d; perms[n][4] = 0; n++;
    }
    if (n != NP) { printf("internal error\nCOMPLETE: no\n"); return 1; }
    for (int g = 0; g < NP; g++) for (int s = 0; s < NP; s++) {
        char t[5];
        for (int q = 0; q < 4; q++) t[q] = perms[g][perms[s][q] - '0'];
        t[4] = 0;
        relab[g][s] = perm_index(t);
    }
    line_of = malloc(sizeof(int) * NT);
    if (!line_of) { printf("out of memory\nCOMPLETE: no\n"); return 1; }
    for (long i = 0; i < NT; i++) line_of[i] = -1;

    FILE *f = fopen(argv[1], "r");
    if (!f) { printf("cannot open %s\nCOMPLETE: no\n", argv[1]); return 1; }
    long *sizes = NULL; long *hits = NULL; int cap = 0, nl = 0;
    long sum_sizes = 0; int bad_lines = 0, dup = 0, noncanon = 0;
    char line[4096];
    int lineno = 0;
    while (fgets(line, sizeof line, f)) {
        lineno++;
        if (line[0] == '#' || line[0] == '\n') continue;
        char w[5][64]; long size;
        if (sscanf(line, "%63s %63s %63s %63s %63s %ld", w[0], w[1], w[2], w[3], w[4], &size) != 6 || size <= 0) {
            bad_lines++; printf("bad line %d\n", lineno); continue;
        }
        int s[5], ok = 1;
        for (int i = 0; i < 5; i++) { if (strlen(w[i]) != 4) ok = 0; else { s[i] = perm_index(w[i]); if (s[i] < 0) ok = 0; } }
        if (!ok) { bad_lines++; printf("bad order string on line %d\n", lineno); continue; }
        int a[5]; memcpy(a, s, sizeof a);
        long code = pack_sorted(a);
        /* the line as written must already be sorted ascending and canonical */
        long asis = 0; for (int i = 0; i < 5; i++) asis = asis * NP + s[i];
        if (asis != code || canon(s) != code) { noncanon++; printf("line %d is not the canonical representative\n", lineno); continue; }
        if (line_of[code] >= 0) { dup++; printf("line %d repeats an earlier orbit\n", lineno); continue; }
        if (nl == cap) { cap = cap ? 2 * cap : 8192; sizes = realloc(sizes, sizeof(long) * cap); hits = realloc(hits, sizeof(long) * cap); }
        line_of[code] = nl; sizes[nl] = size; hits[nl] = 0; nl++;
        sum_sizes += size;
    }
    fclose(f);
    printf("listed orbits: %d (expected %d)\n", nl, EXPECTED_ORBITS);
    printf("sum of listed orbit sizes: %ld (expected 24^5 = %ld)\n", sum_sizes, NT);
    printf("malformed lines: %d; non-canonical lines: %d; repeated orbits: %d\n", bad_lines, noncanon, dup);

    long tuples = 0, unlisted = 0;
    int s[5];
    for (s[0] = 0; s[0] < NP; s[0]++) for (s[1] = 0; s[1] < NP; s[1]++) for (s[2] = 0; s[2] < NP; s[2]++)
    for (s[3] = 0; s[3] < NP; s[3]++) for (s[4] = 0; s[4] < NP; s[4]++) {
        tuples++;
        int k = line_of[canon(s)];
        if (k < 0) unlisted++; else hits[k]++;
    }
    long size_mismatch = 0, never_hit = 0;
    for (int k = 0; k < nl; k++) { if (hits[k] != sizes[k]) size_mismatch++; if (hits[k] == 0) never_hit++; }
    printf("tuples generated: %ld\n", tuples);
    printf("tuples whose orbit is not listed: %ld\n", unlisted);
    printf("listed orbits never hit: %ld; listed orbits whose hit count differs from the listed size: %ld\n", never_hit, size_mismatch);
    int good = (nl == EXPECTED_ORBITS) && (sum_sizes == NT) && bad_lines == 0 && noncanon == 0 && dup == 0 &&
               tuples == NT && unlisted == 0 && size_mismatch == 0 && never_hit == 0;
    printf("COMPLETE: %s\n", good ? "yes" : "no");
    return good ? 0 : 1;
}
