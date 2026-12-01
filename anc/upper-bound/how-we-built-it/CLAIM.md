# CLAIM (run 2026-11-30-2246, repair folder 2026-12-01-0102 for the claim of sibling folder 2026-11-30-2354)

target id: majority-tournament-f3 (V3R1T4S charter quarry Q33; not a bank target)

## Claim (one sentence)
For all 1 <= t <= m, every (t,m)-asymmetric bipartite majority tournament (A,B) in the sense of Fidler (2011,
Definition 1) has a set of at most C(m,t) vertices of A dominating B or a set of at most C(m,t-1) vertices of B
dominating A; consequently every k-majority tournament has a dominating set of at most C(2k-1,k) vertices, i.e.
F(k) <= C(2k-1,k) for every k >= 1, and in particular F(3) <= 10.

Proof: PROOF.md (written proof; finite checks of its steps in check/, commands in REPRODUCE.md).

## Success criterion (verbatim, the quarry's ladder)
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

## The pre-registered rule for this claim (verbatim from this folder's PREREG.md, frozen 2026-12-01T01:02:26Z as an
## unchanged copy of the rule frozen in folder 2026-11-30-2354 at 2026-11-30T23:55:01Z)
What is claimed (one result; claim sentence fixed now): "For all 1 <= t <= m, every (t,m)-asymmetric bipartite majority
tournament (A,B) in the sense of Fidler (2011, Definition 1) has a set of at most C(m,t) vertices of A dominating B or
a set of at most C(m,t-1) vertices of B dominating A; consequently every k-majority tournament has a dominating set
of at most C(2k-1,k) vertices, i.e. F(k) <= C(2k-1,k) for every k >= 1, and in particular F(3) <= 10."
Population: all (t,m) with 1 <= t <= m, all finite ABMTs; all k >= 1 and all finite k-majority tournaments (the
statement is one theorem with its corollary; the named instance F(3) <= 10 is what moves the quarry's bound).
Relation to the ladder: F(3) <= 10 implies the Best rung's upper-bound form (F(3) <= 11), which the workspace already
banked in runs/2026-11-30-1805; this claim is logged as a Q33 lead result with its own scope sentence.
How it is checked (all of these, judged literally; failing any one means no claim from this folder):
1. A complete written proof (claim/PROOF.md) in which every step is labelled PROVED-HERE or KNOWN with an exact
   citation (definition, lemma or theorem number and source) and every case split is shown exhaustive. Evidence that
   is only "no counterexample found" does not count as proof.
2. Every new step is tested by exhaustive computation on small instances: a program that executes the proof as an
   algorithm (computing the scheme maxima dA, dB exactly, asserting each claimed step, including that the maximality
   contradiction holds, and checking the output set directly against the ABMT's edges) runs on ALL ABMTs of the stated
   small sizes (at least: (t,m) in {(2,3), (2,4), (3,4)} with |V| <= 5, L_1 fixed to the identity and L_2..L_m all
   multisets of permutations, every split of V into A and B) with 0 failures, and a negative control (the scheme
   parameter lowered by one) fails. A second program written by a different session checks the corollary's
   reduction (Fidler's Lemma 1, 2-product) on small tournaments.
3. At least one breaker (a fresh session that tries to refute the proof, comparing it step by step with Fidler's
   Theorem 1 proof, which pays "+1") returns SURVIVES, and the three-skeptic panel passes.
4. NOVELTY: no prior source (Fidler 2011 and every work citing it that the skeptic can read, ABKKW 2006 and works
   citing it, Ai-Yi 2026, arXiv listings for majority tournaments and domination since June 2026, the V3R1T4S pull
   requests) states F(k) <= C(2k-1,k), F(3) <= 10, or Fidler's recursion without the "+1".

## Status sources (fetched once this session, honest client "V3R1T4S-run (research; honest client)"; copies in status/)
- https://www.combinatorics.org/ojs/index.php/eljc/article/view/v18i1p166 (Fidler 2011): fetched 2026-11-30T22:51:28Z,
  HTTP 200, 18072 bytes, sha256 d7a04f79b964ed1c31f0ca0b8568e5d37c235db2e5179e123aa14873b501919e. Published upper
  bounds: Table 1, F(k) <= 3, 12, 44, 160, 587, 2177 for k = 2..7; Corollary 2 "F(3) <= 12" (papers/fidler2011.txt).
- https://arxiv.org/abs/2607.23148 (Ai and Yi, v2, 9 Nov 2026): fetched 2026-11-30T22:51:24Z, HTTP 200, 39056 bytes,
  sha256 8bff617bbdc88428846fc1725f84e7750a81eb3d21996fc5b68c43959c58815a; the full text (papers/aiyi_2607.23148v2.txt)
  gives only the asymptotic upper bound of ABKKW Theorem 4 and still cites Fidler for small k.
Comparison bar: Fidler's Table 1 and Corollary 2 for k = 3..7; ABKKW 2006 Theorem 4 (F(k) <= (80 + o(1)) k log k,
asymptotic); and Charikar, Ramakrishnan and Wang, "Approximately Dominating Sets in Elections", arXiv 2504.20372v3
(SODA 2026; text in papers/crw_2504.20372v3.txt), Remark 1: "k_alpha <= k for alpha <= 1/2 - delta(k)". With 2k-1
voters an alpha-dominating set with alpha > (k-1)/(2k-1) dominates the k-majority tournament, so that remark implies
F(k) <= min{K : delta(K) < 1/(4k-2)}, which is 37, 73, 122, 183, 257 for k = 3..7 (an evaluation made in this
workspace; the paper prints no F(k) values). F(1) = 1 and F(2) = 3 (ABKKW Theorem 1) are known. Hence the bound
C(2k-1,k) improves Fidler's Table 1 for every k = 3..7, but it is the smallest explicit bound among these sources only
for k = 3 and k = 4 (F(3) <= 10, F(4) <= 35); for k >= 5 the bound implied by Charikar-Ramakrishnan-Wang is smaller.
Theorem B itself (one-sided domination in asymmetric bipartite majority tournaments) is not implied by that remark.

## Files
- PROOF.md: the proof.
- check/thmB_exec.c: executes the proof (Theorem B) as an algorithm on every small ABMT, asserting each step.
- check/coro_check.py: checks the corollary's reduction (2-product) on small k-majority tournaments, projecting every
  set Theorem B's alternatives allow.
- check/coro_indep.py: a second check of the corollary's reduction (2-product edges as in Fidler's Lemma 1; every
  subset C with C -> V* dominates T and every D with D -> V projects to a dominating set; the theorem's alternatives
  exist; four wrong-product negative controls).
- Authorship of the programs (PREREG item 2): check/thmB_exec.c, check/coro_check.py and the proof text were written by
  one session (lens binom-reprove of run 2026-11-30-2246); check/coro_indep.py was written by a different session
  (lens coro-indep, repair folder 2026-12-01-0102), from Fidler's definitions only, without reading the other programs.
- check/binom_table.py: C(2k-1,k) against a recomputation of Fidler's Theorem 2 function (his Table 1).
- papers/: Fidler 2011, ABKKW 2006, Ai-Yi 2026 (text extracted from the public PDFs; PDFs for the first two), and the
  text of the arXiv HTML page of Charikar-Ramakrishnan-Wang v3 (fetched 2026-12-01 with HTTP 200).
- status/: the two status pages as fetched.

## Credits
D. Fidler (2011): ABMTs, the domination scheme, the case skeleton, Lemma 1, Eq. (1). N. Alon, G. Brightwell,
H. A. Kierstead, A. V. Kostochka, P. Winkler (2006): the problem. The removal of the "+1" was found in this
workspace's run 2026-11-30-2246.
