#!/bin/sh
# run_checks.sh -- run from the package folder:  sh verify-it-yourself/run_checks.sh
# 1. checks the sha256 of the three object files against the values below;
# 2. compiles verify-it-yourself/complete4.c with cc -O2 into a temporary folder and runs it on object/orbits4.txt:
#    all 24^5 = 7,962,624 order types are generated and each is mapped to its listed orbit (completeness);
# 3. runs verify-it-yourself/check_certs.py (Python 3 standard library, fractions only): decompresses
#    object/certs4.json.gz in memory, checks the sha256 of the decompressed file, checks all 4,095 certificates
#    exactly, and evaluates V from the definition at object/extremal_config.txt.
# The last line is PASS (exit 0) only if every check holds; otherwise the last line is FAIL (exit 1).
# Only relative paths are used.

SHA_ORBITS=ae5e53329d9943d2cf5a045a69a3585506744912345d939e16963570e233837b     # object/orbits4.txt
SHA_CONFIG=c39bf6664a1f8bf81b5a25da3bb22e0d1f84f549e24ab9971e67f7ebde80b38b     # object/extremal_config.txt
SHA_GZ=cfc550c4cf8be995c4e45b3d9bcfefeb953215a990d7f301333463abc41040c8         # object/certs4.json.gz
SHA_CERTS=0193f9c0abcc70d4aa3135c3b26dfeb4fd040168d6769c69f16f91e2c3e2b3dc      # certs4.json after gunzip
ORB=object/orbits4.txt
CFG=object/extremal_config.txt
GZ=object/certs4.json.gz
CSRC=verify-it-yourself/complete4.c
PYCHK=verify-it-yourself/check_certs.py

tmp=
cleanup() { if [ -n "$tmp" ] && [ -d "$tmp" ]; then rm -rf "$tmp"; fi; }
trap cleanup EXIT
trap 'cleanup; echo FAIL; exit 1' INT TERM HUP

fail() { echo "reason: $1"; echo FAIL; exit 1; }

for f in "$ORB" "$CFG" "$GZ" "$CSRC" "$PYCHK"; do
    [ -f "$f" ] || fail "$f not found (run this from the package folder)"
done
command -v python3 >/dev/null 2>&1 || fail "python3 not found"
command -v cc >/dev/null 2>&1 || fail "no C compiler 'cc' found"

start_all=$(date +%s)

# 1. hashes
if command -v sha256sum >/dev/null 2>&1; then
    hashof() { sha256sum "$1" | awk '{print $1}'; }
elif command -v shasum >/dev/null 2>&1; then
    hashof() { shasum -a 256 "$1" | awk '{print $1}'; }
else
    fail "neither sha256sum nor shasum found"
fi
hash_ok=yes
for pair in "$ORB:$SHA_ORBITS" "$CFG:$SHA_CONFIG" "$GZ:$SHA_GZ"; do
    f=${pair%%:*}; want=${pair#*:}
    got=$(hashof "$f")
    if [ "$got" = "$want" ]; then echo "sha256 ok: $f"; else echo "sha256 MISMATCH: $f ($got)"; hash_ok=no; fi
done

# 2. completeness (C)
tmp=$(mktemp -d "./.chk4.XXXXXX" 2>/dev/null) || tmp=$(mktemp -d "${TMPDIR:-.}/chk4.XXXXXX" 2>/dev/null) || tmp=
[ -n "$tmp" ] && [ -d "$tmp" ] || fail "could not create a temporary folder"
cc -O2 -o "$tmp/complete4" "$CSRC" || fail "compilation of $CSRC failed"
echo "== completeness: complete4 $ORB (all 24^5 order types) =="
t0=$(date +%s)
"$tmp/complete4" "$ORB" > "$tmp/c.txt" 2>&1
rc_c=$?
t1=$(date +%s)
cat "$tmp/c.txt"
echo "complete4 exit status: $rc_c, wall time: $((t1 - t0)) s"

# 3. certificates (Python fractions)
echo "== certificates: check_certs.py (exact, fractions only) =="
python3 -I "$PYCHK" "$ORB" "$GZ" "$SHA_CERTS" "$CFG" > "$tmp/p.txt" 2>&1
rc_p=$?
t2=$(date +%s)
cat "$tmp/p.txt"
echo "check_certs.py exit status: $rc_p, wall time: $((t2 - t1)) s"

n1=$(grep -c "^listed orbits: 4095 (expected 4095)\$" "$tmp/c.txt")
n2=$(grep -c "^sum of listed orbit sizes: 7962624 (expected 24^5 = 7962624)\$" "$tmp/c.txt")
n3=$(grep -c "^tuples whose orbit is not listed: 0\$" "$tmp/c.txt")
n4=$(grep -c "^COMPLETE: yes\$" "$tmp/c.txt")
m1=$(grep -c "^certificates valid: 4095 of 4095 listed orbits; " "$tmp/p.txt")
m2=$(grep -c "^c\* (max over all 4095 orbits) = 225/236; c\* < 1: True\$" "$tmp/p.txt")
m3=$(grep -c "^CERTIFICATES: all valid\$" "$tmp/p.txt")

[ "$hash_ok" = yes ] || fail "sha256 mismatch"
[ "$rc_c" -eq 0 ] && [ "$n1" -eq 1 ] && [ "$n2" -eq 1 ] && [ "$n3" -eq 1 ] && [ "$n4" -eq 1 ] || fail "completeness check failed"
[ "$rc_p" -eq 0 ] && [ "$m1" -eq 1 ] && [ "$m2" -eq 1 ] && [ "$m3" -eq 1 ] || fail "certificate check failed"
echo "all checks passed: hashes; 4095 orbits complete over all 7962624 types; 4095 exact certificates, max bound 225/236 < 1; total wall time $(( $(date +%s) - start_all )) s"
echo PASS
exit 0
