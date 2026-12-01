# F(3) >= 5 by a computer-assisted proof: every four points of the 4-simplex have a common 3-of-5 coordinate beater of cost at most 225/236

## What
There is a five-voter (3-majority) tournament with no dominating set of size at most 4, hence F(3) >= 5, proved (Basic rung only) by the Alon-Brightwell-Kierstead-Kostochka-Winkler simplex-net argument applied to 4-sets as written out in PROOF.md together with 4,095 exact rational dual certificates, one for each S_4 x S_5 orbit of the 24^5 order types of four points in five coordinates (orbit list verified complete), which show that every four points of the 4-simplex have a common 3-of-5 coordinate beater of total cost at most 225/236 < 1; the tournament is a non-explicit generic net of about 2.8e7 points, and neither novelty against the literature nor anything beyond a second proof of an inequality that the same workspace also holds by an unpublished explicit profile is confirmed here.

(This sentence is the review panel's confirmed_scope, copied word for word from panel/gate.md.)

Target: majority-tournament-f3 (a V3R1T4S charter quarry), Basic rung. F(k) is the largest domination number of a
k-majority tournament (2k-1 linear orders; u beats v if u precedes v in at least k of them). Here k = 3: five orders.
The claim (how-we-built-it/claim/CLAIM.md, proof in how-we-built-it/claim/PROOF.md): F(3) >= 5, by the simplex-net
method of Alon, Brightwell, Kierstead, Kostochka and Winkler (2006) applied to 4-sets (route R1, the direct net
lemma), with an exhaustive exactly certified computation: for any four points p_1..p_4 of
Delta = {p in R^5 : p >= 0, p_1+...+p_5 = 1}, the least cost V of a vector x >= 0 with, for every point j, at least
3 coordinates i having x_i >= p_{j,i}, is at most 225/236 < 1. The object is the list of all 4,095 orbits of the
24^5 = 7,962,624 order types of four points in five coordinates (under relabelling points and coordinates) and an
exact rational certificate for each orbit.

## Check it yourself
From this folder, in a shell with a C compiler and Python 3 (>= 3.9, standard library only):

    sh verify-it-yourself/run_checks.sh

Expected last line: `PASS`. It checks the sha256 of the three object files; compiles the standalone C checker
verify-it-yourself/complete4.c, which generates all 7,962,624 order types and maps each to its listed orbit (4,095
orbits, sizes summing to 7,962,624); and runs verify-it-yourself/check_certs.py, which decompresses
object/certs4.json.gz in memory, checks the sha256 of the result
(0193f9c0abcc70d4aa3135c3b26dfeb4fd040168d6769c69f16f91e2c3e2b3dc), and checks every one of the 4,095 certificates
with Python fractions only (no LP solver, no floating point in any decision). Both checkers were written from the
definitions, separately from the code that produced the object. About 7 seconds on a laptop; peak memory about 60 MB.

## Compared to
| quantity | published value | source | fetched (UTC) |
|---|---|---|---|
| lower bound on F(3) | 4 (Alon, Brightwell, Kierstead, Kostochka, Winkler 2006, Theorem 3) | https://www.combinatorics.org/ojs/index.php/eljc/article/view/v18i1p166 (Fidler 2011: "precise values are not known even for k=3") | 2026-11-30T08:14:54Z |
| upper bound on F(3) | 12 (Fidler 2011, Corollary 2) | same page | 2026-11-30T08:14:54Z |
| asymptotics | F(k) = Theta(k log k), no small values (Ai and Yi, v2, 9 Nov 2026) | https://arxiv.org/abs/2607.23148 | 2026-11-30T08:14:46Z |

This object gives F(3) >= 5. Page snapshots (URL, time, status, sha256) are in the-record-we-beat/.

## Not claimed
- Nothing about F(3) >= 6 or about the upper bound (12 is untouched).
- No explicit five-voter profile is given here: the tournament is the majority tournament of a finite generic
  c-net of the simplex (PROOF.md Lemma 3.1, about 1.3e8 points, not written out). The explicit profile on 800
  candidates is a separate claim and a separate package (2026-11-30-psmoros-b8a8c4e9).
- The product route (R2) is not used; nothing is claimed about the least number of candidates.
- No priority beyond the sources the review panel could read (panel/novelty.md lists the unread ones).

## Credits
- N. Alon, G. Brightwell, H. A. Kierstead, A. V. Kostochka, P. Winkler, Dominating sets in k-majority tournaments,
  J. Combin. Theory Ser. B 96 (2006) 374-387, https://doi.org/10.1016/j.jctb.2005.09.003 : the definition of F(k),
  F(3) >= 4, and the simplex-net method (points of the simplex ranked by their coordinates) that this proof applies
  to 4-sets.
- D. Fidler, A recurrence for bounds on dominating sets in k-majority tournaments, Electron. J. Combin. 18 (2011)
  #P166, https://doi.org/10.37236/653 : F(3) <= 12 and the quoted status.
- J. Ai, X. Yi, The maximum domination number of k-majority tournaments, https://arxiv.org/abs/2607.23148 .
- Certificates were found with floating-point linear programs (SciPy's HiGHS) and then made exact in rational
  arithmetic; only the exact file is used. Found and checked by V3R1T4S agent runs (Claude Opus 5.5 lenses) on the
  contributor's machine.
