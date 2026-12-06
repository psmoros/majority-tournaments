# PROOF: a 19-voter 10-majority tournament with property S_7; hence F(10) >= 8, and F(k) >= 8 for every k >= 10

This file is the full written proof behind Theorem 1.5 of the note (version 0.2), in the form in which it was produced
and reviewed in the author's automated workflow; only the header, the labels of origin and the notes at the end were
edited for this archive. It is the F(8) >= 7 proof (../f8-lower/PROOF.md) moved from (k, t, D, delta) = (8, 6, 15, 7/4)
to (k, t, D, delta) = (10, 7, 19, 1299/700): Sections 0, 2, 3 and 6 are the same as there, and Sections 1, 4, 5, 7
and 8 are rewritten for t = 7. The note (Sections 5-7) presents the same proof in a shorter and more uniform notation;
a concordance is given at the end. File names below (check/...) are relative to the folder holding this file.

Labels. **PROVED-HERE**: proved in full in this file. **KNOWN**: from the literature, cited exactly and used only where
it applies verbatim (every KNOWN step used below is also written out and proved here). Four PROVED-HERE steps are
finite computations (tagged "finite step"); this file proves each reduction from the continuum to the finite check,
and each check is complete (no sampling, no cap) and decided in exact integer or rational arithmetic:
- (F1) the case inequality C(4, 43/25) of Lemma C (10 cases x 2000 cells; check/cfail.py, Python fractions only). This
  is the finite step (F1) of the F(8) >= 7 proof (it does not depend on k or t) and is re-run here;
- (F2) FP*(5, 599/700) with two further rows, (F3) FP*(6, 599/700) with one further row and (F4) FP*(7, 599/700) of
  Section 4 (every block structure, every doubly lexical nonsingular row set, every cap vector, every choice of further
  rows; check/fpNx.c). For every instance a convex combination of allowed sets is proposed by a floating-point simplex
  and then verified in exact integer arithmetic (Lemma 4.6); the floating-point output is never used without that
  verification.
(F2)-(F4) are re-decided by a second program written separately (check/second/; see README.md).

Places where (k, t, D) = (10, 7, 19) and delta = 1299/700 enter, and what changes against the F(8) >= 7 proof:
1. Section 1: c_7 = 2 * 7 * 10/(19 * 8) = 35/38 and D(t+1) = 152 is even. Lemma 2 (FR <= c_7) is used; the strict
   Lemma 2' of the F(8) >= 7 proof is NOT available (Borda-balanced types have FR = 35/38 exactly, Remark B), so the
   strictness is carried by delta: this argument (PS-W(7, delta) with Lemma 2) gives S_7 at k = 10 if delta < 13/7,
   and delta = 1299/700 = 13/7 - 1/700.
2. Theorem Q''' (Section 2) is stated for general t and is used at t = 7.
3. Lemma W and Lemma C (Section 3) are stated for general t; they are used at t = 4 with tau = 43/25 (for families
   with at most 4 pseudo-items), exactly as in the F(8) >= 7 proof.
4. Section 4: PS-W(7, 1299/700) from W(4, 43/25), FP*(5, 599/700) (two further rows), FP*(6, 599/700) (one further row)
   and FP*(7, 599/700), by an induction on the number of pseudo-items; theta = 599/700 < 1, so tight rows satisfy
   1 <= c_j <= |G_j| - 1 exactly as at t = 6. The orbit enumeration is a different one (doubly lexical matrices with a
   leaf filter, Lemma 4.5), with a proof that no orbit is missed.
5. Section 5: Lemma 4 at (10, 7) with explicit kappa = 15199/1400 and beta = 15199/15200 (no maximum over types).
6. Lemmas 5 and 6 (Section 6) are used with D = 19 and m = 7; |A| >= 19 >= 7 in Lemma 0.4.

Credits. Simplex-net method: N. Alon, G. Brightwell, H. A. Kierstead, A. V. Kostochka and P. Winkler (ABKKW),
"Dominating sets in k-majority tournaments", J. Combin. Theory Ser. B 96 (2006) 374-387, proof of Theorem 3.
Monotonicity of F: J. Ai and X. Yi, arXiv:2607.23148v2, Section 5, proof of Theorem 1.1 (also v1, proof of
Corollary 2); Ai-Yi v1 Corollary 2 gives F(10) >= 5, the bound published before. The inequality FR <= c_t (Lemma 2)
and the template of rounding a fractional choice while matching its marginals: Y. Lin, S. Qin, K. Wang and L. Xia,
"Winning in the Limit: Average-Case Committee Selection with Many Candidates", arXiv:2602.04815v1 (4 Feb 2026), proof
of Lemma 4.6 (statement in Section 4, proof in Section 4.1 "Skipped Proofs of Lemmas 4.5 to 4.7"): for k score
vectors over n voters, D_{i,j} is the number of voters v with beta_{i,v} <= beta_{j,v}, so that D_{i,i} = n and
D_{i,j} + D_{j,i} >= n; "By the minimax theorem" the best mixed choice x satisfies min_i sum_j x_j D_{i,j} >=
((k+1)/(2k)) n; this is Lemma 2's inequality with their (k, n, D) our (t, D, A). The same proof contains the
marginal-matching template (each voter independently takes vector beta_i with probability x_i, so the marginals are
x) that step (e) of Theorem Q''' follows; here the marginals Pr[J_i = j] = u_j are obtained with a dependent law and a
deterministic loss. The vertex lemma (basic-solution count for a product of simplices cut by t equations) and the
quantile coupling of Lemma 4.2 are standard tools, re-proved here; no originality is claimed for them.

---------------------------------------------------------------------------------------------------------------------

## 0. Definitions

Fix k >= 1 and D = 2k - 1.

**Definition 0.1** [KNOWN, definition: ABKKW, Section 1].
D linear orders on a finite set W realise the tournament on W in which u -> v ("u beats v") iff u lies above v in at
least k of the orders; a tournament is a k-majority tournament if it is realised by some set of 2k - 1 linear orders.
For u != v the two counts sum to D = 2k - 1, so exactly one of u -> v, v -> u holds.

**Definition 0.2** [KNOWN, definition: ABKKW, Section 1].
A set X of vertices is dominating if every vertex outside X is beaten by some member of X; gamma(T) is the least size
of a dominating set of T; F(k) is the supremum of gamma(T) over all k-majority tournaments T. A single k-majority
tournament T gives F(k) >= gamma(T).

**Definition 0.3** (property S_m) [KNOWN, definition: ABKKW, Section 1]. T has S_m
if every m-set U of vertices has some z not in U with z -> u for every u in U.

**Lemma 0.4** [PROVED-HERE; it is also the remark at the beginning of Section 3 of the note]. If T is a tournament on a finite nonempty set W,
|W| >= m >= 1 and T has S_m, then gamma(T) >= m + 1.

*Proof (re-proved, so the citation is not load-bearing).* Let U be a set of at most m vertices. If U is empty it is
not dominating (W is nonempty). Otherwise extend U to an m-set U' (possible as |W| >= m); S_m gives z not in U' with
z -> u' for every u' in U'. Then z is not in U, and no u in U has u -> z (exactly one of u -> z, z -> u holds for
u != z), so U is not dominating (Definition 0.2). Hence every dominating set has at least m + 1 vertices. QED

**Lemma 0.5 (an order and its reverse)** [KNOWN: Ai-Yi arXiv:2607.23148v2, Section 5, proof of Theorem 1.1: "we can
increase the number of orders by two without changing any margin by appending an order and its reverse, so F is
nondecreasing"; the same step is in the proof of Corollary 2 of v1. PROVED-HERE as
well]. If 2k - 1 orders realise T as a k-majority tournament, then these orders together with any linear order sigma
on W and its reverse realise T as a (k+1)-majority tournament. Hence F(k+1) >= F(k), and F(k') >= F(k) for k' >= k.

*Proof.* There are 2k + 1 = 2(k+1) - 1 orders. For u != v let c(u,v) be the number of the original orders with u above
v. Exactly one of sigma, reverse(sigma) puts u above v, so the new count is c(u,v) + 1, and c(u,v) + 1 >= k + 1 iff
c(u,v) >= k: the same arcs. Every k-majority tournament is therefore a (k+1)-majority tournament, so the supremum
defining F(k+1) is over a larger family. QED

**Types, closures** [definitions]. A (strict) type of t points in D coordinates is s = (s_1, ..., s_D), each s_i a
linear order of the labels {1, ..., t}; r_{j,i} in {1, ..., t} is the rank of point j in coordinate i (1 = lowest).
The closure of s is
  K_s = { p = (p_1, ..., p_t), p_j in R^D : p_j >= 0, sum_i p_{j,i} = 1, and p_{j,i} <= p_{j',i} whenever r_{j,i} < r_{j',i} }
(t points of the simplex Delta_D = {x in R^D : x >= 0, sum x = 1} whose coordinates obey the orders s, ties allowed).
For p in K_s,
  X(p) = { x in R^D : x >= 0 and, for every j, |{i : x_i >= p_{j,i}}| >= k }.

**Matrix A, Borda scores, FR** [definitions]. A_{j,j'} = #{i : r_{j',i} >= r_{j,i}} (coordinates in which j' is
weakly above j); B_j = sum_i r_{j,i} (Borda score of j); FR(s) = inf{ 1^T u : u in R^t, u >= 0, A u >= k 1 };
c_t = 2tk/(D(t+1)). s is *Borda-balanced* if B_j = D(t+1)/2 for every j.

**Selections** [definitions]. A selection is J = (J_1, ..., J_D) with J_i in {none} u {1, ..., t}. It is
*admissible* if every point j is weakly below J_i (that is, J_i != none and r_{J_i,i} >= r_{j,i}) in at least k
coordinates i.

**Basic facts used without proof.** (EVT) A continuous real function on a nonempty closed and bounded subset of R^n
attains its minimum (extreme value theorem of real analysis). (BW) Every bounded sequence in R^n has a convergent
subsequence (Bolzano-Weierstrass). (DIM) A system of e homogeneous linear equations in n unknowns with n > e has a
nonzero solution (linear algebra). These three standard facts are used by name, without a
textbook reference.

**Lemma S (separation)** [PROVED-HERE, from (EVT)]. Let C be a nonempty, closed, convex subset of R^n and w a point
of R^n not in C. Then there is a in R^n with a . w > sup_{c in C} a . c.

*Proof.* Pick c_1 in C and put R = |c_1 - w|. The set C_R = {c in C : |c - w| <= R} is nonempty (it contains c_1),
closed and bounded, so by (EVT) the function c -> |c - w|^2 attains its minimum on C_R at some c_0; points of C
outside C_R are at distance > R >= |c_0 - w| from w, so |c - w| >= |c_0 - w| for every c in C. Put a = w - c_0;
a != 0 because w is not in C. For c in C and 0 < lambda <= 1 the point c_0 + lambda (c - c_0) lies in C (convexity),
so |a - lambda (c - c_0)|^2 >= |a|^2, that is, -2 lambda a . (c - c_0) + lambda^2 |c - c_0|^2 >= 0. Dividing by
lambda and letting lambda -> 0 gives a . (c - c_0) <= 0. Hence a . c <= a . c_0 = a . w - |a|^2 for every c in C,
and sup_{c in C} a . c <= a . w - |a|^2 < a . w. QED

**Closed sets used with Lemma S** [PROVED-HERE]. (i) For a finite set E = {e_1, ..., e_M} of R^n, conv(E) is the image
of the simplex Delta_M = {lambda in R^M : lambda >= 0, sum lambda = 1} under the linear map
lambda -> sum_m lambda_m e_m; Delta_M is closed and bounded, so a convergent sequence in conv(E), written as images of
lambda^(r) in Delta_M, has (by (BW)) a subsequence with lambda^(r) -> lambda in Delta_M, and its limit is the image of
lambda: conv(E) is closed (and convex, nonempty).
(ii) For a real t x t matrix A, the set C_A = {A x - z : x in Delta_t, z in R^t, z >= 0} is nonempty and convex (the
image of the convex set Delta_t x R^t_{>=0} under a linear map) and closed: if A x^(r) - z^(r) -> w, pass by (BW) to a
subsequence with x^(r) -> x in Delta_t; then z^(r) = A x^(r) - (A x^(r) - z^(r)) -> A x - w, a limit of vectors
>= 0, so z := A x - w >= 0 and w = A x - z is in C_A.

