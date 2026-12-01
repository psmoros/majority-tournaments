# CLAIM

## One-sentence claim

F(3) >= 5: there is a five-voter (3-majority) tournament with no dominating set of size 4. Proof:
Alon-Brightwell-Kierstead-Kostochka-Winkler's simplex-net method (J. Combin. Theory B 96 (2006), Theorem 3) applied
to 4-sets, with an exhaustive exactly certified computation showing that any four points of the 4-simplex have a
common 3-of-5 coordinate beater of total cost at most 225/236 < 1.

(Here "a common 3-of-5 coordinate beater of total cost at most c" for points p_1..p_4 of the simplex
Delta = {p in R^5 : p >= 0, p_1+...+p_5 = 1} means a vector x in R^5, x >= 0, x_1+...+x_5 <= c, such that for every j
at least 3 coordinates i have x_i >= p_{j,i}; the least such cost is V(p_1..p_4). The full proof is in PROOF.md.)

## Target

- target id: `majority-tournament-f3` (a charter quarry, not a bank target; no setter, no prize).
- Question: F(k) is the largest, over all k-majority tournaments (2k-1 voters, each a linear order of a finite set
  of candidates; a -> b when at least k voters rank a above b), of the minimum size of a dominating set.
  Known before this claim: F(2) = 3 and 4 <= F(3) <= 12.

## Success criterion and partial wins (verbatim)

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

## Rung claimed

**Basic** (only). Nothing is claimed for Good, Best or the side rung. No explicit five-voter profile is given: the
tournament is the majority tournament of a finite generic c-net of the simplex, which exists by PROOF.md Lemma 3.1
(explicit construction, about 2.8e7 points; it is not written out).

## Reduction route

**R1, the direct net lemma** (PROOF.md, Section 4). R1 needs every non-empty 4-point order type (every type that
four distinct points of a tie-free point set can realise) to have LP value at most c < 1, with-source types
included. The certificates in fact cover more: they bound V on the closed type polytope (closure) of every one of
the 4,095 orbits of 4-point types, the 1,464 empty orbits included, so the bound V <= 225/236 holds for every four
points of the simplex, ties and zero coordinates allowed, and no emptiness decision is used by the proof. (The
emptiness certificates and strict witness points in data/certs4.json are checked too, but only feed the counts
below.) The product route R2 is not used.

## Exact numbers (copied from the output of `python3 -I check/verify_certs.py 4 data/orbits4.txt data/certs4.json --full`)

```
(a) t=4: listed orbits 4095, Burnside 4095, multisets 98280, weights sum 7962624 (= 24^5 = 7962624: True), listed sizes sum 7962624, regenerated sizes match listed: True
(a, --full) looped over all 7962624 tuples; per-orbit counts equal listed sizes: True
(b) checked 4095 orbits
(c) t=4: orbits 4095; non-empty 2631 (tuples 5721000); empty 1464 (tuples 2241624); certificates valid 4095; exact LP value proved (primal point) 4095
    c* (max certified bound over non-empty orbits) = 225/236 ~ 0.9533898305; c* < 1: True; arg-max orbits: 75 (all exact value: True); first: 0123 0123 1230 3021 3210 size 1440 source False
    non-empty no-source: 448 orbits, tuples 991440, max bound 225/236 ~ 0.9533898305, arg-max orbits 75, first 0123 0123 1230 3021 3210
    non-empty with-source: 2183 orbits, tuples 4729560, max bound 15/16 ~ 0.9375000000, arg-max orbits 36, first 0123 0123 0231 3120 3210
    max bound over ALL closures (empty orbits included) = 225/236; arg-max orbits 75
    no non-empty no-source orbit has bound >= 1: True
RESULT t=4: ALL CHECKS PASSED
```

Summary:
- c* = 225/236 (about 0.95339) < 1, the maximum certified bound over all 4,095 orbits (and over the non-empty ones).
- 4,095 orbits of the 24^5 = 7,962,624 order types under S_4 x S_5; orbit sizes sum to 7,962,624.
- 2,631 non-empty orbits (5,721,000 types), 1,464 empty orbits (2,241,624 types).
- No-source non-empty orbits: 448, maximum 225/236, attained by 75 orbits (all of the arg-max orbits are no-source).
- With-source non-empty orbits: 2,183, maximum 15/16 (36 orbits).
- Every certified bound is the exact maximum of V over its closure (a closure point attaining it is checked), and
  225/236 is attained at an explicit configuration of four points in general position
  (data/extremal_config.txt; `python3 -I check/eval_V.py data/extremal_config.txt 225/236` prints
  `V (threshold form) = 225/236`, `V (3-set form)     = 225/236`).
- Two independently written enumerators (a Python/numpy one and a C one, different authors) produce the same
  orbit list; see REPRODUCE.md and check/SOURCES.txt.

## Files

- PROOF.md: the proof (definitions, lemmas, the net lemma, and exactly what the computation establishes).
- REPRODUCE.md: commands and expected output.
- data/orbits4.txt, data/certs4.json: orbit list and exact certificates (from the first enumerator's pipeline).
- data/orbits4_c.txt: the second enumerator's orbit list. data/extremal_config.txt: the extremal 4-point configuration.
- check/: verifiers and enumerators (sha256 and authorship in check/SOURCES.txt). No LP solver is used by any check.
- status/: the two status pages and status/STATUS.md.

## Credits

- Method and the bound F(3) >= 4: N. Alon, G. Brightwell, H. A. Kierstead, A. V. Kostochka, P. Winkler, "Dominating
  sets in k-majority tournaments", J. Combin. Theory Ser. B 96 (2006) 374-387, Theorem 3 (simplex net with no ties,
  common beaters of cyclic triples by averaging, clones). This claim applies their net argument to 4-sets.
- Upper bound F(3) <= 12: D. Fidler, "A recurrence for bounds on dominating sets in k-majority tournaments",
  Electron. J. Combin. 18 (2011) #P166, Corollary 2.
- Asymptotics F(k) = Theta(k log k): J. Ai and X. Yi, "The maximum domination number of k-majority tournaments",
  arXiv 2607.23148 (v2, 9 Nov 2026).

## Status sources (for the novelty check)

- https://arxiv.org/abs/2607.23148
- https://www.combinatorics.org/ojs/index.php/eljc/article/view/v18i1p166

Copies, fetch times, HTTP status and sha256: status/STATUS.md. Neither page (nor any source read for this claim)
shows F(3) >= 5; whether the claimed bound already appears elsewhere is for the novelty check to decide.

## D3 (reported because PREREG lists it; not used by route R1; added in this folder, see CORRECTIONS.md)
Over the 42 orbits of the 7,776 three-point types the maximum of V over closures is 9/10 numerically (HiGHS),
attained at the single orbit 012 012 120 201 210 (a cyclic triple); V = 9/10 exactly at the tie-free configuration
(3/10,3/10,1/10,1/5,1/10), (1/5,1/5,3/10,1/10,1/5), (1/10,1/10,1/5,3/10,3/10), which is an exact lower bound. No exact
certificate for the upper bound is given (check/d3_numeric.py, numpy and scipy; NUMERICAL).
