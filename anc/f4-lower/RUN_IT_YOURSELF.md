# Run it yourself

## 1. The package check (about 20 to 30 seconds)
In a fresh shell, from this folder (needs sh, python3 >= 3.6 with the standard library, a C compiler cc, and
sha256sum or shasum):

    sh verify-it-yourself/run_checks.sh

Expected output: the transcript in verify-it-yourself/RECEIPTS.md (wall time aside); last line `PASS`, exit status 0.
Any changed byte in object/ makes the last line `FAIL`. The script writes only a temporary folder .rc.XXXXXX inside
this folder and removes it at exit.

The checkers can also be run one at a time (after joining and decompressing the t = 4 parts):

    cat object/cert_t4.txt.xz.part00 object/cert_t4.txt.xz.part01 > cert_t4.txt.xz
    python3 -c "import lzma; open('cert_t4.txt','wb').write(lzma.decompress(open('cert_t4.txt.xz','rb').read()))"
    python3 -I -B verify-it-yourself/certcheck.py 3 object/cert_t3.txt 99/100     # last line PASS
    python3 -I -B verify-it-yourself/certcheck.py 4 cert_t4.txt 99/100            # last line PASS, about 2 s
    cc -O2 -o s4_check verify-it-yourself/s4_check.c && ./s4_check object/orders_n800.txt   # PASS, about 16 s
    python3 -I -B verify-it-yourself/tables_check.py object                      # last line PASS

## 2. The full t = 5 re-check (about 16 CPU-hours; parallel in chunks)
This package stores the t = 5 ledgers and result tables, not the 149,502,716 certificate lines (about 19 GB). To
re-check every line, rebuild the claim folder layout and follow how-we-built-it/REPRODUCE.md:

    mkdir -p claimcopy && cp -R object claimcopy/object && cp -R how-we-built-it/check claimcopy/check
    cp how-we-built-it/REPRODUCE.md object/PROOF.md claimcopy/
    mv cert_t4.txt claimcopy/object/cert_t4.txt        # from section 1 (sha256 3e5b4794...)
    cd claimcopy                                        # then REPRODUCE.md steps 1-8 (step 0 needs the claim's
                                                        # SHA256SUMS.txt files, which are not part of this package)

REPRODUCE.md step 7 regenerates all 949 chunks (enum7 for the representatives, about 3 CPU-minutes; the certifiers
cert5w, cert5w2, cert5r and cert5 for the certificates, about 6,000 CPU-seconds in all) and checks every line
(canonicity, join, verify_k4.py with exact fractions, about 12 CPU-hours). Step 8 runs check/final_check.py over the
tables. Any certificate file that joins the chunk's representatives line by line and passes the exact check proves
that chunk (PROOF.md Section 3.3); matching the recorded sha256 values only ties it to the original run.

## 3. Rebuilding the object
object/PROOF.md is a written proof. The t = 3 and t = 4 certificates came from run 2026-11-30-1805 (lens k4-census);
the t = 5 chunks are regenerated as in section 2; object/orders_n800.txt is the object of the run-2026-11-30-1714
claim folder (S_4 profile). how-we-built-it/BUILD.md lists the programs.
