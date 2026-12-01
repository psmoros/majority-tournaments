# Independent check of the t = 5 certificates (Section 4.4 of the note)

`mychk.c` is a second exact checker, written from the statement of the tail-certificate lemma and independently of
`verify_k4.py`. It reads a chunk's certificate stream on standard input and checks, for every line: the type has no
source; it is in canonical form; the stated orbit size is right; the line is strictly larger than the previous one;
every piece is admissible; the weights are non-negative and sum to the denominator; every inequality
G_i(h) <= U_i(h) holds; and the sum of the u_j is at most 99/100. All arithmetic is in exact integers.

`results.tsv` is the result of one complete run (30 November 2026): 949 chunks, 149,502,716 lines, all PASS; the
orbit sizes sum to 77,158,029,312,000, the number of labelled no-source types. Columns: the chunk (2nd and 3rd entries
of its tuples), lines checked, orbit-size total, largest bound in the chunk, the expected line count and total from
the stored ledgers, the generating run, the verdict, the time. `chunks.tsv` lists the chunks with the command that
regenerates each one.

To repeat it: build `enum7`, `cert5`, `cert5r`, `cert5w` and `cert5w2` from `f4-lower/how-we-built-it/check/` as
described in `f4-lower/how-we-built-it/REPRODUCE.md`, put the binaries in this folder, then

    cc -O2 -o mychk mychk.c
    ./runall.sh 3        # 3 workers; about 45 minutes on a 12-core laptop; resumable; stores no certificates
    ./totals.sh

The certificates are found in floating point, so a different compiler or CPU can produce different, equally valid
certificates; the bounds in `results.tsv` then differ in the sixth decimal place from the stored ledgers. Every
bound in this run is below 0.988.
