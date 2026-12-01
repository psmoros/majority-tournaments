#!/bin/sh
# run_checks.sh -- run from the package folder:  sh verify-it-yourself/run_checks.sh
# Needs: sh, python3 (standard library only), a C compiler 'cc', sha256sum or shasum.
#  1. sha256 of every file in object/ against the list below, and object/ holds exactly OBJECT_COUNT files;
#  2. reassembles object/cert_t4.txt.xz.part00 + part01, decompresses it with python3's standard lzma module into a
#     temporary folder inside this folder, and checks the sha256 of the result (the claim's cert_t4.txt);
#  3. verify-it-yourself/certcheck.py on t = 3 (object/cert_t3.txt, 7 lines) and t = 4 (11,800 lines): every
#     certificate line (no source, admissible pieces, integer weights summing to den, all 7t tail inequalities in
#     exact arithmetic, bound <= 99/100, canonical form, orbit size) and completeness (distinct representatives,
#     sizes summing to N_3 = 21,000 and N_4 = 688,128,000, which certcheck.py computes itself);
#  4. compiles verify-it-yourself/s4_check.c and runs it on object/orders_n800.txt: S_4 over all C(800,4) =
#     16,938,959,800 4-sets (0 failing) and the P5 = P7 identity on all 319,600 pairs (0 mismatches);
#  5. verify-it-yourself/tables_check.py: the stored t = 5 result tables agree with the two census ledgers
#     (949 chunks, 149,502,716 lines, size total 77,158,029,312,000, every canon/pyv/join/r5verify/r5regen row PASS).
# The full t = 5 re-check (regenerate all 949 chunks and check every line) is NOT done here: see README.md.
# Last line PASS (exit 0) only if all of this holds, else FAIL (exit 1). Relative paths only. About 30 s on a laptop.

OBJECT_COUNT=30
OBJECT_SUMS='a22bbdd904d51cd9c5adeef4e95532c596c9582e9a11e25c4cdd14f7df9e9f38  object/PROOF.md
ebafa76def8ef94eece68c14f373ccd1336da8e4b8a706bf568dae28c7b95787  object/cert_t3.txt
c65f93fb68586d732917368bf3ef355e7b0d8231cb8c7eabbe7f96cce56cc8bb  object/cert_t4.txt.xz.part00
96996645f4f731caab6bbf94233c78b0ea0b2fc82f203b52bcbc6493dd9c9aa7  object/cert_t4.txt.xz.part01
b8a8c4e946918744b9fa350bf8dcbc04c8139776ecad0ea9671368bdb659ab44  object/orders_n800.txt
d18147d7e907e47266f8ac8b59251fe050c6286665483dd6d5e7aa7f953e2322  object/results/canon/canon_w0.tsv
e6f0c33cb7dcaae35df836732f09b77467a6055c26c5318d398189470063cf60  object/results/canon/canon_w1.tsv
245ffd46d559ddb64c4cbe8ff4453fb26ea7717ee9edf8ffe71d5702eed8e02f  object/results/canon/canon_w2.tsv
51a7ae486ea64a5b17b24dec3b1171562cdd972be7198aaf33afe0048335e036  object/results/canon/canon_w3.tsv
57ad683367c2c384210393af2ccf4c46ca3b537ae01418cd65e6028bf3a9653b  object/results/enum/chunks_t5_enum7.tsv
584c58a50ea91acf81c86e9b18b8ac5f02ab8989d4caa78858d473a9981e4644  object/results/enum/chunks_t5_indep.tsv
e3eceddc3154b3cafba4ef0f44513ea51fb4f37b0d309a7caaee62d06fcae421  object/results/enum/totals_indep.txt
f64c2b3809b7afa3cbf20df84a8d944b083a9ca89732eaebf8ded03145ec6ee8  object/results/join/join_w0.tsv
fb2fa11e772cca5ec00423f79840ef6ae4bd435757aca19c9430df3c90df46b8  object/results/join/join_w1.tsv
840e6682a2c96d528fb553e73ca4ba402b9e823a1541a25bef85a697155bbe17  object/results/join/join_w2.tsv
f3c84ee948085a0b9eee6303008666159e58507e929adb398efce8a1baee6bdb  object/results/join/join_w3.tsv
4d7ce976b1e2656fb0874273210bc0e97ac58137e3f29700dc10bb9e5445a809  object/results/pyv/pyv_w0.tsv
1e37eb02f4ed73bbcc3ee418dd5c78bf555be947bec154150269000c39030ed8  object/results/pyv/pyv_w1.tsv
59cdf1322501fea9dd53b7da1322a1b28957e211611a976fec4cd92d7426d095  object/results/pyv/pyv_w2.tsv
21118c2238f8b9b5a7c2ee94543c4bb9d2232886f5124cbdeb4da637a6835874  object/results/pyv/pyv_w3.tsv
215bbd55eccacad33268262ccb425203e182c19f9c3bb151b18c338a658e6b2c  object/results/pyv/pyv_w4.tsv
fcc603dd980d010c1e0d1cb1427718329a62d654dae19a9ab8d3ae86be0ad064  object/results/pyv/pyv_w5.tsv
019107b06b3a62132d0ed4ecc3f176f7aa8dbab6a9506e98d39175e18ffa0929  object/results/r5regen/run5regen_w0.tsv
22ebc918553975166e8f9fa4da1ef5b1ae13348b0a4ff3352c327d542a9b885c  object/results/r5regen/run5regen_w1.tsv
2983c0285fea327082e6461926e497f445b034c72c15439178c3d1d350ab61cc  object/results/r5verify/out_t13_run5_verify_w0.tsv
6bf319b7b02e00dbc53c70e96789060aed7e74e2a567782c8e6a2ad3c8375b2d  object/results/r5verify/out_t13_run5_verify_w1.tsv
a9be95c66a8d372949b59b6d89e0419a87dbd685c409e05474c2a261ac127bc4  object/run5_done_all.tsv
a2f9f88c6abb0aeda942d9bd2fb5b8fce3f4c68c3e42980aa7d341c7a1dc0615  object/run6/done_w0.tsv
3f02856b7297bf8a415ae9dc1e9ea0172931a63f1ce4d3813bb3b1283bbca464  object/run6/done_w1.tsv
477bb713952e3b06c9e84334a543bbacb28f6c760ab9be34a685da2ac9f10925  object/run6/done_w2.tsv'
CERT_T4_SHA=3e5b4794163ae30ccb15b2172493bf7adbf2f840d9ed1384d8af5d1d1f91c12f

