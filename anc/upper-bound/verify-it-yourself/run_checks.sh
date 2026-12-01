#!/bin/sh
# run_checks.sh -- run from the package folder:  sh verify-it-yourself/run_checks.sh
# 1. checks the sha256 of every file in object/ against the list below (and that object/ holds no other file);
# 2. compiles verify-it-yourself/abmt_check.c with cc -O2 into a temporary folder inside this folder;
# 3. runs it: the proof of Theorem B executed on every (2,3)-, (2,4)- and (3,4)-ABMT with |V| <= 5 (L1 = identity,
#    L2..Lm every multiset of permutations, every split (A,B)), and the 2-product reduction of the corollary on every
#    2-majority tournament with n <= 5 and every 3-majority tournament with n <= 5 (L1 = identity, other lists every
#    multiset); each run must print the exact count lines below with fails=0 and exit with status 0;
# 4. negative controls: the same program with the scheme parameter a (resp. b) lowered by one, and with the copy
#    inserted above instead of below, must FAIL with the exact failure counts below and a nonzero exit status.
# The last line is PASS (exit 0) only if all of this holds; otherwise the last line is FAIL (exit 1).
# Only relative paths are used. About 30 seconds on a laptop (the k = 3, n = 5 product run dominates).

SRC=verify-it-yourself/abmt_check.c

# sha256 and relative path of every object file (object/PROOF.md is the proof; it is the main object file)
OBJECT_SUMS='2406e548dbe7a162f5207c2a5ec450ceadeb441e33b874b2b660978365c854e7  object/PROOF.md'
OBJECT_COUNT=1

# positive runs: arguments | exact lines required in the output (separated by ';')
RUN_1='abmt 2 3 5|abmt t=2 m=3 n=5 abmts=232320 base=14520 caseI_only=108792 caseII_only=108792 both=216 fails=0;abmt t=2 m=3 n<=5 total=237302 fails=0'
RUN_2='abmt 2 4 5|abmt t=2 m=4 n=5 abmts=9447680 base=590480 caseI_only=6288995 caseII_only=2558034 both=10171 fails=0;abmt t=2 m=4 n<=5 total=9489746 fails=0'
RUN_3='abmt 3 4 5|abmt t=3 m=4 n=5 abmts=9447680 base=590480 caseI_only=2558034 caseII_only=6288995 both=10171 fails=0;abmt t=3 m=4 n<=5 total=9489746 fails=0'
RUN_4='prod 2 5|prod k=2 n=5 tournaments=7260 nondominating_subsets=114285 fails=0;prod k=2 n<=5 total=7585 fails=0'
RUN_5='prod 3 5|prod k=3 n=5 tournaments=9078630 nondominating_subsets=142220580 fails=0;prod k=3 n<=5 total=9096312 fails=0'
NRUN=5
# negative controls: arguments | exact line required (the run must also exit nonzero)
NEG_1='abmt 2 3 5 nega|abmt t=2 m=3 n<=5 [negative control a-1] total=237302 fails=49176'
NEG_2='abmt 3 4 4 negb|abmt t=3 m=4 n<=4 [negative control b-1] total=42066 fails=726'
NEG_3='prod 2 4 above|prod k=2 n<=4 [negative control: copy above] total=325 fails=325'
NNEG=3

tmp=
cleanup() { if [ -n "$tmp" ] && [ -d "$tmp" ]; then rm -rf "$tmp"; fi; }
trap cleanup EXIT
trap 'cleanup; echo FAIL; exit 1' INT TERM HUP

fail() { echo "reason: $1"; echo FAIL; exit 1; }

[ -d object ] || fail "object/ not found (run this from the package folder)"
[ -f "$SRC" ] || fail "$SRC not found (run this from the package folder)"

if command -v sha256sum >/dev/null 2>&1; then
    hashcmd="sha256sum"
elif command -v shasum >/dev/null 2>&1; then
    hashcmd="shasum -a 256"
else
    fail "neither sha256sum nor shasum found"
fi

# 1. object hashes
nfiles=$(find object -type f | wc -l | tr -d ' ')
echo "files in object/: $nfiles (expected $OBJECT_COUNT)"
[ "$nfiles" = "$OBJECT_COUNT" ] || fail "object/ holds $nfiles files, expected $OBJECT_COUNT"
nok=0
want=${OBJECT_SUMS%%  *}
path=${OBJECT_SUMS#*  }
[ -f "$path" ] || fail "missing: $path"
got=$($hashcmd "$path" | awk '{print $1}')
if [ "$got" = "$want" ]; then
    echo "sha256 ok: $path $got"
else
    echo "sha256 MISMATCH: $path got $got expected $want"
    fail "object hash mismatch"
fi
echo "object hashes: all $OBJECT_COUNT match"

# 2. compile into a fresh temporary folder (inside this folder, else under the system temporary folder)
command -v cc >/dev/null 2>&1 || fail "no C compiler 'cc' found"
tmp=$(mktemp -d "./.abc.XXXXXX" 2>/dev/null) || tmp=$(mktemp -d 2>/dev/null) || tmp=
[ -n "$tmp" ] && [ -d "$tmp" ] || fail "could not create a temporary folder"
cc -O2 -o "$tmp/abmt_check" "$SRC" || fail "compilation failed"

# 3. positive runs
start=$(date +%s)
i=1
while [ "$i" -le "$NRUN" ]; do
    eval "spec=\$RUN_$i"
    args=${spec%%|*}
    lines=${spec#*|}
    "$tmp/abmt_check" $args > "$tmp/out.txt" 2>&1
    rc=$?
    cat "$tmp/out.txt"
    [ "$rc" -eq 0 ] || fail "checker exit status $rc for: $args"
    nf=$(grep -c '^FAILED CHECK' "$tmp/out.txt")
    [ "$nf" -eq 0 ] || fail "$nf failed checks printed for: $args"
    rest=$lines
    while [ -n "$rest" ]; do
        line=${rest%%;*}
        if [ "$line" = "$rest" ]; then rest=; else rest=${rest#*;}; fi
        hits=$(grep -c -x -F "$line" "$tmp/out.txt")
        [ "$hits" -eq 1 ] || fail "expected the line '$line'"
    done
    i=$((i + 1))
done

# 4. negative controls (each must fail)
i=1
while [ "$i" -le "$NNEG" ]; do
    eval "spec=\$NEG_$i"
    args=${spec%%|*}
    line=${spec#*|}
    "$tmp/abmt_check" $args > "$tmp/neg.txt" 2>&1
    rc=$?
    tail -1 "$tmp/neg.txt"
    [ "$rc" -ne 0 ] || fail "negative control did not fail: $args"
    hits=$(grep -c -x -F "$line" "$tmp/neg.txt")
    [ "$hits" -eq 1 ] || fail "negative control: expected the line '$line'"
    echo "negative control failed as required: $args"
    i=$((i + 1))
done
stop=$(date +%s)
echo "checker wall time: $((stop - start)) s"
echo "all checks passed: object hash; Theorem B's proof executed on every (2,3), (2,4), (3,4)-ABMT with |V| <= 5 and the 2-product reduction for k = 2, 3 and n <= 5, 0 failures; 3 negative controls failed as required"
echo PASS
exit 0