**Vertices; Lemma P** [definition; Lemma P PROVED-HERE]. A point v of a set Q is a *vertex* (extreme point) of Q if it
is not the midpoint of two distinct points of Q. Lemma P: let Q = {x in R^n : a_l . x <= b_l for l = 1, ..., L} be
bounded (equations are written as two inequalities). Then every point of Q is a convex combination of finitely many
vertices of Q.

*Proof.* For x in Q let I(x) = {l : a_l . x = b_l} and N(x) = {d in R^n : a_l . d = 0 for every l in I(x)}; induct on
dim N(x). If N(x) = {0}, x is a vertex: if x = (y + z)/2 with y, z in Q, then for l in I(x), a_l . y <= b_l,
a_l . z <= b_l and their average is b_l, so a_l . y = a_l . z = b_l; hence y - z is in N(x) = {0} and y = z. If
N(x) contains some d != 0, let Lambda = {lambda >= 0 : x + lambda d in Q}. It contains every small lambda > 0 (the
inequalities in I(x) stay equalities along d, the finitely many others are strict at x), it is bounded (Q is bounded,
d != 0) and closed (Q is closed); let lambda_+ = max Lambda > 0 and y = x + lambda_+ d. Some l not in I(x) is in I(y):
otherwise every inequality not in I(x) would be strict at y, every one in I(x) an equality along d, and
y + epsilon d would lie in Q for small epsilon > 0, contradicting maximality. For that l, a_l . x < b_l = a_l . y, so
a_l . d != 0; since I(y) contains I(x) and l, N(y) is contained in N(x) and misses d, so dim N(y) < dim N(x). In the
same way (with -d) z = x - lambda_- d in Q with lambda_- > 0 and dim N(z) < dim N(x). Then
x = (lambda_- y + lambda_+ z)/(lambda_+ + lambda_-) is a convex combination of y and z, each a convex combination of
finitely many vertices of Q by induction, so x is one as well. QED