EXPECT_T3='lines 7; distinct tuples 7; stated sizes sum 21,000; required N_3 = 21,000'
EXPECT_T4='lines 11800; distinct tuples 11800; stated sizes sum 688,128,000; required N_4 = 688,128,000'
EXPECT_P57='P5 = P7: pairs 319600, mismatches 0'
EXPECT_S4='S_4: 4-sets examined 16938959800 (C(800,4) = 16938959800), 4-sets without a common beater 0'

tmp=
cleanup() { if [ -n "$tmp" ] && [ -d "$tmp" ]; then rm -rf "$tmp"; fi; }
trap cleanup EXIT
trap 'cleanup; echo FAIL; exit 1' INT TERM HUP
fail() { echo "reason: $1"; echo FAIL; exit 1; }

V=verify-it-yourself
[ -d object ] || fail "object/ not found (run this from the package folder)"
for f in "$V/certcheck.py" "$V/s4_check.c" "$V/tables_check.py"; do
    [ -f "$f" ] || fail "$f not found (run this from the package folder)"
done
command -v python3 >/dev/null 2>&1 || fail "python3 not found"
command -v cc >/dev/null 2>&1 || fail "no C compiler 'cc' found"
if command -v sha256sum >/dev/null 2>&1; then hashcmd="sha256sum"
elif command -v shasum >/dev/null 2>&1; then hashcmd="shasum -a 256"
else fail "neither sha256sum nor shasum found"; fi
PY="python3 -I -B"
start=$(date +%s)

# ---------------------------------------------------------------- 1. object files
echo "[1] object files"
nfiles=$(find object -type f | wc -l | tr -d ' ')
echo "files in object/: $nfiles (expected $OBJECT_COUNT)"
[ "$nfiles" = "$OBJECT_COUNT" ] || fail "object/ holds $nfiles files, expected $OBJECT_COUNT"
nok=0
nbad=0
while read -r want path; do
    [ -n "$path" ] || continue
    if [ ! -f "$path" ]; then echo "missing: $path"; nbad=$((nbad + 1)); continue; fi
    got=$($hashcmd "$path" | awk '{print $1}')
    if [ "$got" = "$want" ]; then nok=$((nok + 1))
    else echo "sha256 MISMATCH: $path got $got expected $want"; nbad=$((nbad + 1)); fi
