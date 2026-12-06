# PROOF: a 15-voter 8-majority tournament with property S_6; hence F(8) >= 7, and F(k) >= 7 for every k >= 8

This file is the full written proof behind Theorem 1.4 of the note (version 0.2), in the form in which it was produced
and reviewed in the author's automated workflow; only the header, the labels of origin and the list of corrections at
the end were edited for this archive. The note (Sections 5-7) presents the same proof in a shorter and more uniform
notation; a concordance is given at the end. File names below (check/...) are relative to the folder holding this file.

Labels. **PROVED-HERE**: proved in full in this file. **KNOWN**: from the literature, cited exactly and used only where
it applies verbatim (every KNOWN step used below is also proved here). Three PROVED-HERE steps are finite computations
(tagged "finite step"); this file proves each reduction from the continuum to the finite check, and each check is
complete (no sampling, no cap) and decided in exact rational arithmetic:
- (F1) the case inequality C(4, 43/25) of Lemma C (10 cases x 2000 cells; check/cfail.py, Python fractions only);
- (F2) FP*(5, 3/4) and (F3) FP*(6, 3/4) of Section 4 (every block structure, every orbit of nonsingular row sets under
  the block-structure group, every cap vector, every further row; check/fpN.py and check/fp6tl_th.py). For every
  instance a convex combination of allowed sets is proposed by a linear-programming solver and then verified in
  Python fractions (Lemma 4.6); the solver's output is never used without that verification.
All three are re-decided by a second program written separately (check/second/; see README.md).

Places where (k, t, D) = (8, 6, 15) and delta = 7/4 enter:
1. Lemma 2': the strict inequality FR(s) < c_6 = 32/35 is needed, because (k - 1 + delta) c_6 / k = (35/4)(32/35)/8 = 1;
   it holds because D(t+1) = 105 is odd. Lemma 2' is proved from Lemma S, without LP duality.
2. Theorem Q''' (Section 2) is stated for general t.
3. Lemma W (M1-M4) and Lemma C are stated for general t; they are used at t = 4 with tau = 43/25 (for families with at
   most 4 pseudo-items). The grid form Lemma C (ii) is used (10 cases at t = 4).
4. Section 4: PS-W(6, 7/4) from W(4, 43/25), FP*(5, 3/4) and FP*(6, 3/4) by an induction on the number of
   pseudo-items, with a proof that the orbit enumeration is complete.
5. Lemma 4: c_6(8) = 32/35, kappa = (35/4 + 8/F*)/2, beta = ((35/32) F* + 1)/2 < 1 (F* not computed).
6. Lemmas 5 and 6: used with D = 15 and m = 6; |A| >= 15 >= 6 in Lemma 0.4.

Credits. Simplex-net method: N. Alon, G. Brightwell, H. A. Kierstead, A. V. Kostochka and P. Winkler (ABKKW),
"Dominating sets in k-majority tournaments", J. Combin. Theory Ser. B 96 (2006) 374-387, proof of Theorem 3.
Monotonicity of F: J. Ai and X. Yi, arXiv:2607.23148v2, Section 5, proof of Theorem 1.1 (also v1, proof of
Corollary 2). The inequality FR <= c_t (Lemma 2) and the template of rounding a fractional choice while matching its
marginals: Y. Lin, S. Qin, K. Wang and L. Xia, "Winning in the Limit: Average-Case Committee Selection with Many
Candidates", arXiv:2602.04815v1 (4 Feb 2026), proof of Lemma 4.6 (statement in Section 4, proof in Section 4.1
"Skipped Proofs of Lemmas 4.5 to 4.7"): for k score vectors over n voters, D_{i,j} is the number of voters v with
beta_{i,v} <= beta_{j,v}, so that D_{i,i} = n and D_{i,j} + D_{j,i} >= n; "By the minimax theorem" the best mixed
choice x satisfies min_i sum_j x_j D_{i,j} >= ((k+1)/(2k)) n; this is Lemma 2's inequality with their (k, n, D) our
(t, D, A). The vertex lemma (basic-solution count for a product of simplices cut by t equations) and the quantile
coupling of Lemma 4.2 are standard tools, re-proved here and not claimed as new.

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
nonzero solution (linear algebra).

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

**Lemma 2' (strict Borda bound when D(t+1) is odd)** [PROVED-HERE, from Lemma S, Lemma 1, Lemma 2, (EVT) and (BW)].
Let s be a strict type of t >= 1 points in D coordinates, 1 <= k <= D, V = D(t+1)/(2t), and suppose D(t+1) is odd.
Then there is x* in Delta_t with min_j (A x*)_j > V. Consequently u_s := (k / min_j (A x*)_j) x* satisfies u_s >= 0,
A u_s >= k 1 and 1^T u_s < k/V = c_t; so FR(s) < c_t.

*Proof.* The function m(x) = min_j (A x)_j is continuous on the closed and bounded set Delta_t, so by (EVT) it attains
its maximum V* at some x*. By Lemma 2, V* >= V. Suppose V* = V. For every integer n >= 1, (V + 1/n) 1 is not in
C_A = {A x - z : x in Delta_t, z >= 0} (otherwise some x in Delta_t has A x >= (V + 1/n) 1 and m(x) > V*). As in the
proof of Lemma 2, Lemma S gives a^(n) >= 0, a^(n) != 0, and y^(n) = a^(n)/(1^T a^(n)) in Delta_t with
y^(n) . (A x) < V + 1/n for every x in Delta_t; with x = e_{j'} this says (A^T y^(n))_{j'} < V + 1/n for every j'. By
(BW) a subsequence of (y^(n)) converges to some y; Delta_t is closed, so y is in Delta_t, and (A^T y)_{j'} <= V for
every j'. Then y^T A y = sum_{j'} y_{j'} (A^T y)_{j'} <= V (y >= 0, 1^T y = 1), while by the identity after Lemma 1 and
the Cauchy-Schwarz form, y^T A y = (D/2)(1 + |y|^2) >= (D/2)(1 + 1/t) = V, with equality only if y = (1/t) 1. Hence
y = (1/t) 1 and, by Lemma 1 (iii), (A^T y)_{j'} = B_{j'}/t <= V for every j'. By Lemma 1 (iv),
sum_{j'} B_{j'}/t = D(t+1)/2 = tV, so every B_{j'}/t equals V, that is B_{j'} = D(t+1)/2 for every j'. Borda scores are
integers and D(t+1) is odd: a contradiction. So V* > V. Then u_s = (k/V*) x* >= 0, A u_s = (k/V*) A x* >= k 1 and
1^T u_s = k/V* < k/V = 2tk/(D(t+1)) = c_t. QED

**Remark (no Borda-balanced types at (8,6))** [PROVED-HERE; not used beyond Lemma 2']. At (D, t) = (15, 6),
D(t+1) = 105 is odd, so no strict type is Borda-balanced (B_j = 105/2 is impossible) and Lemma 2' applies to every
strict type. check/frrand_s.py computes FR exactly (simplex in fractions, with a primal vector u and a dual vector y
checked exactly: u >= 0, A u >= k 1, y >= 0, A^T y <= 1, 1^T u = k 1^T y, which certifies FR(s) = 1^T u, since every
feasible u' has 1^T u' >= y^T A u' >= k 1^T y) on 1000 random strict (8,6) types: no value >= 32/35, largest 5744/6295
(check/expected/out_frrand_k8.txt). This is evidence for Lemma 2' (NUMERICAL), not a proof step.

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

**Theorem Q'''** [PROVED-HERE, using Lemma P]. Let s be a strict type of t >= 1 points in D >= 1 coordinates, 1 <= k <= D, and A as in Section 0.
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