**Relative-interior step** [PROVED-HERE, from (DIM); used in step (c) of Theorem Q''' below]. Let
G = prod_{i in I} Delta(S_i) be a product of simplices on finite level sets S_i (|S_i| >= 1), let w be a point of G with
w_i(q) > 0 for every i and every q in S_i,
and let H be the set of points of G satisfying e given linear equations, with w in H. If dim G = sum_i (|S_i| - 1) > e,
then w is not a vertex of H. *Proof.* Consider vectors d supported on the S_i (sum_i |S_i| unknowns) with zero sum in
every block (|I| homogeneous equations) and satisfying the homogeneous parts of the e given equations. As
sum_i |S_i| - |I| - e = dim G - e >= 1, (DIM) gives such a d != 0; w + lambda d satisfies the e equations for every
real lambda. As every w_i(q) with q in S_i is positive, w + lambda d and w - lambda d lie in G (hence in H) for
small lambda > 0, and w is their midpoint. QED


---------------------------------------------------------------------------------------------------------------------

## 1. Algebra of A and the Borda bound

**Lemma 1** [PROVED-HERE]. For a strict type s: (i) A_{j,j} = D; (ii) A_{j,j'} + A_{j',j} = D for j != j';
(iii) sum_j A_{j,j'} = B_{j'} for every j'; (iv) sum_j B_j = D t(t+1)/2.

*Proof.* (i) r_{j,i} >= r_{j,i} in all D coordinates. (ii) For j != j' and each i exactly one of r_{j',i} > r_{j,i},
r_{j,i} > r_{j',i} holds (s_i is a strict order), so each coordinate is counted in exactly one of A_{j,j'}, A_{j',j}.
(iii) sum_j A_{j,j'} = sum_i #{j : r_{j,i} <= r_{j',i}} = sum_i r_{j',i}, since the ranks in coordinate i are
1, ..., t, each taken by exactly one point. (iv) Each coordinate contributes 1 + ... + t = t(t+1)/2. QED

[PROVED-HERE, from Lemma 1 (i), (ii)] So A + A^T = D (J + I), with J the all-ones t x t matrix, and for y in R^t:
y^T A y = (1/2) y^T (A + A^T) y = (D/2) ((1^T y)^2 + |y|^2).

**Cauchy-Schwarz form used** [PROVED-HERE]. For y in R^t with 1^T y = S: |y|^2 >= S^2/t, with equality iff
y = (S/t) 1. Indeed 0 <= sum_j (y_j - S/t)^2 = |y|^2 - 2S^2/t + S^2/t = |y|^2 - S^2/t.

**Lemma 2 (Borda bound)** [the inequality is KNOWN: Lin-Qin-Wang-Xia arXiv:2602.04815v1, proof of Lemma 4.6 (the
matrix D and the minimax argument, see Credits); re-proved here from Lemma S, without the minimax theorem or LP
duality]. Let s be a strict type of t >= 1 points in D coordinates, 1 <= k <= D, A its matrix and V = D(t+1)/(2t).
Then there is x in Delta_t with A x >= V 1. Consequently u = (k/V) x satisfies u >= 0, A u >= k 1 and
1^T u = k/V = c_t; so FR(s) <= c_t.

*Proof.* Suppose no such x exists. Then V 1 is not in the set C_A = {A x - z : x in Delta_t, z >= 0} (if
V 1 = A x - z with z >= 0 then A x >= V 1). C_A is nonempty, closed and convex (closed sets (ii) above), so Lemma S
gives a in R^t with a . (V 1) > sup_{w in C_A} a . w. If some a_j < 0, then for any x in Delta_t the points
w = A x - lambda e_j (lambda >= 0) of C_A have a . w = a . A x - lambda a_j -> +infinity, which is impossible; so
a >= 0. Also a != 0 (a = 0 would give 0 > 0). Put y = a/(1^T a); then y is in Delta_t and, dividing by 1^T a > 0,
V = y . (V 1) > y . (A x) = y^T A x for every x in Delta_t. Take x = y. By the identity after Lemma 1 and the
Cauchy-Schwarz form (1^T y = 1),
  y^T A y = (D/2)(1 + |y|^2) >= (D/2)(1 + 1/t) = D(t+1)/(2t) = V,
a contradiction. So x exists. Then u = (k/V) x >= 0, A u = (k/V) A x >= k 1 and 1^T u = k/V = 2tk/(D(t+1)) = c_t. QED


**Remark B (Borda-balanced types attain c_t; why delta carries the strictness at (10,7))** [PROVED-HERE, from Lemma 1
and Lemma 2; used only to explain the choice of delta]. If s is Borda-balanced, then FR(s) = c_t. *Proof.* Lemma 2
gives FR(s) <= c_t. Put y = (1/(tV)) 1 with V = D(t+1)/(2t). By Lemma 1 (iii), (A^T y)_{j'} = B_{j'}/(tV) =
(D(t+1)/2)/(D(t+1)/2) = 1 for every j'. For every u >= 0 with A u >= k 1: 1^T u = sum_{j'} (A^T y)_{j'} u_{j'} =
y^T A u >= k 1^T y = k/V = c_t. So FR(s) >= c_t. QED
At (k, t, D) = (10, 7, 19), D(t+1) = 152 is even and Borda-balanced types exist: check/frrand7.py builds 100 of them
(one triple of orders whose ranks sum to 12 at every point plus 8 pairs of an order and its reverse; the program
asserts that every Borda score equals 76) and finds FR = 35/38 for each, with exact primal and dual certificates
(check/expected/out_frrand7_k10.txt: "100 Borda-balanced types (rank sums all 76), failures 0, max FR 35/38, number
with FR = c_7: 100"). So the strict inequality FR < c_t of Lemma 2' of the F(8) >= 7 proof fails at (10, 7), and
Lemma 4 below uses only Lemma 2 (FR <= c_7) together with delta < 13/7. On 1000 random strict (10,7) types the same
program finds no value above 35/38, the largest being 62991760/68906141 = 0.914168 (NUMERICAL evidence, not a proof
step; Lemma 2 is the proof).


---------------------------------------------------------------------------------------------------------------------

## 2. Theorem Q''' (rounding through the point-specific property PS-W)

**Families, pseudo-items, outcomes, cut sets, deficits** [definitions]. A *family* is (v_i)_{i in F},
F a finite index set, each v_i a probability vector on a finite set of s_i >= 2 real levels
l_{i,1} < ... < l_{i,s_i} with weights w_{i,m} = v_i(l_{i,m}) > 0. Put T_{i,m} = sum_{m' >= m} w_{i,m'} for
1 <= m <= s_i + 1 (so 1 = T_{i,1} > T_{i,2} > ... > T_{i,s_i} > T_{i,s_i+1} = 0) and u_{i,m} = 1 - T_{i,m} (the
*loss probabilities*; they carry two indices and are not the vector u of Theorem Q'''). The
*pseudo-items* of block i are the pairs (i,m) with 2 <= m <= s_i; N = sum_{i in F} (s_i - 1) is their number. An
*outcome* is p = (p_i)_{i in F} with 1 <= p_i <= s_i (level l_{i,p_i} in block i). A *cut set* is a set G of
pseudo-items containing at most one pseudo-item of each block. For an outcome p and a cut set G,
  D_G(p) = sum_{(i,m) in G} (T_{i,m} - 1[p_i >= m])      (D_G = 0 for G empty).

**PS-W(t, delta)** [definition]. For every family with N <= t and every t cut sets G_1, ..., G_t (not
necessarily distinct, possibly empty) there is a finitely supported probability law on outcomes p with
Pr[p_i = m] = w_{i,m} for every i in F and 1 <= m <= s_i, such that every p in its support has D_{G_j}(p) <= delta for
j = 1, ..., t. (F empty: the empty outcome.)

**Theorem Q'''** [PROVED-HERE, using Lemma P; it is Theorem Q''' of the F(8) >= 7 proof, stated there for
general t]. Let s be a strict type of t >= 1 points in D >= 1 coordinates, 1 <= k <= D, and A as in Section 0.
Let delta >= 0 be such that PS-W(t, delta) holds, let kappa > k - 1 + delta, and let u in R^t with u >= 0, sum u <= 1
and A u >= kappa 1. Then there is a finitely supported probability law on admissible selections J with
Pr[J_i = j] = u_j for every coordinate i and point j. Consequently, for every p in K_s, X(p) contains a vector of
coordinate sum at most sum u.

*Proof.*
- (a) *Encoding.* Block i is a probability vector x_i on the levels {0, 1, ..., t} (level 0 = none; level q >= 1 = the
  point of rank q in coordinate i, which is unique as s_i is strict). X is the product of the D simplices. For a point
  j put S_j(x) = sum_i x_i({levels >= r_{j,i}}), a linear function of x. On an integral x (a selection J) S_j(J)
  counts the coordinates i with J_i != none and r_{J_i,i} >= r_{j,i} (level 0 is never counted because r_{j,i} >= 1);
  so J is admissible iff S_j(J) >= k for every j.
  Let x0 have block i equal to: weight 1 - sum u at level 0 and weight u_j at the level r_{j,i} of each point j. This
  is a probability vector because u >= 0 and sum u <= 1. Then
  S_j(x0) = sum_i sum_{j' : r_{j',i} >= r_{j,i}} u_{j'} = sum_{j'} A_{j,j'} u_{j'} = (A u)_j >= kappa.
- (b) *Polytope Q.* Q = { x in X : S_j(x) = S_j(x0) for j = 1, ..., t } is bounded, given by finitely many linear
  equations and inequalities, and contains x0; by Lemma P, x0 = sum_v alpha_v v, a convex combination (alpha_v >= 0,
  sum 1) of finitely many vertices v of Q.
- (c) *Vertex lemma.* For a vertex v of Q let s_i = |supp v_i|. Then sum_i (s_i - 1) <= t.
  Apply the relative-interior step with G = prod_i Delta(supp v_i), w = v and the t equations S_j(x) = S_j(x0): the
  set H of points of G satisfying them is contained in Q and contains v, so if sum_i (s_i - 1) > t then v is the
  midpoint of two distinct points of Q, contradicting that v is a vertex of Q.
- (d) *Rounding one vertex v.* Let F = {i : s_i >= 2}. If F is empty, v is a selection with
  S_j(v) = S_j(x0) >= kappa > k - 1 + delta >= k - 1 for every j; S_j(v) is an integer, so S_j(v) >= k: v is
  admissible; use it. Otherwise:
  - (d1) *The family and the cut sets of v.* For i in F list supp v_i (a set of levels in {0, 1, ..., t}) as
    l_{i,1} < ... < l_{i,s_i} with weights w_{i,m} = v_i(l_{i,m}) > 0. Then (v_i)_{i in F} is a family in the sense
    above, with N = sum_{i in F} (s_i - 1) = sum_i (s_i - 1) <= t by (c) (blocks outside F have s_i - 1 = 0). For a
    point j let G_j be the set of pairs (i, m_j(i)) over the i in F with l_{i,1} < r_{j,i} <= l_{i,s_i}, where
    m_j(i) = min{m : l_{i,m} >= r_{j,i}}; then 2 <= m_j(i) <= s_i, so (i, m_j(i)) is a pseudo-item, and G_j contains
    at most one pseudo-item of each block: G_j is a cut set.
  - (d2) *Exact deficit.* For an outcome p let xhat(p) be the selection with level l_{i,p_i} in block i (i in F) and
    the unique level of v_i in each block i not in F. Then S_j(xhat(p)) = S_j(v) - D_{G_j}(p) for every point j.
    Indeed S_j(xhat(p)) - S_j(v) = sum_{i in F} (1[l_{i,p_i} >= r_{j,i}] - v_i({levels >= r_{j,i}})), as blocks
    outside F agree. Fix i in F. If r_{j,i} <= l_{i,1}, both terms are 1 (every level of v_i is >= r_{j,i}). If
    r_{j,i} > l_{i,s_i}, both terms are 0. Otherwise m = m_j(i) satisfies l_{i,m-1} < r_{j,i} <= l_{i,m}, so
    l_{i,p_i} >= r_{j,i} iff p_i >= m, and v_i({levels >= r_{j,i}}) = sum_{m' >= m} w_{i,m'} = T_{i,m}; the term is
    1[p_i >= m] - T_{i,m}, which is minus the summand of D_{G_j}(p) at (i, m) in G_j. These three cases are
    exhaustive, and the third occurs exactly for the blocks met by G_j.
  - (d3) *Rounding by PS-W.* PS-W(t, delta), applied to the family (v_i)_{i in F} and the t cut sets G_1, ..., G_t,
    gives a finitely supported law of outcomes p with Pr[p_i = m] = w_{i,m} and D_{G_j}(p) <= delta for every j and
    every p in its support.
  - (d4) *Admissibility.* For every p in the support and every j, by (d2) and S_j(v) = S_j(x0) >= kappa (v is in Q):
    S_j(xhat(p)) = S_j(v) - D_{G_j}(p) >= kappa - delta > k - 1. S_j(xhat(p)) is an integer, so it is >= k for every
    j: every outcome xhat(p) is an admissible selection.
  - (d5) *Marginals.* Under the law of (d3), block i of xhat(p) (i in F) is at level l_{i,m} with probability
    w_{i,m} = v_i(l_{i,m}), i.e. it has the law v_i; blocks outside F are fixed at the unique level of v_i. So block i
    of xhat(p) has law v_i for every i.
- (e) *Mixing.* Choose the vertex v with probability alpha_v and round it as in (d). Block i then has the law
  sum_v alpha_v v_i = x0_i, i.e. Pr[J_i = j] = x0_i(level r_{j,i}) = u_j. The law is finitely supported (finitely many
  vertices v, and for each a finitely supported law from (d3) or the single selection v), and every outcome is
  admissible by (d) and (d4).
- (f) *Beater vectors.* Let p be in K_s. For a selection J put x_i = p_{J_i,i} (x_i = 0 if J_i = none). If J is
  admissible, then for each j and each of the >= k coordinates i in which J_i is weakly above j, either J_i = j or
  r_{J_i,i} > r_{j,i}, and in both cases x_i = p_{J_i,i} >= p_{j,i} (definition of K_s); also x >= 0; so x is in X(p).
  Under the law of (e), E[sum_i x_i] = sum_i sum_j Pr[J_i = j] p_{j,i} = sum_j u_j sum_i p_{j,i} = sum_j u_j (each p_j
  is in Delta_D). A finitely supported law has an outcome with sum_i x_i <= E[sum_i x_i] = sum u. QED

Remark (comparison, not used). The earlier form of this theorem, with property W in place of PS-W, is the case in
which step (d) bounds every deficit by the potential Phi of Section 3; Remark L in Section 4 shows D_G(p) <= Phi(p) for every cut set G, so W(t, tau) implies
PS-W(t, tau), and PS-W keeps the credits that the bound by Phi throws away.

---------------------------------------------------------------------------------------------------------------------

## 3. Property W, Lemma W, and the bridge W(4, 43/25)

[This section is Section 3 of the F(8) >= 7 proof (../f8-lower/PROOF.md) word for word. W(4, 43/25) is a statement about families with at most 4 pseudo-items and
does not involve k or t, so Corollary W4 applies verbatim here. The section is reproduced so that every step is proved
in this file, and the finite step (F1) is re-run here.]

**Property W(t, tau)** [definition]. Let t >= 1 and tau >= 0. W(t, tau) holds if the following is true
for every finite index set F and every family (v_i)_{i in F} in which v_i is a probability vector on a finite set
supp v_i of s_i >= 2 real levels, every level of positive weight, with sum_{i in F} (s_i - 1) <= t. Put
phi_i(q) = v_i({levels > q}) for q in supp v_i and, for L = (L_i)_{i in F} with L_i in supp v_i,
Phi(L) = sum_{i in F} phi_i(L_i). Then there is a finitely supported probability law on such L with
Pr[L_i = q] = v_i(q) for every i in F and q in supp v_i, and Phi(L) <= tau for every L in its support.
(F empty: the empty L, with Phi = 0.)

**The functions e and Estar** [definitions]. For integers N >= 1, 1 <= q <= N, r = N + 1 - q (so r >= 1) and real g:
  e(N, q, g) = N/(2(N+1))                                     if g < q/(N+1),
  e(N, q, g) = (1 - g^2/q - (1-g)^2/r)/2                      if g >= q/(N+1);
  Estar(N, g) = max_{1 <= q <= N} e(N, q, g).
**C(t, tau)** [statement]: for every g in [0, 1), every integer N_I >= 1 and every nonempty finite multiset (N_j) of
positive integers with N_I + sum_j N_j <= t: (tau - g)^2 / N_I > sum_j Estar(N_j, g).

**Lemma W** [PROVED-HERE, using Lemma S; steps M1-M4]. If tau >= 1 and C(t, tau) holds, then
W(t, tau) holds.

*Proof.* Fix F and (v_i) as in W(t, tau). Write the levels of block i as l_{i,1} < ... < l_{i,s_i} with weights
w_{i,m} = v_i(l_{i,m}) > 0, and put T_{i,m} = sum_{m' >= m} w_{i,m'} (T_{i,s_i+1} = 0) and
pi_{i,m} = 1 - T_{i,m} = sum_{m' < m} w_{i,m'}. Then phi_i(l_{i,p}) = T_{i,p+1}. An outcome is p = (p_i)_{i in F} with
1 <= p_i <= s_i, meaning L_i = l_{i,p_i}. The *pseudo-items* of block i are (i,m), m = 2, ..., s_i, with weight
w_{i,m}; in total sum_i (s_i - 1) <= t of them. Item (i,m) is *selected* by p if m > p_i. The selected items of block
i are the top segment {m : p_i < m <= s_i}, and their total weight is T_{i,p_i+1} = phi_i(L_i); so Phi(p) is the total
weight of the selected items. Let S = {p : Phi(p) <= tau}. S is nonempty (p_i = s_i for all i gives Phi = 0) and
closed under raising levels (T_{i,p+1} is non-increasing in p).
- (M1) *Reduction to a covering condition.* For an outcome p let chi(p) in R^{sum_i s_i} have entries
  chi(p)_{i,m} = 1[p_i = m], and let w = (w_{i,m}). A law on S with marginals Pr[p_i = m] = w_{i,m} exists iff w is in
  conv{chi(p) : p in S} (a finitely supported law lambda on S has marginal vector sum_p lambda_p chi(p)). The set
  conv{chi(p) : p in S} is nonempty, closed and convex (closed sets (i) of Section 0; S is finite and nonempty), so by
  Lemma S, if w were not in it there would be c with c . w > max_{p in S} c . chi(p) = max_{p in S} sum_i c_{i,p_i}.
  So it suffices to show c . w <= max_{p in S} sum_i c_{i,p_i} for every real c = (c_{i,m}).
  Given c, let c'_{i,m} = max_{m' >= m} c_{i,m'}. Then c' >= c, so c' . w >= c . w. For p in S choose
  p'_i in {p_i, ..., s_i} with c_{i,p'_i} = c'_{i,p_i}; p' is in S (levels raised), and sum_i c'_{i,p_i} =
  sum_i c_{i,p'_i}. So max_S sum_i c'_{i,p_i} <= max_S sum_i c_{i,p_i}, and it suffices to prove the inequality for c'.
  c'_{i,m} is non-increasing in m; put gamma_{i,m} = c'_{i,m-1} - c'_{i,m} >= 0 (m = 2, ..., s_i). Then
  c'_{i,p} = c'_{i,s_i} + sum_{m > p} gamma_{i,m}, so
    c' . w = sum_i c'_{i,s_i} + sum_{i,m} gamma_{i,m} sum_{p < m} w_{i,p} = sum_i c'_{i,s_i} + sum_{i,m} gamma_{i,m} pi_{i,m},
    sum_i c'_{i,p_i} = sum_i c'_{i,s_i} + sum_{(i,m) selected by p} gamma_{i,m}.
  So it suffices to show: (*) for every gamma >= 0 on the pseudo-items there is p in S with
  gain(p) := sum_{(i,m) selected by p} gamma_{i,m} >= target := sum_{i,m} gamma_{i,m} pi_{i,m}.
- (M2) *Groups.* Fix gamma >= 0. In block i list the pseudo-items top-first (m = s_i, s_i - 1, ..., 2). For a set x
  of them put W_x = sum_{m in x} w_{i,m} > 0, gamma_x = sum_{m in x} gamma_{i,m} and density rho(x) = gamma_x / W_x.
  Split the list into groups greedily: the first group x_1 is the longest top segment of the list whose density is
  largest among all top segments; remove it and repeat on the rest. (a) Every top segment y of a group x (y is a
  nonempty initial part of x in the top-first order) has rho(y) <= rho(x): when x was chosen, y was a top segment of
  the remaining list. (b) Densities strictly decrease down the block: if the next group x' had rho(x') >= rho(x), then
  x u x' is a top segment of the list that remained when x was chosen, with density a weighted average of rho(x) and
  rho(x'), hence > rho(x) (contradicting maximality) or = rho(x) and longer than x (contradicting "longest").
  *Target bound.* For a group x of block i with lowest item m_a, put mu_x = sum_{m in x} w_{i,m} pi_{i,m}. Since
  pi_{i,m} = pi_{i,m_a} + sum_{m_a < m' <= m} (pi_{i,m'} - pi_{i,m'-1}) and pi_{i,m'} - pi_{i,m'-1} = w_{i,m'-1} >= 0,
    sum_{m in x} gamma_{i,m} pi_{i,m} = pi_{i,m_a} gamma_x + sum_{m' in x, m' > m_a} w_{i,m'-1} gamma(y_{m'}),
  where y_{m'} = {m in x : m >= m'} is a top segment of x. By (a), gamma(y_{m'}) <= rho(x) W(y_{m'}), and the same
  identity with w in place of gamma gives mu_x. Hence sum_{m in x} gamma_{i,m} pi_{i,m} <= rho(x) mu_x, and summing over
  all groups, target <= sum_x rho(x) mu_x.
- (M3) *First-fit with closure.* List all groups of all blocks as x^1, ..., x^R by non-increasing density, ties broken
  arbitrarily; by (b) the groups of each block then appear top-first. Process them in this order with a running total
  G (initially 0): include x^r iff every group of its block above x^r is included and G + W_{x^r} <= tau, and in
  that case add W_{x^r} to G (otherwise x^r is rejected and G is unchanged).
  In each block the included groups form a top segment of its groups, so the union of the included
  groups is the selected set of an outcome p, and Phi(p) = G_final <= tau: p is in S. Let G_r be the included weight
  among x^1, ..., x^r and M_r = sum_{r' <= r} mu_{x^{r'}}. Put rho_r = rho(x^r), rho_{R+1} = 0 and
  lambda_r = rho_r - rho_{r+1} >= 0 (rho_R >= 0 as gamma >= 0). Then, with a_r = W_{x^r} 1[x^r included] - mu_{x^r},
    gain(p) - target >= sum_r rho_r a_r = sum_r lambda_r sum_{r' <= r} a_{r'} = sum_r lambda_r (G_r - M_r),
  using gain(p) = sum_r rho_r W_{x^r} 1[x^r included] and (M2). So (*) follows from G_r >= M_r for every r.
- (M4) *Prefix inequality G_r >= M_r.* Fix r; let Inc and Rej be the included and rejected groups among x^1..x^r, so
  G_r - M_r = sum_{x in Inc} (W_x - mu_x) - sum_{x in Rej} mu_x. Note W_x - mu_x = sum_{m in x} w_{i,m} T_{i,m} >= 0.
  If Rej is empty, G_r >= M_r. Otherwise:
  *Included side.* For x in Inc (block i, q_x = |x| items), T_{i,m} >= sum_{m' in x, m' >= m} w_{i,m'}, so
    W_x - mu_x >= sum_{m <= m', both in x} w_{i,m} w_{i,m'} = (W_x^2 + sum_{m in x} w_{i,m}^2)/2 >= (1 + 1/q_x) W_x^2/2
                >= W_x^2/q_x,
  by the Cauchy-Schwarz form of Section 1 (sum of squares of q_x numbers with sum W_x is >= W_x^2/q_x) and
  (1 + 1/q)/2 >= 1/q for q >= 1. With N_I = sum_{x in Inc} q_x and G_r = sum_{x in Inc} W_x (Inc nonempty, shown
  below), sum_{x in Inc} W_x^2/q_x >= G_r^2/N_I, because
  sum_{x in Inc} W_x^2/q_x - G_r^2/N_I = sum_{x in Inc} q_x (W_x/q_x - G_r/N_I)^2 >= 0
  (expand the right side: sum W_x^2/q_x - 2 (G_r/N_I) sum W_x + (G_r/N_I)^2 sum q_x).
  *Rejected side, block by block.* Put g = tau - G_r; since G_r <= G_final <= tau, g >= 0. Fix a block i with a
  rejected group among x^1..x^r, and let x* be its highest one. The groups of block i above x* come earlier in the
  order and are not rejected (x* is the highest rejected one), so they are included and x* was rejected on capacity:
  G' + W_{x*} > tau, where G' <= G_r is the running total when x* was processed. So B_i := W_{x*} > tau - G_r = g.
  Every later group of block i is rejected (closure), so the rejected groups of block i among x^1..x^r are x* and the
  groups of block i just below it that occur among x^1..x^r: their items form a consecutive run m_low, ..., m_top of
  pseudo-items of block i (N_i items; the top q_i = |x*| of them form x*). Put beta = pi_{i,m_low} >= 0. As
  pi_{i,m} = beta + sum_{m_low <= m' < m} w_{i,m'}, their total mu is
    sum_{m = m_low}^{m_top} w_{i,m} pi_{i,m} = e_2(beta, w_{i,m_low}, ..., w_{i,m_top}),
  the elementary symmetric polynomial of degree 2 in these N_i + 1 numbers, whose sum is
  sigma = pi_{i,m_top + 1} <= 1 (pi_{i,s_i+1} := 1). Splitting the squares into the q_i weights of x* (sum B_i) and the
  other N_i + 1 - q_i numbers (beta and the N_i - q_i items below x*, sum sigma - B_i; there is at least one, beta),
  the Cauchy-Schwarz form gives
    e_2 = (sigma^2 - sum of squares)/2 <= h(sigma, B_i) := (sigma^2 - B_i^2/q_i - (sigma - B_i)^2/r_i)/2, r_i = N_i + 1 - q_i.
  dh/dsigma = sigma - (sigma - B_i)/r_i >= 0 for sigma >= B_i (r_i >= 1), so e_2 <= h(1, B_i) (B_i <= sigma <= 1).
  The function B -> h(1, B) is a concave quadratic with derivative -B/q_i + (1-B)/r_i, zero at B = q_i/(N_i+1), where
  h(1, q_i/(N_i+1)) = (1 - q_i/(N_i+1)^2 - r_i/(N_i+1)^2)/2 = N_i/(2(N_i+1)). For B in (g, 1]: if g < q_i/(N_i+1),
  h(1, B) <= N_i/(2(N_i+1)); if g >= q_i/(N_i+1), h(1, .) is decreasing on [g, 1] and h(1, B) < h(1, g). In both cases
  h(1, B_i) <= e(N_i, q_i, g) <= Estar(N_i, g). So the rejected mu of block i is at most Estar(N_i, g).
  *Combining.* g < B_i <= 1, so g is in [0, 1), and G_r = tau - g > tau - 1 >= 0; hence Inc is nonempty and N_I >= 1.
  The included and rejected items are distinct pseudo-items, so N_I + sum_i N_i <= sum_{i in F} (s_i - 1) <= t, and
  the multiset (N_i) over the blocks with a rejection is nonempty. Therefore
    G_r - M_r >= G_r^2/N_I - sum_i Estar(N_i, g) = (tau - g)^2/N_I - sum_i Estar(N_i, g) > 0
  by C(t, tau). This proves (M4), hence (*), hence W(t, tau). QED

Exhaustiveness of the case splits in Lemma W: (M1) every real c is reduced to c'; (M3) each group is included or
rejected; (M4) Rej empty or not; for each block with a rejection, g < q_i/(N_i+1) or g >= q_i/(N_i+1); every g in
[0, 1) and every (N_I, (N_i)) arising is a case of C(t, tau).

**Lemma C (reduction of C(t, tau) to a finite check; grid form)** [PROVED-HERE].
(i) For every N >= 1, Estar(N, .) is non-increasing on [0, 1).
(ii) Let tau >= 1 and 0 = g_0 < g_1 < ... < g_K = 1. If for every case (N_I, (N_j)) of C(t, tau) and every
a = 0, ..., K-1: (tau - g_{a+1})^2 / N_I - sum_j Estar(N_j, g_a) > 0, then C(t, tau) holds.
(iii) For t = 4 the cases of C(4, tau) are the pairs (N_I, (N_j)) with N_I in {1, 2, 3} and (N_j) a nonempty multiset
of positive integers with sum at most 4 - N_I: 6 + 3 + 1 = 10 pairs (sum <= 3: (1), (2), (3), (1,1), (2,1), (1,1,1);
sum <= 2: (1), (2), (1,1); sum <= 1: (1)).
*Proof.* (i) Fix q. On g < q/(N+1), e(N, q, g) is constant. At g = q/(N+1) the second formula gives
(1 - q/(N+1)^2 - r/(N+1)^2)/2 = N/(2(N+1)) (q + r = N + 1), so e(N, q, .) is continuous there; for g >= q/(N+1) its
derivative is -g/q + (1-g)/r, which is 0 at g = q/(N+1) and decreasing in g, hence <= 0. So each e(N, q, .) is
non-increasing on [0, 1), and so is their maximum Estar(N, .). (ii) Let g be in [0, 1) and a with
g_a <= g < g_{a+1}. Then tau - g >= tau - g_{a+1} >= tau - 1 >= 0, so (tau - g)^2 >= (tau - g_{a+1})^2, and by (i)
Estar(N_j, g) <= Estar(N_j, g_a); so (tau - g)^2/N_I - sum_j Estar(N_j, g) >= (tau - g_{a+1})^2/N_I -
sum_j Estar(N_j, g_a) > 0. (iii) N_I >= 1 and sum N_j >= 1 force N_I <= 3; the list is complete. QED

**C(4, 43/25)** [PROVED-HERE, finite step (F1): Lemma C (ii) with K = 2000 and g_a = a/2000, decided exactly].
check/cfail.py (Python fractions only) lists, for N_I = 1, ..., t - 1, every non-increasing list of positive integers
with sum at most t - N_I (these are the cases of Lemma C (iii)), computes Estar(N, g_a) exactly as the maximum of
e(N, q, g_a) over q = 1, ..., N, and evaluates the cell value of Lemma C (ii) for every case and every a. Result
(check/expected/out_cfail_4_43_25.txt): "cases 10 x intervals 2000; failures 0", least cell value 143203/16000000 at
N_I = 2, (N_j) = (2), g_a = 1999/2000. Controls (same program): at tau = 17/10 the check fails in 1 case, (2, (2)), on 46
cells next to g = 1 (check/expected/out_cfail_4_17_10.txt), and this is a genuine failure of C(4, 17/10): for the case
(2, (2)), (17/10 - g)^2/2 -> 49/200 and Estar(2, g) >= e(2, 2, g) -> 1/4 as g -> 1, so the inequality fails for g < 1
close to 1 (C(4, tau) needs (tau - 1)^2 >= 1/2, i.e. tau >= 1 + 1/sqrt(2) = 1.7071..., and 43/25 = 1.72). At
tau = 27/16 the check fails on 109 cells (check/expected/out_cfail_4_27_16.txt).

**Corollary W4** [PROVED-HERE from Lemma W, Lemma C and (F1)]. W(4, 43/25) holds (43/25 >= 1).

---------------------------------------------------------------------------------------------------------------------

## 4. Property PS-W(7, 1299/700)

Throughout this section t = 7, theta = 599/700 and delta = 1 + theta = 1299/700. Lemmas 4.0-4.3 and 4.6 hold for any
theta in (0, 1) and any number of cut sets; Lemma 4.4 uses theta in (0, 1) (so a tight active row has
1 <= c_j <= |G_j| - 1) and 43/25 - theta < 1 (true: 43/25 - 599/700 = 121/140; check/expected/out_arith10.txt).

**Lemma 4.0 (loss form)** [PROVED-HERE; also Lemma 4.0 of the F(8) >= 7 proof]. For a family
and an outcome p let Lambda(p) = {(i,m) : m > p_i} (the *lost set*). Then: (a) for every cut set G,
D_G(p) = |Lambda(p) cap G| - u(G), where u(G) = sum_{(i,m) in G} u_{i,m}; (b) the lost sets are exactly the sets of
pseudo-items that meet every block in a top segment (a set {(i,m) : m >= b} for some 2 <= b <= s_i + 1), and p is
determined by Lambda(p) (p_i = b - 1); (c) a finitely supported law of outcomes has Pr[p_i = m] = w_{i,m} for all i, m
iff its law of lost sets has Pr[(i,m) in Lambda] = u_{i,m} for every pseudo-item (i,m).
*Proof.* (a) T_{i,m} - 1[p_i >= m] = (1 - u_{i,m}) - (1 - 1[m > p_i]) = 1[(i,m) in Lambda(p)] - u_{i,m}; sum over G.
(b) {m : m > p_i, 2 <= m <= s_i} = {m : m >= p_i + 1} with 2 <= p_i + 1 <= s_i + 1, and every b in {2, ..., s_i + 1}
arises from p_i = b - 1. (c) Pr[(i,m) in Lambda] = Pr[p_i < m] = Pr[p_i <= m - 1]; the numbers Pr[p_i <= m'] for
m' = 1, ..., s_i - 1 (with Pr[p_i <= s_i] = 1) determine the law of p_i, and u_{i,m} = sum_{m' < m} w_{i,m'}. QED

**Remark L (D <= Phi)** [PROVED-HERE; also Remark L of the F(8) >= 7 proof]. For every outcome p and cut
set G, D_G(p) <= Phi(p), where Phi(p) = sum_{i in F} T_{i,p_i+1} is the potential of Section 3
(phi_i(l_{i,p}) = v_i({levels > l_{i,p}}) = T_{i,p+1}). *Proof.* By Lemma 4.0 (a), D_G(p) = sum_{(i,m) in G}
(1[(i,m) in Lambda(p)] - u_{i,m}). A term with (i,m) lost has m >= p_i + 1, so it equals 1 - u_{i,m} = T_{i,m} <=
T_{i,p_i+1} (T is decreasing in m); a term with (i,m) not lost is -u_{i,m} <= 0 <= T_{i,p_i+1}. G meets each block at
most once and every T_{i,p_i+1} >= 0, so D_G(p) <= Phi(p). QED. Consequently, if W(n, tau) holds, every family with
N <= n has a finitely supported law of outcomes with exact marginals on whose support D_G(p) <= tau for every cut set G
simultaneously.

**Block structures, top-segment sets, cells** [definitions]. A *block structure* is a finite set E of items
partitioned into blocks, each block a chain e_{i,1} < e_{i,2} < ... (bottom to top). A *top-segment set* is L contained
in E meeting every block in a top segment of its chain (possibly empty); a *cut set* is a subset of E with at most one
item of each block. U(E) = {x in [0,1]^E : x is non-decreasing along every chain}; its 0/1 points are exactly the
indicator vectors 1_L of top-segment sets L. For seven cut sets G_1, ..., G_7 and c in Z^7 let
act(c) = {j : c_j < |G_j|} (the active rows) and
  R_c = {x in U(E) : x(G_j) <= c_j - theta for every j in act(c)},
  Y_c = {top-segment sets L : |L cap G_j| <= c_j for j = 1, ..., 7},
(for j not in act(c) the condition |L cap G_j| <= c_j holds for every L) and conv(Y_c) = conv{1_L : L in Y_c}. Write
CELL(E) for the statement: for every seven cut sets of E (not necessarily distinct) and every c in Z^7, R_c is
contained in conv(Y_c). The pseudo-items of a family, block i ordered by m, form a block structure; its cut sets are the
cut sets of the family, and by Lemma 4.0 (b) its top-segment sets are the lost sets.

**Lemma 4.1 (cells give PS-W)** [PROVED-HERE; Lemma 4.1 of the F(8) >= 7 proof with seven cut sets]. If CELL(E) holds for
the pseudo-item set E of a family, then for every seven cut sets G_1, ..., G_7 there is a finitely supported law of
outcomes with exact marginals and D_{G_j}(p) < 1 + theta on its support for every j.
*Proof.* The loss vector u = (u_{i,m}) is in U(E) (u_{i,m} is increasing in m and lies in (0,1)). Put
c_j = ceil(u(G_j) + theta). Then u(G_j) <= c_j - theta, so u is in R_c, and c_j < u(G_j) + theta + 1. By CELL(E),
u = sum_L lambda_L 1_L, a convex combination of finitely many L in Y_c. By Lemma 4.0 (b), (c) this is a finitely
supported law of outcomes (through their lost sets) with exact marginals, and every L in it has, by Lemma 4.0 (a),
D_{G_j} = |L cap G_j| - u(G_j) <= c_j - u(G_j) < 1 + theta. QED

**Lemma 4.2 (trimming)** [PROVED-HERE]. Let Y be any family of top-segment sets of E of the form
Y = {L : |L cap H_l| <= b_l for l = 1, ..., r} for finitely many subsets H_l of E and integers b_l (stated in this
generality, which the F(8) >= 7 proof also needs; Y_c and the families Y* of Lemma 4.4 and Y(...) of
FP* are of this form). Let z be in conv(Y), x in U(E) and x <= z coordinatewise. Then x is in conv(Y).
*Proof.* Write z = sum_L lambda_L 1_L (finitely many L in Y, lambda_L > 0, sum 1), a law of a random top-segment set
L. We lower the marginals one block at a time. Fix a block with chain e_1 < ... < e_s and let b in {1, ..., s+1} be
the index of the lowest item of L in it (b = s + 1 if L misses the block), so L meets the block in {e_m : m >= b} and
Pr[b <= m] = z_{e_m}. Put F_z(m) = z_{e_m}, F_x(m) = x_{e_m} for m <= s and F_z(s+1) = F_x(s+1) = 1: both are
non-decreasing functions from {1, ..., s+1} to [0, 1] ending at 1 (x and z are in U(E)), i.e. distribution functions,
and F_x <= F_z. For w in [0, 1) put b(w) = min{m : w < F_z(m)} and b'(w) = min{m : w < F_x(m)}; F_x <= F_z gives
b'(w) >= b(w). For w uniform on [0, 1), b(w) has distribution function F_z and b'(w) has F_x, and the pair takes
finitely many values; let K(b, .) be the conditional law of b' given b (for the finitely many b of positive
probability). Replace L by L', equal to L outside the block and meeting the block in {e_m : m >= b'}, b' drawn from
K(b, .). L' is a top-segment set contained in L, so |L' cap H_l| <= |L cap H_l| <= b_l: L' is in Y. The resulting law
is finitely supported, its marginals outside the block are unchanged, and inside the block Pr[e_m in L'] =
Pr[b' <= m] = x_{e_m}. Doing this for every block gives a finitely supported law on Y with marginals x. QED

**Lemma 4.3 (merging classes)** [PROVED-HERE; Lemma 4.3 of the F(8) >= 7 proof with seven cut sets]. Let y be in
R_c (for cut sets G_1..G_7 of E). Let E0 = {e : y_e = 0}, E1 = {e : y_e = 1}, and call a *class* a maximal set of
items of one block with one common value in (0, 1); as y is non-decreasing along chains, in each block E0 is a bottom
segment, E1 a top segment, and each class a run of consecutive items. Let E' be the block structure with one item per
class, the classes of a block forming a chain ordered by value; G'_j = the classes meeting G_j; c'_j = c_j -
|G_j cap E1|; y'_K = the value of class K. Then:
(a) |E'| <= |E|, with equality only if E0 and E1 are empty and every class is a single item;
(b) each G'_j is a cut set of E', and each class in G'_j meets G_j in exactly one item;
(c) y' is in the cell polytope R'_{c'} of E' (for G'_1..G'_7 and c', with act'(c') = {j : c'_j < |G'_j|}), and y' is
strictly increasing along the chains of E' with values in (0, 1);
(d) if y' is in conv(Y'_{c'}) then y is in conv(Y_c).
*Proof.* (a) Classes partition E minus (E0 u E1). (b) G_j has at most one item in each block and a class lies in one
block. (c) By (b), y(G_j) = |G_j cap E1| + y'(G'_j) and |G_j| = |G_j cap E0| + |G_j cap E1| + |G'_j|. If j is in
act(c), y'(G'_j) = y(G_j) - |G_j cap E1| <= c'_j - theta, which is the constraint of row j if j is in act'(c') (and
nothing is required otherwise). If j is not in act(c), c'_j = c_j - |G_j cap E1| >= |G_j| - |G_j cap E1| >= |G'_j|, so
j is not in act'(c'). The last claim holds by the definition of classes. (d) For a top-segment set L' of E' let
lift(L') = E1 u (the union of the classes in L'). In each block the classes lie above E0 and below E1 and L' contains
a top segment of them, so lift(L') is a top-segment set of E; by (b), |lift(L') cap G_j| = |G_j cap E1| +
|L' cap G'_j|, so L' in Y'_{c'} gives lift(L') in Y_c. If y' = sum lambda_{L'} 1_{L'}, then
sum lambda_{L'} 1_{lift(L')} has value y'_K = y_e at an item e of class K, 1 on E1 and 0 on E0: it equals y. QED

**FP*(N, theta) at t = 7** [definition]. Let N be 5, 6 or 7. An
*instance* consists of:
- a block structure E with N items;
- N distinct cut sets G_j (j in T, |T| = N) of E with |G_j| >= 2 whose N x N 0/1 incidence matrix M_T (row j =
  indicator of G_j) is nonsingular;
- integers c_j with 1 <= c_j <= |G_j| - 1 (j in T) such that x = M_T^{-1}(c_T - theta 1) satisfies 0 < x_e < 1 for
  every e and is strictly increasing along every chain;
- a list (E_1, ..., E_{7-N}) of 7 - N further cut sets (repetitions allowed; empty list if N = 7), each *active* for
  x: |E_l| >= 2 and c*(E_l) := ceil(x(E_l) + theta) < |E_l|.
Let Y(T, c_T; E_1, ..., E_{7-N}) be the set of top-segment sets L with |L cap G_j| <= c_j for j in T and
|L cap E_l| <= c*(E_l) for l = 1, ..., 7 - N. FP*(N, theta) asserts: for every instance, x is in
conv Y(T, c_T; E_1, ..., E_{7-N}); and if (N <= 6 and) x has no active cut set at all, x is in conv Y(T, c_T).
This is the "one choice of further rows at a time" form. The stronger statement "x is in the hull of the sets that
obey all active further cut sets at once" can fail (it was found to fail on examples while the second program of the F(8) >= 7 proof was written) and
is NOT asserted; it is used below only as a sufficient test that may fail (Lemma 4.6 (d)).

**Lemma 4.4 (induction, at t = 7)** [PROVED-HERE, from Corollary W4, Remark L and
Lemmas 4.0-4.3 and P]. If FP*(5, 599/700), FP*(6, 599/700) and FP*(7, 599/700) hold, then CELL(E) holds for every
block structure E with |E| <= 7. Hence (Lemma 4.1, with t = 7 cut sets and N <= 7 pseudo-items) PS-W(7, 1299/700)
holds.
*Proof.* Induction on |E|.
*Base, |E| <= 4.* Let y be in R_c and form E', G'_j, c', y' as in Lemma 4.3; |E'| <= 4. If E' is empty, y = 1_L for a
top-segment set L, and for j in act(c), |L cap G_j| = y(G_j) <= c_j - theta < c_j, so L is in Y_c and y is in
conv(Y_c). Otherwise, for each block of E' whose classes have values a_1 < ... < a_r (all in (0, 1)) take a probability
vector on r + 1 levels 1 < ... < r + 1 with weights a_1, a_2 - a_1, ..., a_r - a_{r-1}, 1 - a_r (all positive). This
is a family whose pseudo-item set is E' (pseudo-item (i, m) = the (m-1)-th class of the block) and whose loss vector
is y' (u_{i,m} = a_{m-1}); it has N = |E'| <= 4. By Corollary W4 (W(4, 43/25)) and Remark L there is a finitely
supported law of outcomes with exact marginals and D_{G'_j}(p) <= 43/25 for every j on its support; by Lemma 4.0 its
lost sets L' (top-segment sets of E') have marginals y' and |L' cap G'_j| <= y'(G'_j) + 43/25. For j in act'(c'),
y'(G'_j) <= c'_j - 599/700, so |L' cap G'_j| <= c'_j + 43/25 - 599/700 = c'_j + 121/140 < c'_j + 1, hence
|L' cap G'_j| <= c'_j; for j not in act'(c') this holds for every L'. So y' is in conv(Y'_{c'}), and y is in conv(Y_c)
by Lemma 4.3 (d).
*Step, |E| = N in {5, 6, 7}*, assuming CELL for every block structure with fewer items. R_c is bounded and given by
finitely many linear inequalities; if it is empty there is nothing to prove, and otherwise by Lemma P every point of
R_c is a convex combination of finitely many vertices of R_c. conv(Y_c) is convex, so it suffices to show that every
vertex x of R_c is in conv(Y_c).
Case A: x has a coordinate equal to 0 or 1, or two equal coordinates in one block. Then Lemma 4.3 (a), (c) gives
|E'| < N and x' in R'_{c'}; by the induction hypothesis (the base if |E'| <= 4; the step for |E'| items if
5 <= |E'| < N) x' is in conv(Y'_{c'}), so x is in conv(Y_c) by Lemma 4.3 (d).
Case B: 0 < x < 1 and x strictly increasing along every chain. Let Z = {j in act(c) : x(G_j) = c_j - theta}. If the
indicator vectors of the G_j, j in Z, did not span R^E, there would be d != 0 orthogonal to all of them; for small
eps > 0 both x + eps d and x - eps d lie in U(E) (all inequalities defining U(E) are strict at x), satisfy the rows in
Z with equality and the other active rows (strict at x) as well, so x would be the midpoint of two distinct points of
R_c, not a vertex. So Z contains N rows with linearly independent indicator vectors; call this set T. Its rows are
distinct nonzero sets and M_T is nonsingular. For j in T, 0 < x(G_j) < |G_j| and c_j = x(G_j) + theta is an integer
with theta < c_j < |G_j| + theta; as 0 < theta < 1, 1 <= c_j <= |G_j|; as j is active, c_j <= |G_j| - 1, so
|G_j| >= 2; and x = M_T^{-1}(c_T - theta 1).
The 7 - N rows j not in T (indices of {1, ..., 7} \ T; their sets may coincide with each other or with rows of T): if
j is not in act(c), its condition in Y_c is void. If j is in act(c), then x(G_j) <= c_j - theta, so (c_j an integer)
c_j >= ceil(x(G_j) + theta) = c*(G_j) >= 1 (x(G_j) + theta > 0), and c*(G_j) <= c_j <= |G_j| - 1; so |G_j| >= 2,
c*(G_j) < |G_j|, and G_j is an active further cut set for x. Let J be the list of the rows j not in T that are in
act(c) (0 <= |J| <= 7 - N) and
  Y* = {top-segment L : |L cap G_j| <= c_j for j in T, and |L cap G_j| <= c*(G_j) for j in J}.
Y* is contained in Y_c: the rows in T carry their own caps, the rows in J carry caps c*(G_j) <= c_j, and the other
rows impose nothing. If J is nonempty, pad J to length 7 - N by repeating its first member (repeating a cut set does
not change Y*); then (E, T, c_T, padded J) is an instance of FP*(N, 599/700) with point x and
Y(T, c_T; padded J) = Y*, so x is in conv(Y*). If J is empty, Y* = Y(T, c_T): if x has an active cut set E, the list
(E, ..., E) gives an instance and x is in conv Y(T, c_T; E, ..., E), contained in conv Y(T, c_T); if x has none (or
N = 7), FP* gives x in conv Y(T, c_T) directly. In all cases x is in conv(Y*), contained in conv(Y_c). QED

Exhaustiveness: base or step; R_c empty or not; for a vertex, Case A or Case B (B is the negation of A); for a row not
in T, active or not; J empty or not; for J empty, an active cut set exists or not.

**Lemma 4.5 (symmetry, doubly lexical orbit cover, leaf filter)** [PROVED-HERE; program check/fpNx.c].
(a) *Normal form.* Every block structure on N items is carried, by a bijection of items that maps blocks to blocks and
preserves the chain orders, to the structure whose items are 0, ..., N-1, whose blocks are consecutive index ranges
with the sizes listed in non-increasing order (so the singleton blocks come last), each chain in increasing index
order (bottom to top). Such bijections carry cut sets to cut sets, top-segment sets to top-segment sets, nonsingular
row sets to nonsingular row sets, active further cut sets to active further cut sets with the same least cap, and the
open domain {0 < x < 1, strictly increasing along chains} to itself, so they carry FP* instances to FP* instances with
the same answer. The size lists are the partitions of N: 7 for N = 5 ((5), (4,1), (3,2), (3,1,1), (2,2,1), (2,1^3),
(1^5)), 11 for N = 6 ((6), (5,1), (4,2), (4,1,1), (3,3), (3,2,1), (3,1^3), (2,2,2), (2,2,1,1), (2,1^4), (1^6)) and 15
for N = 7 ((7), (6,1), (5,2), (5,1,1), (4,3), (4,2,1), (4,1^3), (3,3,1), (3,2,2), (3,2,1,1), (3,1^4), (2,2,2,1),
(2,2,1^3), (2,1^5), (1^7)). check/run_fp.sh is called with exactly these lists (RUN_IT_YOURSELF.md).
(b) *Group used.* Gamma_0 = (permutations of the N rows) x (permutations of the singleton items). A permutation of
singleton items maps the normal-form structure to itself (singleton blocks carry no chain condition), so by (a) it maps
instances to instances with the same answer; a permutation of rows only relabels the rows, with their caps. The
program does not use the other symmetries (for example swapping two non-singleton blocks of equal size); using a
subgroup only enlarges the set of representatives.
(c) *Encoding and the doubly lexical form.* Item e is bit N-1-e of an integer; a row (a cut set) is its integer code,
so comparing codes as integers is the lexicographic order of the 0/1 rows read from item 0. A matrix is an ordered
tuple (r_0, ..., r_{N-1}) of row codes, a_{ij} = bit N-1-j of r_i; column j is (a_{0j}, ..., a_{N-1,j}). The matrix
is *doubly lexical* if (DL1) r_0 < r_1 < ... < r_{N-1}, and (DL2) for every pair j, j+1 of adjacent singleton items,
column j is lexicographically <= column j+1 read from row 0 (at the first row where they differ, column j has 0 and
column j+1 has 1, or they are equal).
*Orbit-cover lemma.* Put Phi(M) = sum_{i,j} a_{ij} 2^{(N-1-i)+(N-1-j)} = sum_i r_i 2^{N-1-i}. Every Gamma_0-orbit of
matrices with N distinct rows is finite; every matrix of least Phi in it (a *Phi-minimiser*) is doubly lexical.
*Proof.* Let M be a Phi-minimiser. If (DL1) fails, some adjacent pair has r_i > r_{i+1} (rows are distinct); swapping
them changes Phi by (r_{i+1} - r_i)(2^{N-1-i} - 2^{N-2-i}) < 0, a contradiction. If (DL2) fails for adjacent singleton
items j, j+1, let i0 be the first row where columns j and j+1 differ; then a_{i0,j} = 1 and a_{i0,j+1} = 0. Swapping
items j and j+1 (an element of Gamma_0) changes Phi by -(2^{N-1-j} - 2^{N-2-j}) S with
S = sum_i (a_{ij} - a_{i,j+1}) 2^{N-1-i} >= 2^{N-1-i0} - sum_{i > i0} 2^{N-1-i} >= 1, so Phi drops, a contradiction. QED
(d) *Enumeration.* fpNx.c lists ROW = all cut sets with >= 2 items (at most one item per block), in increasing code
order, and runs a depth-first search over strictly increasing sequences of ROW members (this is DL1). A row is
appended only if (i) it keeps the rows linearly independent (exact integer row echelon form with gcd normalisation;
the first two rows are independent because they are distinct nonzero 0/1 vectors), and (ii) it does not violate DL2
for an adjacent singleton pair whose columns are still equal on the rows chosen so far (a "tie" bit per pair: a row
with bit 1 at j and 0 at j+1 is refused while the pair is tied; a row with 0 at j and 1 at j+1 unties it). Both
conditions are prefix-closed: a prefix of an independent sequence is independent, and if a full matrix satisfies DL2,
then for each adjacent singleton pair the columns either agree on the prefix or first differ inside it with the
pattern (0, 1), so no row of the prefix is refused. The search is split into work units, one per admissible pair of
first two rows, processed in order from lo = 0 to hi = the number of units (the DONE line prints lo and hi; the START
line prints the number of units). Hence every nonsingular doubly lexical matrix with rows in ROW is reached as a leaf.
(e) *Leaf filter.* At each leaf, for each transposition of two singleton items, the program applies it to all rows,
re-sorts the rows increasingly and computes Phi; if some result has Phi strictly below the leaf's Phi, the leaf is
dropped ("filtered"). *No orbit loses all its representatives:* let O be the Gamma_0-orbit of a nonsingular row set
with rows in ROW and M a Phi-minimiser of O. By (c) M is doubly lexical; it is nonsingular with rows in ROW (these
properties are Gamma_0-invariant); so by (d) M is reached as a leaf. Every matrix produced by the filter from M is in
O, so its Phi is >= Phi(M), and M is not dropped. Some orbits may be processed more than once (several Phi-minimisers,
or non-minimisers that survive the filter); this is harmless.
(f) *Caps and further rows.* For each surviving leaf the program runs through every cap vector in the box
1 <= c_j <= |G_j| - 1 (the lower bound floor(theta) + 1 = 1) and keeps the pair iff it is an instance (Lemma 4.6 (a));
for each instance it takes every cut set E with >= 2 items, computes c*(E) exactly and calls E active iff
c*(E) < |E| (Lemma 4.6 (b)). With (a) and (b), every FP* instance is carried by an element of Gamma_0 and a
normal-form bijection to a processed (leaf, c_T) pair with the same answer, whose further lists are all examined
(Lemma 4.6 (d)).
(g) *Self-check (evidence, not a proof step).* The leaf counts ("matrices") do not depend on theta or t. For the
structures (3,1,1) at N = 5 and (3,2,1), (4,1,1) at N = 6 the re-run here gives 84, 6582 and 382 matrices, equal to
the orbit counts that the F(8) >= 7 proof (its Section 4, a different program with full canonicity under its
group) reports for the same structures.

**Lemma 4.6 (exact decisions and certificates in fpNx.c)** [PROVED-HERE].
(a) *Exact x.* det M_T is computed by integer Bareiss elimination (exact: each division is exact, and every entry is a
minor of M_T). The adjugate is obtained from a floating-point inverse rounded to integers and then verified exactly:
M_T adj = det I in 64-bit integers; on a mismatch the program aborts and writes no DONE line. So adj = det M_T^{-1}
exactly. With theta = p/q and D = q |det M_T|, the program sets y = sign(det) adj (q c_T - p 1), so x = y / D
exactly. The instance test is exact in integers: 0 < y_e < D for every e, and y_e < y_{e+1} when e, e+1 lie in one
block (bottom to top).
(b) *Least caps.* For a cut set E, x(E) + theta = (sum_{e in E} y_e + p |det M_T|)/D, so
c*(E) = ceil(...) is computed by exact integer division of a positive integer.
(c) *Membership certificate.* For a list of imposed rows (cut sets with caps) the program lists all top-segment sets
(bit test: within a block, if item j is in L then the next item of the chain is in L) obeying every imposed cap
(popcount), and the maximal ones among them (no single item can be added). A dense floating-point simplex on the
dual of the covering LP, max{x . w : w(L) <= 1 for every maximal allowed L, w >= 0} proposes weights lambda_L (from the reduced
costs). Each lambda_L is clamped to [0, 2] (NaN becomes 0; see Section 8), and
num_L = ceil(lambda_L (1 + 10^-6) 2^20) is an integer in [0, 2^21 + 3]. The program then checks in exact integer
arithmetic (128-bit) that (C1) sum_L num_L <= 2^20 and (C2) D sum_{L containing e} num_L >= 2^20 y_e for every item e.
If (C1) and (C2) hold, put lambda'_L = num_L / 2^20 >= 0 and give the remaining mass 1 - sum lambda'_L >= 0 to the
empty set (a top-segment set that obeys every cap, as all caps are >= 0). Then z = sum lambda'_L 1_L is in the hull of
the allowed sets and z_e >= y_e / D = x_e for every e; x is in U(E) (part (a)), so x is in the hull by Lemma 4.2
(applied with the imposed rows). If the floating-point value exceeds 1 + 10^-9 the instance is written out as FAILCAND
(with the dual vector w), and if (C1) or (C2) fails it is written out as UNRESOLVED; neither is counted as certified,
and the DONE line reports both counts. Floating point enters only the proposal of lambda, never a decision.
*Overflow bounds.* For N <= 7: |det M_T| <= 7^{7/2} < 908 and every cofactor (a minor of order <= 6) is at most
6^3 = 216 in absolute value (Hadamard's inequality, rows of 0/1 entries); Bareiss intermediates (a difference of two
products of minors, before the exact division) are below 2 * 10^6. With p = 599, q = 700 (and the controls p = 499, 524): q c_j - p <= 700 * 6, so
|y_e| <= 7 * 216 * 4200 < 6.4 * 10^6, D <= 700 * 908 < 6.4 * 10^5, sums over at most 7 items stay below 10^8; in (C2)
D sum num_L <= 6.4 * 10^5 * 128 * (2^21 + 3) < 2^58 and 2^20 y_e < 2^43; (C1) is a sum of at most 128 numbers below
2^22. All values fit in 64-bit integers (the program uses 128-bit for (C2)); the at most 2^7 = 128 top-segment sets fit
the program's table of 130 maximal sets.
(d) *Further rows (N = 5, 6).* Let A_x be the list of active further cut sets of an instance (part (b)).
 - If A_x is empty, the program certifies x in conv Y(T, c_T) as in (c).
 - Otherwise it first tries one certificate (c) with ALL members of A_x imposed at once (the family Y_all). Every
   list (E_1, ..., E_{7-N}) of members of A_x has Y_all contained in Y(T, c_T; E_1, ..., E_{7-N}) (and in
   Y(T, c_T)), so one certificate for Y_all proves x in the hull for every list. Such instances are counted in the
   field "allcert".
 - If that certificate is not obtained (this is not a failure: x need not lie in conv Y_all), the program examines
   every multiset of 7 - N members of A_x (non-decreasing index tuples, repetition allowed) and runs (c) for each with
   its own imposed rows; each such check is counted in "extrachecks", each success in "cert", each failure in "unres"
   or "failcand".
 For N = 7 there are no further rows; each instance is one check (c), counted in "cert" on success. So FP*(N, theta)
 holds for every processed (leaf, c_T) pair whenever the DONE line reads "unres 0 failcand 0".

**FP*(5, 599/700), FP*(6, 599/700), FP*(7, 599/700)** [PROVED-HERE, finite steps (F2), (F3), (F4); Lemmas 4.5 and 4.6;
exact]. check/fpNx.c (compiled by check/build.sh), driven by check/run_fp.sh at theta = 599/700, minimum row size 2,
t = 7, for every partition of N; full progress files in check/expected/full/k10_N*_prog_*.txt, the DONE lines in
check/expected/summary_k10.txt (written by check/summarize.sh, which drops the machine-dependent "elapsed" field).
Every DONE line reads "unres 0 failcand 0", every progress file's START line shows that its run covered all work
units (lo = 0, hi = the unit count; 33 of 33 files), and the failure file check/expected/full/k10_bad.txt is empty. Totals
(the per-structure lines are in summary_k10.txt):
- FP*(5, 599/700), two further rows (F2): 7 structures; 2353 surviving leaves ("matrices"), 28267 (leaf, c_T)
  pairs, 94 instances, all 94 settled by the all-rows certificate (allcert 94), unres 0, failcand 0. Instances occur
  only for (1^5) 78, (2,1^3) 15, (2,2,1) 1; (3,1,1) has 84 leaves and no instance; (3,2), (4,1), (5) have no
  nonsingular row set (in a structure with at most two blocks every row with >= 2 items has one item in each of two
  blocks, so the vector equal to 1 on one block and -1 on the other is orthogonal to every row; with one block no row
  has >= 2 items).
- FP*(6, 599/700), one further row (F3): 11 structures; 369198 leaves, 17923728 pairs, 9934 instances; 9759 settled by
  the all-rows certificate; the other 175 (all in (1^6)) by 6930 per-choice checks (every active further row), all
  certified (cert 6930); unres 0, failcand 0. Instances: (1^6) 6976, (2,1^4) 2507, (2,2,1,1) 432, (2,2,2) 14,
  (3,1^3) 5, none for the other structures ((3,2,1) 6582 leaves and (4,1,1) 382 leaves without instance; (3,3), (4,2),
  (5,1), (6) without nonsingular row set).
- FP*(7, 599/700) (F4): 15 structures; 147471153 leaves, 41091521508 pairs, 4380644 instances, all certified
  (cert 4380644), unres 0, failcand 0; least floating-point covering slack 0.00111111 (structure (1^7)). Instances:
  (1^7) 2731762, (2,1^5) 1243217, (2,2,1^3) 362647, (2,2,2,1) 33068, (3,1^4) 8772, (3,2,1,1) 1151, (3,2,2) 26,
  (3,3,1) 1, none for the other seven structures.
In particular, at N = 5 all valid instances are settled by the all-rows certificate; at N = 6 the instances not so
settled are decided by the per-choice certificates (every choice of the one further row), all of which pass.

**Controls** [finite checks of the same program; they must fail and do]. The route cannot go below theta = 3/4 (the
object of the Remark below), so the controls are placed just below it:
- FP*(7, 499/700), structure (1^7): "valid 3051867 cert 3051855 unres 0 failcand 12"; exact thresholds theta* of the
  12 failures (check/lowobj7.py): 5/7 (6 instances, among them O_7), 14/19 (4), 8/11 (1) and 3/4 (1,
  the 7/4 object); 499/700 lies below all four.
- FP*(7, 524/700), structure (1^7): "valid 3036718 cert 3036717 unres 0 failcand 1"; the one failure is the 7/4 object
  (rows 31 47 79 115 117 121 126, caps 3; exact theta* = 3/4, x(theta*) = 3/8 on A u B and 3/4 on z, w = (1/3, ..., 1/3),
  max w(L) = 1 over allowed L).
- FP*(5, 419/700), structure (1^5), two further rows: "valid 87 ... failcand 22"; 21 of the 22 failing checks are the
  object O_5 (rows = the five 4-subsets of five items, caps 3) with different further rows. O_n fails exactly for
  theta < (n-2)/n: every allowed set has at most n - 2 items (each (n-1)-set is a row with cap n - 2), while
  x = (n - 2 - theta)/(n - 1) on every item gives sum x = n(n - 2 - theta)/(n - 1) > n - 2 iff theta < (n-2)/n; here
  419/700 < 3/5.
- FP*(6, 466/700), structure (1^6), one further row: "valid 8444 ... failcand 86"; 7 of the 86 failing checks are O_6
  (rows = the six 5-subsets, caps 4), failing exactly as 466/700 < 2/3.
(The (F2) and (F3) controls are placed below their own exact O_5, O_6 thresholds 3/5 and 2/3, which lie below 3/4.)
check/lowobj7.py (Python fractions) re-decides every control failure exactly: for each FAILCAND line it takes the
printed dual vector w, rounds it to a rational with denominator at most 12, computes A = max{w(L) : L allowed} exactly
and the exact theta* with w . x(theta*) = A; the instance is outside the hull for every theta < theta* at which it is
an instance (check/expected/out_lowobj7_ctrl499.txt, out_lowobj7_ctrl524.txt).

**Corollary 4.7** [PROVED-HERE, from Lemma 4.4 and (F2)-(F4)]. PS-W(7, 1299/700) holds.

Remark (lower bound for this method, not used; PROVED-HERE for the finite property). Let E consist of
seven singleton items A = {a1, a2, a3}, B = {b1, b2, b3} and z, with the seven rows {a} u B u {z} (a in A),
A u {b, z} (b in B) and A u B, all with cap 3. Every top-segment set (here: every subset) L obeying the caps has
|L| <= 3: if z is not in L, |L| = |L cap (A u B)| <= 3 by the row A u B; if z is in L and |L| >= 4, then
|L cap (A u B)| = 3; if L meets A in some a, the row {a} u B u {z} gives |L cap B| <= 1, so |L cap A| >= 2, and then L
meets no b (else the row A u {b, z} gives |L cap A| <= 1); so L contains A and z, and any row A u {b, z} has 4 > 3
items of L, a contradiction; if L misses A, then L cap (A u B) = B, and any row {a} u B u {z} contains the 4 > 3 items
B u {z} of L, a contradiction. The equations x(G) = 3 - theta give x = (3 - theta)/6 on A u B and (3 - theta)/3 on z
(seven independent rows; the program's control run lists this instance), in (0, 1) for theta near 3/4, with
sum x = 4(3 - theta)/3 > 3 for theta < 3/4. So FP*(7, theta) fails for theta < 3/4 (the hull of sets of size <= 3 has
coordinate sum <= 3), and the present route needs theta >= 3/4, delta >= 7/4. At (10, 7) the room is
13/7 - 7/4 = 3/28, and delta = 1299/700 exceeds 7/4 by 37/350. (Whether PS-W(7, delta) itself
fails for delta < 7/4 is not needed here and is not claimed.)

---------------------------------------------------------------------------------------------------------------------

## 5. The bound at (k,t) = (10,7)

**Lemma 4** [PROVED-HERE, from Lemma 2, Theorem Q''' and Corollary 4.7; exact arithmetic by hand, repeated in
check/arith10.py, output check/expected/out_arith10.txt]. Let k = 10, D = 19, t = 7 and beta = 15199/15200. For every
strict type s of 7 points in 19 coordinates and every p in K_s, X(p) contains a vector of coordinate sum at most
beta < 1.

*Proof.* V = D(t+1)/(2t) = 19 * 8/14 = 76/7 and c_7 = k/V = 2 * 7 * 10/(19 * 8) = 35/38. Put delta = 1299/700, so
k - 1 + delta = 9 + 1299/700 = 7599/700, and kappa = (7599/700 + 76/7)/2 = (7599/700 + 7600/700)/2 = 15199/1400. Then
kappa > 7599/700 = k - 1 + delta. Let s be a strict type. By Lemma 2 there is x in Delta_7 with A x >= V 1; put
u = (kappa/V) x. Then u >= 0, A u >= kappa 1 and sum u = kappa/V = (15199/1400)(7/76) = 15199/15200 = beta <= 1. By
Corollary 4.7, PS-W(7, 1299/700) holds, so Theorem Q''' (with t = 7, delta = 1299/700 and this kappa) gives, for every
p in K_s, a vector of X(p) with coordinate sum at most sum u = beta. QED

Remark (the threshold; not used beyond the numbers above). For general k, PS-W(7, delta) together with Lemma 2 gives
the conclusion of Lemma 4 iff k - 1 + delta < k/c_7 = D(t+1)/(2t) = 4(2k-1)/7, i.e. delta < (k+3)/7; at k = 10 this is
delta < 13/7, and delta = 1299/700 = 13/7 - 1/700. The inequality must be strict: Theorem Q''' needs kappa >
k - 1 + delta and sum u = kappa/V <= 1, and by Remark B no strict type can do better than V in general, since
Borda-balanced types have FR = c_7 exactly (so the non-strict case delta = 13/7 is not reached by this argument).

---------------------------------------------------------------------------------------------------------------------

## 6. Generic c-nets in D coordinates

**Definition (c-net)** [definition]. For 0 <= c < 1, a c-net in D coordinates is a finite set A contained in
Delta_D such that every x in R^D with x >= 0 and sum x <= c has some a in A with a_i > x_i for all i. A is generic
if no two distinct points of A share a value in any coordinate. (ABKKW, proof of Theorem 3, use such a set in 5
coordinates.)

**Lemma 5** [PROVED-HERE; the D-coordinate form of Lemma 4.1 of the note, same proof with 7 replaced by D]. Let D >= 2. For every 0 <= c < 1 there is a generic c-net A in D coordinates; if c >= 1/2 then
|A| >= D.

*Proof.* Choose an integer N with D/N < 1 - c and put theta = (1 - c - D/N)/(2D) > 0. Let
Y = { y in (1/N) Z^D : y >= 0, sum y < c + D/N } (finite), listed as y^1, ..., y^M. For y in Y put
delta_y = (1 - sum y)/D > (1 - c - D/N)/D = 2 theta and a_y = y + delta_y (1, ..., 1); then sum(a_y) = 1 and every
coordinate of a_y is >= delta_y > 2 theta. Write a^m = a_{y^m}.
*Net with margin.* For x >= 0 with sum x <= c let y_i = ceil(N x_i)/N. Then x_i <= y_i < x_i + 1/N, so y >= 0 and
sum y < sum x + D/N <= c + D/N: y is in Y, and (a_y)_i = y_i + delta_y > x_i + 2 theta for all i.
*Perturbation.* Let d = (1, ..., 1, -(D-1)) (sum 0; every d_i != 0 as D >= 2; max |d_i| = D - 1) and
a^m(sigma) = a^m + m sigma d. For fixed i and m != m', the equation a^m_i + m sigma d_i = a^{m'}_i + m' sigma d_i has
exactly one real solution sigma (the coefficient (m - m') d_i is nonzero), so only finitely many sigma are bad.
Choose sigma in (0, theta/((D-1)M)) not bad. Then sum_i a^m(sigma)_i = 1; |m sigma d_i| <= M sigma (D-1) < theta, so
every coordinate of a^m(sigma) exceeds 2 theta - theta > 0; A = {a^1(sigma), ..., a^M(sigma)} is contained in
Delta_D; distinct indices give points that differ in every coordinate (so A is generic and |A| = M); and for x as
above, with y^m = ceil(Nx)/N, a^m(sigma)_i > x_i + 2 theta - theta > x_i for all i. So A is a generic c-net.
*Size.* If c >= 1/2: for each coordinate i, x = c e_i (x >= 0, sum x = c) gives a point a^(i) of A with
a^(i)_i > c >= 1/2, so all other coordinates of a^(i) are < 1/2 (coordinate sum 1). For i != i', a^(i')_{i'} > 1/2 >
a^(i)_{i'}, so the D points a^(1), ..., a^(D) are pairwise distinct. QED

**The tournament T_A** [PROVED-HERE]. For a generic A contained in Delta_D, voter i ranks A by coordinate i (larger
value above); by genericity these are D linear orders, and T_A is their k-majority tournament (Definition 0.1):
a -> b iff a_i > b_i for at least k coordinates i.

**Lemma 6 (net lemma for m-sets)** [PROVED-HERE; the D-coordinate form of Lemma 4.2 (b) of the note, without its no-source
hypothesis]. Let A be a generic c-net in D = 2k - 1 coordinates and m >= 1. Assume
(H_m(c)): for every strict type s of m points in D coordinates and every p in K_s, X(p) contains a vector with
coordinate sum <= c. Then every m-subset P of A has a common beater z in A \ P.

*Proof.* Write P = {a_1, ..., a_m} and p = (a_1, ..., a_m). Let s be the type whose order s_i lists the labels by
increasing value of coordinate i (strict, as A is generic). Every a_j is in Delta_D and the coordinate orders of p are
those of s, so p is in K_s. By H_m(c) there is x in X(p) with x >= 0 and sum x <= c. The net gives z in A with
z_i > x_i for all i. For each j the set I_j = {i : x_i >= a_{j,i}} has at least k elements and z_i > x_i >= a_{j,i}
on I_j, so z is above a_j in at least k of the D = 2k - 1 orders: z -> a_j, and in particular z != a_j. So z is in
A \ P and beats every member of P. QED


## 7. Theorem

**Theorem 1** [PROVED-HERE, from Lemmas 0.4, 0.5, 2, 4, 5, 6, Lemmas S and P, Theorem Q''', Lemma W, Lemma C, the
lemmas of Section 4 and the certified finite steps (F1)-(F4)]. There is a 19-voter 10-majority tournament with
property S_7; it has no dominating set of at most 7 vertices. Hence F(10) >= 8, and F(k) >= 8 for every k >= 10.

*Proof.* Let k = 10, D = 19, t = 7, beta = 15199/15200 as in Lemma 4, and c = beta (so 1/2 <= c < 1). By Lemma 4, for
every strict type s of 7 points in 19 coordinates and every p in K_s, X(p) contains a vector of coordinate sum <= c:
this is H_7(c). Lemma 5 gives a generic c-net A in 19 coordinates with |A| >= 19 (c >= 1/2). By Lemma 6 (m = 7) every
7-subset of A has a common beater outside it, i.e. T_A has S_7. Since A is finite and nonempty with |A| >= 19 >= 7,
Lemma 0.4 (m = 7) gives gamma(T_A) >= 8. T_A is realised by the 19 linear orders of Section 6, so it is a
10-majority tournament and F(10) >= gamma(T_A) >= 8 (Definition 0.2). For k >= 10, Lemma 0.5 (append k - 10 pairs of
an order and its reverse) gives F(k) >= F(10) >= 8. QED

Exhaustiveness of the case splits. Theorem Q''' (d): F empty or not; (d2): for each i in F, r_{j,i} <= l_{i,1},
r_{j,i} > l_{i,s_i}, or neither. Lemma W: listed after its proof. Lemma C (ii): every g in [0, 1) lies in exactly one
cell [g_a, g_{a+1}); Lemma C (iii): the 10 cases are all pairs allowed by N_I >= 1, sum N_j >= 1, N_I + sum N_j <= 4.
Section 4: listed after Lemma 4.4; Lemma 4.5 (d)-(f) for the enumeration; Lemma 4.6 (d) for the further rows.
Remark B: none. Lemma S: none. Lemma P: N(x) = {0} or not.

Remarks. (1) Only 7-sets are used; smaller sets are handled by Lemma 0.4, so no source analysis and no product lemma
is needed. (2) The tournament is not explicit (the net size depends on Lemma 5's N), and no bound on its size is
stated. (3) Comparison bars: Ai-Yi v1 Corollary 2 gives F(k) >= floor((k+1)/2), i.e. F(10) >= 5, and F(k) >= 8 only
from k = 15; ABKKW's F(3) >= 4 with Lemma 0.5 gives F(10) >= 4; the F(8) >= 7 proof with Lemma 0.5 gives F(10) >= 7; ABKKW
Theorem 9 gives S_t at
k = 3t ceil(log_2 t), i.e. S_7 at k = 63; Ai-Yi v2 Theorem 1.1 gives F(k) = Theta(k log k) with no explicit small
values; Lin-Qin-Wang-Xia use the fractional bound (Lemma 2) inside an asymptotic argument (proof of Lemma 4.6 and
Theorem 4.1 there; their proof of Theorem 4.1 is explicit in n but, by a floating-point evaluation made in
review, gives S_6 only for about n >= 6185 voters, far above 19; no value for S_7 at 19 voters is stated there);
Charikar-Ramakrishnan-Wang arXiv:2504.20372 (Appendix A, Theorem 2) and arXiv:2608.06872 (Theorem 3) are asymptotic and
give nothing at 19 voters.

---------------------------------------------------------------------------------------------------------------------

## 8. Computations (programs in check/, expected outputs in check/expected/, commands in RUN_IT_YOURSELF.md)

Four program outputs are proof steps: (F1) check/cfail.py 4 43 25 2000; (F2), (F3), (F4) check/run_fp.sh (driving
check/fpNx.c built by check/build.sh) at theta = 599/700 for the 7 partitions of 5, the 11 partitions of 6 and the 15
partitions of 7. The others are controls or evidence.
check/cfail.py, check/arith10.py, check/lowobj7.py, check/frrand7.py and check/frlib.py use only the
Python standard library. check/fpNx.c uses only the C standard library; every decision it prints is made in exact
integer arithmetic (Lemmas 4.5, 4.6).
- check/fpNx.c: the enumerator, with one guard in the certificate line (each proposed weight is clamped to [0, 2]
  before scaling, NaN to 0), so that the integer weights of Lemma 4.6 (c) lie in [0, 2^21 + 3]; the exact checks
  (C1), (C2) do not depend on the guard. All results in check/expected/ come from this build.
- check/build.sh: clang -O2 -Wall -DN=5, 6, 7 (Apple clang 17.0.0, arm64; check/expected/out_build.txt).
- check/run_fp.sh, check/summarize.sh: the driver (one binary per block structure, nice -n 10, perl alarm 1800 s) and
  the DONE-line summary with per-N totals.
- check/cfail.py: (F1) and its controls at tau = 17/10 (1 case, 46 cells) and 27/16 (109 cells); outputs identical
  (byte for byte) to ../f8-lower/check/expected/out_cfail_4_*.txt.
- check/arith10.py: the arithmetic of Lemma 4, the bridge margin 121/140 and the control placement.
- check/lowobj7.py: exact re-decision of the control failures (theta* values).
- check/frrand7.py with check/frlib.py: exact FR with primal and dual certificates on 1000 random strict (10,7) types
  and 100 Borda-balanced ones (Remark B; seed 7).
- check/second/: the second program (written separately; see README.md).

---------------------------------------------------------------------------------------------------------------------

## 9. Corrections and notes (found in review after the text above was fixed; none changes the result)

1. Section 0, "Basic facts used without proof": the extreme value theorem, the Bolzano-Weierstrass theorem and the
   existence of a nonzero solution of an underdetermined homogeneous linear system are used by name, without a
   textbook reference; Hadamard's inequality is used only for the overflow bound of Lemma 4.6.
2. Wording: in Lemma 4.6 (c), read "max{x . w : w(L) <= 1 for every maximal allowed L, w >= 0}, proposes weights".
3. Lemma 4.4: for N <= 6 the branch "x has no active cut set at all" does not occur, since the rows of T are
   themselves active cut sets for x; a count made in review found 0 such instances.
4. Units: the first program (check/fpNx.c) counts instances of a redundant cover, the second program
   (check/second/fp7.c) counts instance orbits. In review the first program's instances were found to fall into
   exactly the second program's instance orbits, as equal sets, for the structures (1^6), (1^7), (2,1^5) and
   (2,2,1^3), and the counts agree unit for unit for structures with at most one singleton block.
5. Additional information from review: the step FP*(5, theta) with two further rows also fails at theta = 13/20,
   through an instance that is not O_5; so that step's own threshold lies in (13/20, 7/10]; it passes at 7/10, 3/4,
   4/5 and 599/700. The controls of Section 4 are valid as stated.
6. Expected-output formats: check/second/expected/out_control_74object.txt has "== theta" header lines and a fourth
   block (theta = 526/700) that the three commands of RUN_IT_YOURSELF.md do not print, and
   check/second/expected/out_verify_N5_N6.txt was written with an earlier output format of verify7.py (no "part 0/1"
   field, another order, one extra line for the structure (3,1,1) with 0 instances). All counts agree.
7. Comparison: the closest published statement is Lin-Qin-Wang-Xia, arXiv:2602.04815, Corollary 1.3 (profiles with no
   (k/(2k-1))-dominating committee, for a number of voters larger than an unspecified N). The new content here is
   the number of voters, 19.

## 10. Concordance with the note (version 0.2)

| here | in the note |
|---|---|
| Lemmas S, P, closed sets, relative-interior step (Section 0) | Appendix B (Lemmas B.1-B.4) |
| Lemma 1, Lemma 2, Remark B | Lemma 5.4, Lemma 5.5 (a), Remark 5.6 |
| PS-W, Theorem Q''' | Definition 5.7, Theorem 5.8 |
| Lemma 4 and Theorem 1 | Theorem 5.9 (case (i)) with Proposition 5.3; proof of Theorem 1.5 in Section 7.4 |
| Lemma 4.0, Remark L | Lemma 6.1 |
| Property W, Lemma W, Lemma C, C(4, 43/25), Corollary W4 | Definition 6.2, Lemma 6.3, Lemma 6.4, Proposition 6.5, Corollary 6.6 |
| Lemmas 4.1, 4.2, 4.3 | Lemmas 6.7, 6.8, 6.9 |
| FP*(N, theta) at t = 7, Lemma 4.4 | Definition 6.10 (written FP*_7(N, theta) there), Lemma 6.11 |
| Lemma 4.5 | Section 7.1 (Lemma 7.3) |
| Lemma 4.6 | Lemma 6.12 and the proof of Proposition 7.5 |
| (F2), (F3), (F4) | Proposition 7.5 |
| the Remark after Corollary 4.7 (the object with seven rows) | Remark 7.7 |
| Lemmas 5, 6 | Lemmas 5.1, 5.2 |

Notation: the note writes def_G(omega) for the deficit D_G(p), omega for an outcome p, n_i for the number s_i of
levels, h_{i,m} for T_{i,m}, l_{i,m} for the loss probabilities u_{i,m} (= pi_{i,m} in Lemma W), wt for the weight
Phi(M) of Lemma 4.5, and "further cut sets H" for the further rows E_l.