done <<EOF
$OBJECT_SUMS
EOF
echo "object sha256: $nok of $OBJECT_COUNT match, $nbad mismatched or missing"
[ "$nbad" -eq 0 ] && [ "$nok" -eq "$OBJECT_COUNT" ] || fail "object hash mismatch or missing object file"

# ---------------------------------------------------------------- 2. reassemble cert_t4
echo "[2] reassemble and decompress the t = 4 certificates"
tmp=$(mktemp -d "./.rc.XXXXXX" 2>/dev/null) || tmp=
[ -n "$tmp" ] && [ -d "$tmp" ] || fail "could not create a temporary folder inside the package folder"
cat object/cert_t4.txt.xz.part00 object/cert_t4.txt.xz.part01 > "$tmp/cert_t4.txt.xz" || fail "cannot join parts"
$PY -c "import lzma, sys; open(sys.argv[2], 'wb').write(lzma.decompress(open(sys.argv[1], 'rb').read()))" \
    "$tmp/cert_t4.txt.xz" "$tmp/cert_t4.txt" || fail "lzma decompression failed"
got=$($hashcmd "$tmp/cert_t4.txt" | awk '{print $1}')
echo "cert_t4.txt sha256 $got (expected $CERT_T4_SHA)"
[ "$got" = "$CERT_T4_SHA" ] || fail "reassembled cert_t4.txt has the wrong sha256"

# ---------------------------------------------------------------- 3. t = 3 and t = 4 certificates
echo "[3] t = 3 and t = 4 certificates (exact arithmetic, completeness)"
$PY "$V/certcheck.py" 3 object/cert_t3.txt 99/100 > "$tmp/t3.txt" 2>&1; rc=$?
cat "$tmp/t3.txt"
[ "$rc" -eq 0 ] && [ "$(tail -n 1 "$tmp/t3.txt")" = "PASS" ] || fail "t = 3 certificate check"
grep -q -x -F "$EXPECT_T3" "$tmp/t3.txt" || fail "t = 3: expected the line '$EXPECT_T3'"
$PY "$V/certcheck.py" 4 "$tmp/cert_t4.txt" 99/100 > "$tmp/t4.txt" 2>&1; rc=$?
cat "$tmp/t4.txt"
[ "$rc" -eq 0 ] && [ "$(tail -n 1 "$tmp/t4.txt")" = "PASS" ] || fail "t = 4 certificate check"
grep -q -x -F "$EXPECT_T4" "$tmp/t4.txt" || fail "t = 4: expected the line '$EXPECT_T4'"

# ---------------------------------------------------------------- 4. S_4 of the 800-candidate profile
echo "[4] S_4 of object/orders_n800.txt and P5 = P7"
cc -O2 -o "$tmp/s4_check" "$V/s4_check.c" || fail "compilation of s4_check.c failed"
"$tmp/s4_check" object/orders_n800.txt > "$tmp/s4.txt" 2>&1; rc=$?
cat "$tmp/s4.txt"
[ "$rc" -eq 0 ] && [ "$(tail -n 1 "$tmp/s4.txt")" = "PASS" ] || fail "S_4 check"
grep -q -x -F "$EXPECT_P57" "$tmp/s4.txt" || fail "expected the line '$EXPECT_P57'"
grep -q -x -F "$EXPECT_S4" "$tmp/s4.txt" || fail "expected the line '$EXPECT_S4'"

# ---------------------------------------------------------------- 5. t = 5 tables vs ledgers
echo "[5] t = 5 result tables against the census ledgers"
$PY "$V/tables_check.py" object > "$tmp/tab.txt" 2>&1; rc=$?
cat "$tmp/tab.txt"
[ "$rc" -eq 0 ] && [ "$(tail -n 1 "$tmp/tab.txt")" = "PASS" ] || fail "tables check"

stop=$(date +%s)
echo "wall time: $((stop - start)) s"
echo "all checks passed: object hashes; cert_t4 reassembled; t = 3 (7 lines) and t = 4 (11,800 lines) certificates and completeness; S_4 of the profile on all 16,938,959,800 4-sets; P5 = P7; t = 5 tables consistent with the ledgers"
echo PASS
exit 0
