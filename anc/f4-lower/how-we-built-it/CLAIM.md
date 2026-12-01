# CLAIM (Q33 majority-tournament-f3, lead L, k = 4, route L(b))

## The claim, in one sentence (exactly as pre-registered in PREREG.md, frozen 2026-11-30T22:55:49Z)
"Some seven-voter 4-majority tournament has property S_5 (every set of five vertices has a common beater outside it), so F(4) >= 6; by the known monotonicity of F, F(k) >= 6 for every k >= 4."

The tournament is not explicit: it is the lexicographic product of a generic c-net (c = 99/100) in 7 coordinates with
the 800-candidate five-voter profile object/orders_n800.txt, extended by an order and its reverse. The proof is
PROOF.md; its only computed input is the finite statement C4(99/100) (PROOF.md Section 3), checked by the programs in
check/ on the data in object/ (REPRODUCE.md).

## Target
- id: majority-tournament-f3 (charter quarry Q33; not a bank target). This folder carries the lead "L" of the Q33
  ladder for ONE named k, k = 4 (seven voters).
- Definition (N. Alon, G. Brightwell, H. A. Kierstead, A. V. Kostochka, P. Winkler, "Dominating sets in k-majority
  tournaments", J. Combin. Theory Ser. B 96 (2006) 374-387, Section 1): "the tournament T realized by the orders
  P_1,...,P_{2k-1} is the tournament on V in which an ordered pair uv is a directed edge if and only if u lies above v
  in at least k of the orders". F(k) is the supremum, over all k-majority tournaments, of the minimum size of a
  dominating set. A tournament has property S_m if every m vertices have a common beater outside them; S_5 gives no
  dominating set of size <= 5, hence F(4) >= 6 here.
- Published values before this work (as read): F(2) = 3; 4 <= F(3) <= 12 (ABKKW 2006; D. Fidler, Electron. J. Combin.
  18 (2011) #P166, Corollary 2); F(k) = Theta(k log k) (ABKKW; J. Ai and X. Yi, arXiv:2607.23148v2). ABKKW Theorem 9:
  "For every integer t >= 2 there exists a 3t ceil(log_2 t)-majority tournament that satisfies property S_t"; for
  t = 5 that is k = 45, so S_5 (F(k) >= 6) was known only for k >= 45.

## Success criterion (verbatim, the charter's Q33 ladder, as quoted in PREREG.md)
"- Basic: F(3) >= 5 by a computer-assisted proof. EVERY order type of four points in five coordinates that the
    reduction needs (enumerated exhaustively up to relabelling points and coordinates, with a proof that the orbit
    list is complete) has linear-program value at most c < 1, each with an exact rational dual certificate checked by
    a verifier that uses only Python fractions and no LP solver; two independently written enumerators agree; and
    the reduction lemma is written out in full and survives the panel.
  - Good: an explicit five-voter profile whose majority tournament has no dominating set of size 4, checkable
    directly (five permutations of at most about 1,000 candidates, brute-force checker in C), or a relaxed point set
    with at most 1,000 points plus QR_19 clones checked through the lemma; or a Lean-checked version of Basic.
  - Best: F(3) >= 6, or F(3) <= 11.
  - side rung (low value, only as a cheap explicit certificate): F(k) >= 5 for some k <= 23."

## The lead's rule (verbatim, frozen 2026-11-30T18:16:32Z in run 2026-11-30-1805's PREREG, before the k = 4 census existed; quoted in PREREG.md)
"L.  Lead (charter v9 FOLLOW THE BREAKTHROUGH; this is the lead's pre-registration, frozen before any claim for it
    is built): F(k) >= 6 for ONE named k in {4, 5, 6, 7} (2k-1 = 7, 9, 11 or 13 voters; a beats b iff a precedes b
    in at least k of the 2k-1 orders). Population: that single k. What is claimed: some (2k-1)-voter k-majority
    tournament has property S_5. Checked by either
    (a) an explicit profile (2k-1 permutations of the same n candidates) with 0 failing 5-sets over ALL C(n,5)
        5-sets, decided by two independently written exhaustive checkers, at least one in C; or
    (b) a computer-assisted net/product proof exactly as in B2(b) with "five coordinates" replaced by 2k-1
        coordinates and "beats" by "is above in at least k coordinates".
    The consequence F(k') >= 6 for every k' >= k follows from F being nondecreasing (KNOWN: Ai and Yi 2026,
    section 5; append an order and its reverse) and may be stated with the claim. The claim names the smallest k
    it reaches; a claim for k in {4,...,7} is one object, never a bundle of several k."
B2(b), same file: "(b) a computer-assisted proof in the style of the Basic rung one level up: every order type of
five points in five coordinates that the written reduction needs, enumerated exhaustively up to relabelling points
and coordinates with a proof that the orbit list is complete, has value at most c < 1 with an exact rational
certificate checked by a verifier that uses only Python fractions and no LP solver; two independently written
enumerators agree; the reduction (net or product) lemma is written out in full."

Route claimed: L(b) with k = 4 (7 coordinates, "beats" = above in at least 4 of 7). The pre-registered checks
(PREREG.md "How it is checked", items 1-5) map to this folder as follows:
1. census certificates, t = 3, 4, 5, bound c = 99/100, verify_k4.py: object/cert_t3.txt, object/cert_t4.txt; t = 5
   regenerated per chunk and matched to the ledgers' sha256 (object/run5_done_all.tsv, object/run6/done_w*.tsv);
   result tables object/results/pyv/, object/results/r5verify/, object/results/r5regen/, object/results/join/.
2. completeness: object/results/canon/ (canonical, no-source, orbit size, distinct), labelled total
   77,158,029,312,000 by three separately written programs (check/t2_counts.py, check/enum_indep/burnside.py,
   check/final_check.py's DP); t = 3, 4: verify_k4.py --complete (with its own DP).
3. two enumerators: object/results/enum/ (enum7 vs the independently written enumerator check/enum_indep/enum.c,
   per chunk: orbits, labelled sum, hashsum). Authorship: check/enum7.c was written in run 2026-11-30-1805 by one
   session (lens k4-census); check/enum_indep/enum.c was written in run 2026-11-30-2246 by a different session (lens
   enum-indep) from the definition alone, without opening enum7.c or any other enumerator. Disclosure: that session saw
   the three expected line counts of PREREG item 1 (7, 11,800, 149,502,716) before its program ran; it read the other
   totals only afterwards, and the per-chunk comparison was made by the run's lead session, not by either author.
4. the reduction: PROOF.md.
5. the product's input: check/s4check.c, check/chk5.c, check/t10_p5p7.py on object/orders_n800.txt.
check/final_check.py asserts the t = 5 parts of items 1-3 over every chunk (and the totals) and ends with PASS or FAIL;
t = 3, 4 are settled by verify_k4.py --complete (REPRODUCE.md step 3).

## Novelty bar
The claim counts as not previously known only if no source gives F(k) >= 6 (equivalently, a k-majority tournament with
property S_5) for any k with 4 <= k <= 44; F(3) >= 6 would imply it and is open. As read for this folder (status
record below; the run's scout and earlier NOVELTY checks of the arXiv math.CO, cs.DM and cs.GT listings 2026-06..11
and of works citing ABKKW and Fidler), the smallest k with a published S_5 tournament is k = 45 (ABKKW Theorem 9),
and Ai-Yi 2026 give constants only "for every sufficiently large integer t". The panel's NOVELTY skeptic re-checks
this itself. This file makes no claim to be "new" or "first".

## Status record (the run's scout; each page fetched once with an honest client, saved unchanged in status/)
1. https://arxiv.org/abs/2607.23148 (Ai and Yi, "The maximum domination number of k-majority tournaments"):
   fetched_at 2026-11-30T22:51:24Z, HTTP status 200, 39056 bytes, sha256
   8bff617bbdc88428846fc1725f84e7750a81eb3d21996fc5b68c43959c58815a (status/arxiv.org_abs_2607.23148.html);
   submission history v1 and v2 only. Theorem 1.2 holds "for every sufficiently large integer t" with c0 = 10^-7; no
   small values; Section 5: "we can increase the number of orders by two without changing any margin by appending an
   order and its reverse, so F is nondecreasing."
2. https://www.combinatorics.org/ojs/index.php/eljc/article/view/v18i1p166 (Fidler 2011): fetched_at
   2026-11-30T22:51:28Z, HTTP status 200, 18072 bytes, sha256
   d7a04f79b964ed1c31f0ca0b8568e5d37c235db2e5179e123aa14873b501919e (status/combinatorics.org_v18i1p166.html);
   F(3) <= 12 (Corollary 2). The page's sha256 differs between fetches at the same byte count (a page token).
- Sources not read (blocked to agents or behind a login; not treated as checked): Cheney's 2016 CSUSB thesis
  (scholarworks.lib.csusb.edu, 403), Google Scholar "cited by" pages, erdosproblems.com, Springer login pages.

## Credit
- Method: Alon, Brightwell, Kierstead, Kostochka and Winkler 2006, proof of Theorem 3: a finite point set of the
  simplex beating every vector of small coordinate sum (the net), augmented by clones carrying a tournament with a
  smaller S-property, with a case split on how the chosen set meets the clone classes. This folder runs that argument
  in 7 coordinates with 4-of-7 majority, with exact rational certificates for the net step.
- Monotonicity of F (append an order and its reverse): J. Ai and X. Yi, arXiv:2607.23148v2 (2026), Section 5.
- The clone tournament: the 800-candidate five-voter profile with property S_4 (object/orders_n800.txt, sha256
  b8a8c4e946918744b9fa350bf8dcbc04c8139776ecad0ea9671368bdb659ab44), the object of the earlier claim folder of run
  2026-11-30-1714 (an unpublished workspace result, gate confirmed partial there; re-checked here, PREREG item 5).
- The tail-certificate form of the net step and the t = 5 census programs (enum7.c, cert5w.c, cert5w2.c, cert5r.c,
  verify_k4.py) are from run 2026-11-30-1805 of this workspace; the second enumerator (check/enum_indep/) and the
  checks canon_all.py, joinall.py, run5regen.py, t13_run5_verify.py, final_check.py are from run 2026-11-30-2246.

## Not claimed
F(4) >= 7; an explicit seven-voter profile (the net has about 1.7e16 points); the true maximum of the beater cost
(0.987017 is a certificate bound); anything about F(3); any statement for k >= 5 beyond monotonicity.

## Files
CLAIM.md (this file), PROOF.md (the proof), REPRODUCE.md (fresh-shell commands with measured times), object/ (data;
object/SHA256SUMS.txt), check/ (programs; check/SHA256SUMS.txt), status/ (the two status pages), SHA256SUMS.txt
(the top-level files and the two inner sum files).
