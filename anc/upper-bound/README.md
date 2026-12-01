# Fidler's recursion without the "+1": F(k) <= C(2k-1,k) for every k, in particular F(3) <= 10 (written proof)

## What
PROOF.md contains a complete proof, which I re-derived step by step and found correct, that for all 1 <= t <= m every finite (t,m)-asymmetric bipartite majority tournament (A,B) in Fidler's sense (lists may coincide, sides may be empty) has at most C(m,t) vertices of A dominating B or at most C(m,t-1) vertices of B dominating A, hence that every finite k-majority tournament has a dominating set of at most C(2k-1,k) vertices for every k >= 1 and in particular F(3) <= 10, which meets the upper-bound form of the Best rung (F(3) <= 11, already banked by the workspace) and is below Fidler's published 12, while for k >= 5 the bound is weaker than what Charikar-Ramakrishnan-Wang's Remark 1 implies; the finite programs test the proof's steps only for |V| <= 5 and the corollary's reduction only for n <= 6, the second program's separate authorship is attested and not verified here, and novelty and the breaker condition are judged separately.

(This sentence is the review panel's confirmed_scope, copied word for word from panel/gate.md.)

Target: majority-tournament-f3 (a V3R1T4S charter quarry). F(k) is the largest domination number of a k-majority
tournament (2k-1 linear orders of the vertices; u beats v if u precedes v in at least k of them). The claim is the
upper bound F(3) <= 10, obtained from a general theorem.

The object is the proof, object/PROOF.md (byte for byte the claim's proof file). Theorem B (PROVED-HERE): for all
1 <= t <= m, every (t,m)-asymmetric bipartite majority tournament (A,B) in the sense of Fidler (2011, Definition 1)
has at most C(m,t) vertices of A dominating B or at most C(m,t-1) vertices of B dominating A; that is, Fidler's
Proposition 1 holds with F*(t,m) = C(m,t), his recursion without the "+1". With Fidler's 2-product reduction
(Lemma 1 and Eq. (1), KNOWN) this gives F(k) <= C(2k-1,k): 3, 10, 35, 126, 462, 1716 for k = 2..7.
File paths named inside PROOF.md (papers/, check/, REPRODUCE.md) refer to the claim folder it was written in; the
claim's own programs are in how-we-built-it/ (third-party texts are not copied into this package).

## Check it yourself
From this folder, in a shell with a C compiler:

    sh verify-it-yourself/run_checks.sh

Expected last line: `PASS`. It checks the sha256 of object/PROOF.md, compiles the standalone checker
verify-it-yourself/abmt_check.c (written for this package from PROOF.md's statement and Fidler's Definitions 1-2,
sharing no code with the claim's programs) and executes the proof of Theorem B as an algorithm on every (2,3)-,
(2,4)- and (3,4)-ABMT with |V| <= 5 (L1 = identity, the other lists every multiset of permutations, every split
(A,B): 237,302 + 9,489,746 + 9,489,746 ABMTs), asserting every step: the scheme maxima, the exhaustive case split,
the edge identity of each inner ABMT, Lemma M by exhausting every candidate witness, that the inner ABMT never
returns the excluded alternative (the maximality contradiction), and the cover and Pascal size bounds. It also
checks the corollary's 2-product reduction on every 2-majority and 3-majority tournament with at most 5 vertices
(7,585 and 9,096,312 tournaments), and three negative controls that must fail. About 30 seconds on a laptop; memory
is negligible. The finite checks test the deduction on small instances; they are not the proof.

## Compared to
| quantity | published value | source | fetched (UTC) |
|---|---|---|---|
| upper bound on F(3) | 12 (Fidler 2011, Corollary 2; Table 1: 3, 12, 44, 160, 587, 2177 for k = 2..7) | https://www.combinatorics.org/ojs/index.php/eljc/article/view/v18i1p166 | 2026-11-30T22:51:28Z (re-fetched 2026-12-01T01:16:20Z) |
| upper bounds on F(k), k = 3..7 | 37, 73, 122, 183, 257 (implied by Charikar-Ramakrishnan-Wang, Remark 1, with 2k-1 voters) | https://arxiv.org/abs/2504.20372 (v3) | read from the paper text (the-record-we-beat/record.md) |

This proof gives F(3) <= 10 (published: 12) and F(4) <= 35 (published: 44). Stated plainly: it is the smallest
explicit bound known to the review panel only at k = 3 and k = 4. For k >= 5 the bound implied by
Charikar-Ramakrishnan-Wang is smaller (122 < 126 at k = 5, 183 < 462, 257 < 1716). At k = 1 and k = 2 it equals the
known exact values 1 and 3. The page snapshot (URL, time, status, sha256) is in the-record-we-beat/.

## Not claimed
- No improvement for k >= 5: there C(2k-1,k) is larger than the bound implied by Charikar-Ramakrishnan-Wang.
- Nothing about lower bounds on F(3) or F(k) (published: F(3) >= 4, ABKKW).
- The exhaustive tests (verify-it-yourself/, how-we-built-it/) test the proof's steps only for |V| <= 5 and the
  corollary's reduction only for small n; they are evidence about the deduction, not the proof. The theorem rests on
  the written proof.
- The separate authorship of the claim's second reduction program (how-we-built-it/check/coro_indep.py) is attested
  by the run's records, not verified by the panel.
- No priority beyond the sources the review panel could read (panel/novelty.md lists what it read and what stayed
  unread).

## Credits
- D. Fidler, A recurrence for bounds on dominating sets in k-majority tournaments, Electron. J. Combin. 18 (2011)
  #P166, https://doi.org/10.37236/653 (https://www.combinatorics.org/ojs/index.php/eljc/article/view/v18i1p166):
  ABMTs (Definition 1), the domination scheme (Definition 2), Proposition 1, the case skeleton of Theorem 1, the
  2-product (Lemma 1), Eq. (1), F(3) <= 12 (Corollary 2) and Table 1. Everything except the removal of the "+1" is
  his. The paper is cited, not copied.
- N. Alon, G. Brightwell, H. A. Kierstead, A. V. Kostochka, P. Winkler, Dominating sets in k-majority tournaments,
  J. Combin. Theory Ser. B 96 (2006) 374-387, https://doi.org/10.1016/j.jctb.2005.09.003 : the problem, the
  definition of F(k), F(2) = 3, F(3) >= 4 and F(k) = O(k log k).
- M. Charikar, P. Ramakrishnan, K. Wang, Approximately dominating sets in elections, https://arxiv.org/abs/2504.20372
  (v3), Remark 1: the comparison bounds for k >= 3.
- Proof found, written and checked by V3R1T4S agent runs (Claude Opus 5.5 lenses; review panel as named in
  panel/gate.md) on the contributor's machine.