## 4. Property PS-W(6, 7/4)

Throughout this section theta = 3/4 and delta = 1 + theta = 7/4 (the proofs of Lemmas 4.1-4.3 and 4.5-4.6 hold for any
theta in (0, 1)).

**Lemma 4.0 (loss form)** [PROVED-HERE]. For a family and an outcome p let
Lambda(p) = {(i,m) : m > p_i} (the *lost set*). Then: (a) for every cut set G, D_G(p) = |Lambda(p) cap G| - u(G), where
u(G) = sum_{(i,m) in G} u_{i,m}; (b) the lost sets are exactly the sets of pseudo-items that meet every block in a top
segment (a set {(i,m) : m >= b} for some 2 <= b <= s_i + 1), and p is determined by Lambda(p) (p_i = b - 1);
(c) a finitely supported law of outcomes has Pr[p_i = m] = w_{i,m} for all i, m iff its law of lost sets has
Pr[(i,m) in Lambda] = u_{i,m} for every pseudo-item (i,m).
*Proof.* (a) T_{i,m} - 1[p_i >= m] = (1 - u_{i,m}) - (1 - 1[m > p_i]) = 1[(i,m) in Lambda(p)] - u_{i,m}; sum over G.
(b) {m : m > p_i, 2 <= m <= s_i} = {m : m >= p_i + 1} with 2 <= p_i + 1 <= s_i + 1, and every b in {2, ..., s_i + 1}
arises from p_i = b - 1. (c) Pr[(i,m) in Lambda] = Pr[p_i < m] = Pr[p_i <= m - 1]; the numbers Pr[p_i <= m'] for
m' = 1, ..., s_i - 1 (with Pr[p_i <= s_i] = 1) determine the law of p_i, and u_{i,m} = sum_{m' < m} w_{i,m'}. QED

**Remark L (D <= Phi)** [PROVED-HERE]. For every outcome p and cut set G, D_G(p) <= Phi(p), where
Phi(p) = sum_{i in F} T_{i,p_i+1} is the potential of Section 3 (phi_i(l_{i,p}) = v_i({levels > l_{i,p}}) =
T_{i,p+1}). *Proof.* By Lemma 4.0 (a), D_G(p) = sum_{(i,m) in G} (1[(i,m) in Lambda(p)] - u_{i,m}). A term with (i,m)
lost has m >= p_i + 1, so it equals 1 - u_{i,m} = T_{i,m} <= T_{i,p_i+1} (T is decreasing in m); a term with (i,m) not
lost is -u_{i,m} <= 0 <= T_{i,p_i+1}. G meets each block at most once and every T_{i,p_i+1} >= 0, so D_G(p) <= Phi(p).
QED. Consequently, if W(n, tau) holds, every family with N <= n has a finitely supported law of outcomes with exact
marginals on whose support D_G(p) <= tau for every cut set G simultaneously.

**Block structures, top-segment sets, cells** [definitions]. A *block structure* is a finite set E of items
partitioned into blocks, each block a chain e_{i,1} < e_{i,2} < ... (bottom to top). A *top-segment set* is L contained
in E meeting every block in a top segment of its chain (possibly empty); a *cut set* is a subset of E with at most one
item of each block. U(E) = {x in [0,1]^E : x is non-decreasing along every chain}; its 0/1 points are exactly the
indicator vectors 1_L of top-segment sets L. For six cut sets G_1, ..., G_6 and c in Z^6 let
act(c) = {j : c_j < |G_j|} (the active rows) and
  R_c = {x in U(E) : x(G_j) <= c_j - theta for every j in act(c)},
  Y_c = {top-segment sets L : |L cap G_j| <= c_j for j = 1, ..., 6},
(for j not in act(c) the condition |L cap G_j| <= c_j holds for every L) and conv(Y_c) = conv{1_L : L in Y_c}. Write
CELL(E) for the statement: for every six cut sets of E and every c in Z^6, R_c is contained in conv(Y_c). The
pseudo-items of a family, block i ordered by m, form a block structure; its cut sets are the cut sets of the family,
and by Lemma 4.0 (b) its top-segment sets are the lost sets.

**Lemma 4.1 (cells give PS-W)** [PROVED-HERE]. If CELL(E) holds for the pseudo-item set E
of a family, then for every six cut sets G_1, ..., G_6 there is a finitely supported law of outcomes with exact
marginals and D_{G_j}(p) <= 1 + theta on its support for every j.
*Proof.* The loss vector u = (u_{i,m}) is in U(E) (u_{i,m} is increasing in m and lies in (0,1)). Put
c_j = ceil(u(G_j) + theta). Then u(G_j) <= c_j - theta, so u is in R_c, and c_j < u(G_j) + theta + 1. By CELL(E),
u = sum_L lambda_L 1_L, a convex combination of finitely many L in Y_c. By Lemma 4.0 (b), (c) this is a finitely
supported law of outcomes (through their lost sets) with exact marginals, and every L in it has, by Lemma 4.0 (a),
D_{G_j} = |L cap G_j| - u(G_j) <= c_j - u(G_j) < 1 + theta. QED

**Lemma 4.2 (trimming)** [PROVED-HERE]. Let z be in conv(Y_c), x in U(E) and x <= z coordinatewise. Then x is in
conv(Y_c).
*Proof.* Write z = sum_L lambda_L 1_L (finitely many L in Y_c, lambda_L > 0, sum 1), a law of a random top-segment set
L. We lower the marginals one block at a time. Fix a block with chain e_1 < ... < e_s and let b in {1, ..., s+1} be
the index of the lowest item of L in it (b = s + 1 if L misses the block), so L meets the block in {e_m : m >= b} and
Pr[b <= m] = z_{e_m}. Put F_z(m) = z_{e_m}, F_x(m) = x_{e_m} for m <= s and F_z(s+1) = F_x(s+1) = 1: both are
non-decreasing functions from {1, ..., s+1} to [0, 1] ending at 1 (x and z are in U(E)), i.e. distribution functions,
and F_x <= F_z. For w in [0, 1) put b(w) = min{m : w < F_z(m)} and b'(w) = min{m : w < F_x(m)}; F_x <= F_z gives
b'(w) >= b(w). For w uniform on [0, 1), b(w) has distribution function F_z and b'(w) has F_x, and the pair takes
finitely many values; let K(b, .) be the conditional law of b' given b (for the finitely many b of positive
probability). Replace L by L', equal to L outside the block and meeting the block in {e_m : m >= b'}, b' drawn from
K(b, .). L' is a top-segment set contained in L, so |L' cap G_j| <= |L cap G_j| <= c_j: L' is in Y_c. The resulting law is
finitely supported, its marginals outside the block are unchanged, and inside the block Pr[e_m in L'] =
Pr[b' <= m] = x_{e_m}. Doing this for every block gives a finitely supported law on Y_c with marginals x. QED

**Lemma 4.3 (merging classes)** [PROVED-HERE]. Let y be in R_c (for cut sets
G_1..G_6 of E). Let E0 = {e : y_e = 0}, E1 = {e : y_e = 1}, and call a *class* a maximal set of items of one block with
one common value in (0, 1); as y is non-decreasing along chains, in each block E0 is a bottom segment, E1 a top
segment, and each class a run of consecutive items. Let E' be the block structure with one item per class, the
classes of a block forming a chain ordered by value; G'_j = the classes meeting G_j; c'_j = c_j - |G_j cap E1|;
y'_K = the value of class K. Then:
(a) |E'| <= |E|, with equality only if E0 and E1 are empty and every class is a single item;
(b) each G'_j is a cut set of E', and each class in G'_j meets G_j in exactly one item;
(c) y' is in the cell polytope R'_{c'} of E' (for G'_1..G'_6 and c', with act'(c') = {j : c'_j < |G'_j|}), and y' is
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

**FP*(N, theta)** [definition]. Let N be 5 or 6. An *instance* consists of: a block structure E with N
items; N distinct cut sets G_j (j in T) of E with |G_j| >= 2 whose N x N 0/1 incidence matrix M_T (row j = indicator
of G_j) is nonsingular; integers c_j with 1 <= c_j <= |G_j| - 1 (j in T) such that x = M_T^{-1}(c_T - theta 1)
satisfies 0 < x_e < 1 for every e and is strictly increasing along every chain; and, if N = 5, one further cut set E_1
with |E_1| >= 2 and cap c*(E_1) = ceil(x(E_1) + theta) < |E_1|, or no further set. FP*(N, theta) asserts that for
every instance x is in the convex hull of the indicator vectors of the top-segment sets L with |L cap G_j| <= c_j for
j in T and |L cap E_1| <= c*(E_1) (if E_1 is present).

**Lemma 4.4 (induction)** [PROVED-HERE, from Corollary W4, Remark L and Lemmas
4.0-4.3 and P]. If FP*(5, 3/4) and FP*(6, 3/4) hold, then CELL(E) holds for every block structure E with |E| <= 6.
Hence (Lemma 4.1, with t = 6 cut sets and N <= 6 pseudo-items) PS-W(6, 7/4) holds.
*Proof.* Induction on |E|.
*Base, |E| <= 4.* Let y be in R_c and form E', G'_j, c', y' as in Lemma 4.3; |E'| <= 4. If E' is empty, y = 1_L for a
top-segment set L, and for j in act(c), |L cap G_j| = y(G_j) <= c_j - theta < c_j, so L is in Y_c and y is in
conv(Y_c). Otherwise, for each block of E' whose classes have values a_1 < ... < a_r (all in (0, 1)) take a probability
vector on r + 1 levels 1 < ... < r + 1 with weights a_1, a_2 - a_1, ..., a_r - a_{r-1}, 1 - a_r (all positive). This
is a family whose pseudo-item set is E' (pseudo-item (i, m) = the (m-1)-th class of the block) and whose loss vector
is y' (u_{i,m} = a_{m-1}); it has N = |E'| <= 4. By Corollary W4 (W(4, 43/25)) and Remark L there is a finitely
supported law of outcomes with exact marginals and D_{G'_j}(p) <= 43/25 for every j on its support; by Lemma 4.0 its
lost sets L' (top-segment sets of E') have marginals y' and |L' cap G'_j| <= y'(G'_j) + 43/25. For j in act'(c'),
y'(G'_j) <= c'_j - 3/4, so |L' cap G'_j| <= c'_j + 97/100 < c'_j + 1, hence |L' cap G'_j| <= c'_j; for j not in
act'(c') this holds for every L'. So y' is in conv(Y'_{c'}), and y is in conv(Y_c) by Lemma 4.3 (d).
*Step, |E| = N in {5, 6}*, assuming CELL for every block structure with fewer items. R_c is bounded and given by
finitely many linear inequalities; if it is empty there is nothing to prove, and otherwise by Lemma P every point of
R_c is a convex combination of finitely many vertices of R_c. conv(Y_c) is convex, so it suffices to show that every
vertex x of R_c is in conv(Y_c).
Case A: x has a coordinate equal to 0 or 1, or two equal coordinates in one block. Then Lemma 4.3 (a), (c) gives
|E'| < N and x' in R'_{c'}; by the induction hypothesis (the base if |E'| <= 4; the step for 5 items if N = 6 and
|E'| = 5) x' is in conv(Y'_{c'}), so x is in conv(Y_c) by Lemma 4.3 (d).
Case B: 0 < x < 1 and x strictly increasing along every chain. Let Z = {j in act(c) : x(G_j) = c_j - theta}. If the
indicator vectors of the G_j, j in Z, did not span R^E, there would be d != 0 orthogonal to all of them; for small
eps > 0 both x + eps d and x - eps d lie in U(E) (all inequalities defining U(E) are strict at x), satisfy the rows in
Z with equality and the other active rows (strict at x) as well, so x would be the midpoint of two distinct points of
R_c, not a vertex. So Z contains N rows with linearly independent indicator vectors; call this set T. Its rows are
distinct nonzero sets and M_T is nonsingular. For j in T, 0 < x(G_j) < |G_j| and c_j = x(G_j) + theta is an integer
with theta < c_j < |G_j| + theta, so 1 <= c_j <= |G_j|; as j is active, c_j <= |G_j| - 1, so |G_j| >= 2; and
x = M_T^{-1}(c_T - theta 1). If N = 5, let j0 be the row not in T. If j0 is in act(c), then x(G_{j0}) <= c_{j0} -
theta, so c_{j0} >= c*(G_{j0}) := ceil(x(G_{j0}) + theta); if j0 is not in act(c), its condition is void. Let
Y* = {top-segment L : |L cap G_j| <= c_j for j in T, and |L cap G_{j0}| <= c*(G_{j0}) if |G_{j0}| >= 2 and
c*(G_{j0}) < |G_{j0}|} (for N = 6 only the rows of T). In every case Y* is contained in Y_c: the conditions of the rows
in T are those of Y_c, and the condition of row j0 in Y_c is void or implied by the one in Y* (|G| <= 1 gives
|L cap G| <= 1 <= c*(G), so such a row imposes nothing). The data (E, T, c_T, and G_{j0} if it imposes a cap) form an
instance of FP*(N, 3/4) with point x, so FP*(N, 3/4) gives x in conv(Y*), contained in conv(Y_c). QED

Exhaustiveness: base or step; R_c empty or not; for a vertex, Case A or Case B (B is the negation of A); for row j0,
active or not, |G_{j0}| >= 2 with c* < |G_{j0}| or not.

**Lemma 4.5 (symmetry and complete orbit enumeration)** [PROVED-HERE].
(a) *Normal form.* Every block structure on N items is carried, by a bijection of items that maps blocks to blocks and
preserves the chain orders, to the structure whose blocks are consecutive index ranges 0..N-1 with sizes listed in
non-increasing order, each chain in increasing index order (bottom to top). Such bijections carry cut sets to cut
sets, top-segment sets to top-segment sets, nonsingular row sets to nonsingular row sets and the open domain
{0 < x < 1, strictly increasing along chains} to itself, so they carry FP* instances to FP* instances with the same
answer. The size lists are the partitions of N: 7 for N = 5 ((1^5), (2,1^3), (2,2,1), (3,1,1), (3,2), (4,1), (5)) and
11 for N = 6 ((1^6), (2,1^4), (2,2,1,1), (2,2,2), (3,1^3), (3,2,1), (3,3), (4,1,1), (4,2), (5,1), (6)).
(b) *Group.* Let Gamma be the group of item permutations that map each block onto a block of the same size, the a-th
item of the chain to the a-th item. By (a), gamma in Gamma maps instances to instances with the same answer (the caps
c_j travel with their rows, and x moves with the items).
(c) *Encoding.* A cut set with >= 2 items is a bitmask (an integer below 2^N); an N-set of distinct rows is the
increasing tuple S = (s_1 < ... < s_N) of its masks. S is *canonical* if no gamma in Gamma makes the increasing tuple
sorted(gamma S) lexicographically smaller than S. Every Gamma-orbit of N-sets of rows contains a canonical tuple (its
lexicographically least sorted image).
(d) *Prefix lemma.* If S = (s_1, ..., s_n) is canonical, so is P = (s_1, ..., s_{n-1}). Suppose not: some gamma gives
Q = sorted(gamma P) = (q_1 < ... < q_{n-1}) < P; let i be the first index with q_i != s_i, so q_i < s_i and q_l = s_l
for l < i. Let a = gamma(s_n); a differs from every q_l (gamma is injective on masks), and sorted(gamma S) is Q with a
inserted, at position p say (q_{p-1} < a < q_p). If p > i, sorted(gamma S) agrees with Q in positions 1..i, so it
agrees with S before i and is smaller at i. If p <= i, it agrees with S before p and has a < q_p <= s_p at position p
(q_p = s_p if p < i, q_i < s_i if p = i). Either way sorted(gamma S) < S, contradicting canonicity.
(e) *Completeness of the generation.* check/fpN.py (and check/fp6tl_th.py for the structure (1^6)) runs a depth-first
search from the empty tuple that extends a tuple P by every admissible mask r > last(P) such that P + (r) has linearly
independent rows (exact integer rank) and is canonical (checked against all of Gamma). Every prefix of an independent
set of rows is independent and, by (d), every prefix of a canonical tuple is canonical; so, by induction on the
length, the search visits every canonical tuple of N independent rows. For each visited tuple it processes every
c_T in the box 1 <= c_j <= |G_j| - 1. (fp6tl_th.py first lists all canonical independent prefixes of length 3 and
then continues from each; with one part, it continues from all of them.) Hence, with (a)-(c), every FP* instance is
carried by an item bijection to a processed (tuple, c_T) pair with the same answer, and, for N = 5, for each such pair
every mask of a cut set E_1 with >= 2 items and c*(E_1) < |E_1| is tested (if there is none, the instance without a
further set is tested; if there is one, the instance without a further set is implied, its hull being larger).
(f) *Self-check (evidence, not a proof step).* check/orbitcheck.py compares the generation with a brute-force orbit
count over all row sets for the group S_N at N = 4, 5 (20 and 515 orbits, sets equal; check/expected/out_orbitcheck.txt),
and check/orbitcheck_blocks.py does the same for the groups of the block structures (2,1^3), (2,2,1), (3,1,1),
(2,2,2), (3,1^3), (3,2,1), (4,1,1), (2,2,1,1): orbit counts 1059, 287, 84, 3976, 15327, 6582, 382, 70142, equal to
the brute-force counts and to the orbit counts of the runs below (check/expected/extra/out_orbitcheck_blocks.txt).

**Lemma 4.6 (membership certificates)** [PROVED-HERE]. For each processed instance the programs compute x exactly
(Gauss-Jordan inversion of M_T in Python fractions), keep it iff 0 < x < 1 and x is strictly increasing along chains
(exact comparisons), compute the caps c* = ceil(x(E) + theta) exactly, and list the allowed top-segment sets exactly
(integer bit counts). An LP solver (HiGHS through scipy) proposes weights lambda_L; each is replaced by a nearby
rational >= 0, and the vector is divided by its sum. The program then checks in exact rational arithmetic that
sum_L lambda_L 1_L >= x in every coordinate. If this check holds, z = sum_L lambda_L 1_L is in the hull of the allowed
sets and x <= z with x in U(E), so x is in the hull by Lemma 4.2 (applied with the instance's rows and caps). If it
fails, the instance is written out as BAD or UNVERIFIED and is not counted as passed. Floating point enters only the
proposal of lambda, never a decision.

**FP*(5, 3/4) and FP*(6, 3/4)** [PROVED-HERE, finite steps (F2), (F3); Lemmas 4.5 and 4.6; exact]. Results
(check/expected/key_*.txt hold the DONE lines; all with 0 BAD or UNVERIFIED lines):
FP*(5, 3/4): (1^5): 515 orbits of nonsingular row sets, 12725 (row set, c) pairs, 71 instances, 1468 tests with a
further set, all passed; (2,1^3): 1059 orbits, 10801 pairs, 15 instances, 229 tests, all passed; (2,2,1): 287 orbits,
1027 pairs, 1 instance, 11 tests, all passed; (3,1,1): 84 orbits, 282 pairs, 0 instances; (3,2), (4,1), (5): no
nonsingular row set (0 orbits). Reason, checked by hand as well: in a structure with exactly two blocks every row
with >= 2 items has exactly one item in each block, so the vector equal to 1 on the first block and -1 on the second
is orthogonal to every row and N rows have rank < N; in a structure with one block no row has >= 2 items. The same
holds for (3,3), (4,2), (5,1), (6) below.
FP*(6, 3/4): (1^6) by check/fp6tl_th.py: 37333 orbits, 5035869 pairs, 4478 instances, all passed;
(2,1^4): 119679 orbits, 6875271 pairs, 2387 instances, all passed; (2,2,1,1): 70142 orbits, 1491436 pairs, 239
instances, all passed; (2,2,2): 3976 orbits, 25082 pairs, 5 instances, all passed; (3,1^3): 15327 orbits, 279186
pairs, 5 instances, all passed; (3,2,1): 6582 orbits, 34284 pairs, 0 instances; (4,1,1): 382 orbits, 1712 pairs, 0
instances; (3,3), (4,2), (5,1), (6): no nonsingular row set (0 orbits).
Controls (same programs): FP*(5, 59/100) fails (6 BAD tests, all at the object O_5 below: rows = the five 4-subsets of
5 two-level items, c = 3, x = 241/400 on every item); FP*(5, 7/12) fails at O_5 (x = 29/48); FP*(6, 13/20) fails on the
slice holding O_6 (rows = the six 5-subsets of 6 two-level items, c = 4, x = 67/100; 1 UNVERIFIED of 4 instances in
that slice). These are genuine failures: in O_n every set of n - 1 items is a row with cap n - 2, so every allowed set
has at most n - 2 items, while sum_e x_e = n x > n - 2. (Not a proof step: in runs made while the proof was prepared, whose outputs are not in this archive, the same programs
at theta = 41/60 reported 0 failures on every block structure; so these controls sit just below the checked
property's threshold, which would lie in (59/100, 41/60] for N = 5 and in (13/20, 41/60] for N = 6.)

**Corollary 4.7** [PROVED-HERE, from Lemma 4.4 and (F2), (F3)]. PS-W(6, 7/4) holds.

Remark (lower bound, not used; PROVED-HERE, check/lowobj.py). For n = 4, 5, 6 the family O_n (n two-level blocks with
the same loss probability x, cut sets = the n sets of n - 1 pseudo-items) shows that PS-W(6, delta) fails for
delta < 2 - 2/n, i.e. for delta < 5/3 (n = 6). So PS-W cannot give S_6 at k = 7, where Lemma 4's arithmetic would need
delta <= 19/12 < 5/3. (O_n is a family with cut sets; it is not shown to arise from a vertex of Q for a (7,6) type.)

---------------------------------------------------------------------------------------------------------------------

## 5. The bound at (k,t) = (8,6)

**Lemma 4** [PROVED-HERE, from Lemma 2', Theorem Q''' and Corollary 4.7; arithmetic by hand, repeated in
check/second/expected/out_arith.txt]. Let k = 8, D = 15, t = 6. There is beta < 1 such that for every strict type s of 6
points in 15 coordinates and every p in K_s, X(p) contains a vector of coordinate sum at most beta.

*Proof.* c_6 = 2 * 6 * 8/(15 * 7) = 96/105 = 32/35, and D(t+1) = 15 * 7 = 105 is odd. For every strict type s,
Lemma 2' gives u_s >= 0 with A u_s >= 8 * 1 and 1^T u_s < 32/35; 1^T u_s > 0 because u_s = 0 would give 0 >= 8. There
are finitely many strict types ((6!)^15), so F* := max_s 1^T u_s exists and 0 < F* < 32/35, i.e. (35/32) F* < 1. Put
delta = 7/4, so k - 1 + delta = 7 + 7/4 = 35/4 and (k - 1 + delta)/k = 35/32. Put kappa = (35/4 + 8/F*)/2; as
8/F* > 8 * 35/32 = 35/4, kappa > 35/4 = k - 1 + delta. Put beta = (kappa/8) F* = ((35/32) F* + 1)/2 < 1. For a strict
type s let u = (kappa/8) u_s. Then u >= 0, A u = (kappa/8) A u_s >= kappa 1, and sum u = (kappa/8) 1^T u_s <=
(kappa/8) F* = beta < 1. By Corollary 4.7, PS-W(6, 7/4) holds, so Theorem Q''' (with delta = 7/4 and this kappa)
gives, for every p in K_s, a vector of X(p) with coordinate sum at most sum u <= beta. QED

Remark (not used). The equality (35/32)(32/35) = 1 is why the strict inequality of Lemma 2' is needed; F* and beta are
not computed, so the net below is not explicit. In general PS-W(6, delta) gives the conclusion of Lemma 4 at k iff
delta <= (2k + 5)/12 (D(t+1) = 7(2k-1) is always odd; values 5/4, 17/12, 19/12, 7/4, 23/12, 25/12 for k = 5..10,
check/second/expected/out_arith.txt).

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

**Theorem 1** [PROVED-HERE, from Lemmas 0.4, 0.5, 2', 4, 5, 6, Lemmas S and P, Theorem Q''', Lemma W, Lemma C, the
lemmas of Section 4 and the certified finite steps (F1)-(F3)]. There is a 15-voter 8-majority tournament with
property S_6; it has no dominating set of at most 6 vertices. Hence F(8) >= 7, and F(k) >= 7 for every k >= 8.

*Proof.* Let k = 8, D = 15, t = 6, and let beta < 1 be as in Lemma 4; put c = max(beta, 1/2), so 1/2 <= c < 1. By
Lemma 4, for every strict type s of 6 points in 15 coordinates and every p in K_s, X(p) contains a vector of
coordinate sum <= beta <= c: this is H_6(c). Lemma 5 gives a generic c-net A in 15 coordinates with |A| >= 15
(c >= 1/2). By Lemma 6 (m = 6) every 6-subset of A has a common beater outside it, i.e. T_A has S_6. Since A is finite
and nonempty with |A| >= 15 >= 6, Lemma 0.4 (m = 6) gives gamma(T_A) >= 7. T_A is realised by the 15 linear orders of
Section 6, so it is an 8-majority tournament and F(8) >= gamma(T_A) >= 7 (Definition 0.2). For k >= 8, Lemma 0.5
(append k - 8 pairs of an order and its reverse) gives F(k) >= F(8) >= 7. QED

Exhaustiveness of the case splits. Theorem Q''' (d): F empty or not; (d2): for each i in F, r_{j,i} <= l_{i,1},
r_{j,i} > l_{i,s_i}, or neither. Lemma W: listed after its proof. Lemma C (ii): every g in [0, 1) lies in exactly one
cell [g_a, g_{a+1}); Lemma C (iii): the 10 cases are all pairs allowed by N_I >= 1, sum N_j >= 1, N_I + sum N_j <= 4.
Section 4: listed after Lemma 4.4; Lemma 4.5 (e) for the enumeration. Lemma 2': V* > V or V* = V (refuted). Lemma S:
none. Lemma P: N(x) = {0} or not.

Remarks. (1) Only 6-sets are used; smaller sets are handled by Lemma 0.4, so no source analysis and no product lemma
is needed. (2) The tournament is not explicit (F* is not computed, and the net size depends on Lemma 5's N), and no
bound on its size is stated. (3) Comparison bars: Ai-Yi v1 Corollary 2 gives F(k) >= floor((k+1)/2), i.e. F(8) >= 4
and F(k) >= 7 from k = 13; ABKKW's F(3) >= 4 with Lemma 0.5 gives F(8) >= 4; Theorem 1.3 of the note (F(4) >= 6) with Lemma 0.5 gives
F(8) >= 6; ABKKW Theorem 9 gives S_t at
k = 3t ceil(log_2 t), i.e. S_6 at k = 54; Ai-Yi v2 Theorem 1.1 gives F(k) = Theta(k log k) with no explicit small
values; Lin-Qin-Wang-Xia use the fractional bound (Lemma 2) inside an asymptotic argument (proof of Lemma 4.6 and
Theorem 4.1 there), not a statement for 15 voters.

---------------------------------------------------------------------------------------------------------------------

## 8. Computations (programs in check/, expected outputs in check/expected/, commands in RUN_IT_YOURSELF.md)

Three program outputs are proof steps: (F1) check/cfail.py 4 43 25 2000; (F2) check/fpN.py 5 B 3/4 for the 7
partitions B of 5; (F3) check/fp6tl_th.py 0 1 ... 3/4 (structure (1^6)) and check/fpN.py 6 B 3/4 for the other 10
partitions B of 6. The others are controls or evidence.
check/cfail.py, check/lowobj.py and check/frrand_s.py use only the Python standard library;
check/fpN.py, check/fp6tl_th.py and check/orbitcheck.py import numpy (check/orbitcheck_blocks.py needs only the standard library) (and scipy for the LP proposals), but every
decision they print is made in exact integer or rational arithmetic (Lemmas 4.5 (e), 4.6).
- check/cfail.py: (F1) and its controls at tau = 17/10 (1 case, 46 cells) and 27/16 (109 cells).
- check/fpN.py, check/fp6tl_th.py: (F2), (F3) and the controls at theta = 59/100, 7/12 (N = 5) and 13/20 (the slice
  of the (1^6) run that holds O_6).
- check/second/arith.py: c_6(k), the parity of D(t+1) and the thresholds (2k+5)/12 for k = 5..10.
- check/lowobj.py: the objects O_4, O_5, O_6 and K4 of the Remark after Corollary 4.7.
- check/orbitcheck.py, check/orbitcheck_blocks.py: the self-checks of Lemma 4.5 (f).
- check/frrand_s.py: exact FR with primal and dual certificates on 1000 random strict (8,6) types (Remark after
  Lemma 2').
- check/second/: the second program (written separately; see README.md).

---------------------------------------------------------------------------------------------------------------------

## 9. Corrections and notes (found in review after the text above was fixed; none changes the result)

1. Section 0, "Basic facts used without proof": the extreme value theorem, the Bolzano-Weierstrass theorem and the
   existence of a nonzero solution of an underdetermined homogeneous linear system are used by name, without a
   textbook reference.
2. Lemma 4.2 is stated for Y_c but is applied in Lemma 4.6 to the allowed family Y* of an instance. Its proof uses only
   that the family is the set of top-segment sets obeying upper caps |L cap H_l| <= b_l on finitely many subsets H_l,
   so it holds, with the same proof, for every such family (the F(10) >= 8 proof and the note state it in this form).
3. check/fp6tl_th.py: its docstring and its default value describe theta = 11/12; the proof runs it with the
   argument 3/4 (RUN_IT_YOURSELF.md).
4. The second program's certify.py first tests all further cut sets at once (a stronger, sufficient condition) and
   tests single further sets only where that fails (104 single-set checks for (1^5), no failure).
5. Additional information from review: at theta = 13/20 the full (1^6) run has 3 instance orbits not in the hull (O_6
   and two others), consistent with the one-slice control of Section 4.
6. Comparison (Section 7, Remarks): Lin-Qin-Wang-Xia's proof of their Theorem 4.1 is explicit in the number n of
   voters; by a floating-point evaluation made in review it gives property S_6 only for about n >= 6185 voters.

## 10. Concordance with the note (version 0.2)

| here | in the note |
|---|---|
| Lemmas S, P, closed sets, relative-interior step (Section 0) | Appendix B (Lemmas B.1-B.4) |
| Lemma 1, Lemma 2, Lemma 2' | Lemma 5.4, Lemma 5.5 (a), (b) |
| PS-W, Theorem Q''' | Definition 5.7, Theorem 5.8 |
| Lemma 4 and Theorem 1 | Theorem 5.9 (case (ii)) with Proposition 5.3; proof of Theorem 1.4 in Section 7.4 |
| Lemma 4.0, Remark L | Lemma 6.1 |
| Property W, Lemma W, Lemma C, C(4, 43/25), Corollary W4 | Definition 6.2, Lemma 6.3, Lemma 6.4, Proposition 6.5, Corollary 6.6 |
| Lemmas 4.1, 4.2, 4.3 | Lemmas 6.7, 6.8, 6.9 |
| FP*(N, theta), Lemma 4.4 | Definition 6.10 (written FP*_6(N, theta) there), Lemma 6.11 |
| Lemma 4.5, Lemma 4.6 | Section 7.1 (Lemma 7.2) and Lemma 6.12 |
| (F2), (F3) | Proposition 7.4 and Table 1 |
| Lemmas 5, 6 | Lemmas 5.1, 5.2 |

Notation: the note writes def_G(omega) for the deficit D_G(p), omega for an outcome p, n_i for the number s_i of
levels, h_{i,m} for T_{i,m}, and l_{i,m} for the loss probabilities u_{i,m} (= pi_{i,m} in Lemma W).

