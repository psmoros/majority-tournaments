# RECEIPTS: real output of `sh verify-it-yourself/run_checks.sh`, run from this folder

Run on 2026-12-01 (UTC) on the contributor's laptop (shared machine). Output verbatim:

```
files in object/: 1 (expected 1)
sha256 ok: object/PROOF.md 2406e548dbe7a162f5207c2a5ec450ceadeb441e33b874b2b660978365c854e7
object hashes: all 1 match
abmt t=2 m=3 n=1 abmts=2 base=2 caseI_only=0 caseII_only=0 both=0 fails=0
abmt t=2 m=3 n=2 abmts=12 base=6 caseI_only=3 caseII_only=3 both=0 fails=0
abmt t=2 m=3 n=3 abmts=168 base=42 caseI_only=63 caseII_only=63 both=0 fails=0
abmt t=2 m=3 n=4 abmts=4800 base=600 caseI_only=2099 caseII_only=2099 both=2 fails=0
abmt t=2 m=3 n=5 abmts=232320 base=14520 caseI_only=108792 caseII_only=108792 both=216 fails=0
abmt t=2 m=3 n<=5 total=237302 fails=0
abmt t=2 m=4 n=1 abmts=2 base=2 caseI_only=0 caseII_only=0 both=0 fails=0
abmt t=2 m=4 n=2 abmts=16 base=8 caseI_only=5 caseII_only=3 both=0 fails=0
abmt t=2 m=4 n=3 abmts=448 base=112 caseI_only=222 caseII_only=114 both=0 fails=0
abmt t=2 m=4 n=4 abmts=41600 base=5200 caseI_only=25113 caseII_only=11265 both=22 fails=0
abmt t=2 m=4 n=5 abmts=9447680 base=590480 caseI_only=6288995 caseII_only=2558034 both=10171 fails=0
abmt t=2 m=4 n<=5 total=9489746 fails=0
abmt t=3 m=4 n=1 abmts=2 base=2 caseI_only=0 caseII_only=0 both=0 fails=0
abmt t=3 m=4 n=2 abmts=16 base=8 caseI_only=3 caseII_only=5 both=0 fails=0
abmt t=3 m=4 n=3 abmts=448 base=112 caseI_only=114 caseII_only=222 both=0 fails=0
abmt t=3 m=4 n=4 abmts=41600 base=5200 caseI_only=11265 caseII_only=25113 both=22 fails=0
abmt t=3 m=4 n=5 abmts=9447680 base=590480 caseI_only=2558034 caseII_only=6288995 both=10171 fails=0
abmt t=3 m=4 n<=5 total=9489746 fails=0
prod k=2 n=1 tournaments=1 nondominating_subsets=1 fails=0
prod k=2 n=2 tournaments=3 nondominating_subsets=6 fails=0
prod k=2 n=3 tournaments=21 nondominating_subsets=84 fails=0
prod k=2 n=4 tournaments=300 nondominating_subsets=2385 fails=0
prod k=2 n=5 tournaments=7260 nondominating_subsets=114285 fails=0
prod k=2 n<=5 total=7585 fails=0
prod k=3 n=1 tournaments=1 nondominating_subsets=1 fails=0
prod k=3 n=2 tournaments=5 nondominating_subsets=10 fails=0
prod k=3 n=3 tournaments=126 nondominating_subsets=504 fails=0
prod k=3 n=4 tournaments=17550 nondominating_subsets=139272 fails=0
prod k=3 n=5 tournaments=9078630 nondominating_subsets=142220580 fails=0
prod k=3 n<=5 total=9096312 fails=0
abmt t=2 m=3 n<=5 [negative control a-1] total=237302 fails=49176
negative control failed as required: abmt 2 3 5 nega
abmt t=3 m=4 n<=4 [negative control b-1] total=42066 fails=726
negative control failed as required: abmt 3 4 4 negb
prod k=2 n<=4 [negative control: copy above] total=325 fails=325
negative control failed as required: prod 2 4 above
checker wall time: 26 s
all checks passed: object hash; Theorem B's proof executed on every (2,3), (2,4), (3,4)-ABMT with |V| <= 5 and the 2-product reduction for k = 2, 3 and n <= 5, 0 failures; 3 negative controls failed as required
PASS
```
