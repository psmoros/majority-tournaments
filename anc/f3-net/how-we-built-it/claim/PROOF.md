# PROOF: F(3) >= 5 via the direct net lemma (route R1)

Labels. **PROVED-HERE**: proved in full in this file. **KNOWN**: taken from the literature, with a citation.
**COMPUTED**: a finite exact statement established by the programs in check/ (Section 5 says exactly which
statement and how it is checked). No step uses floating point or an LP solver.

Method credit: the simplex-net argument is that of N. Alon, G. Brightwell, H. A. Kierstead, A. V. Kostochka and
P. Winkler (ABKKW), "Dominating sets in k-majority tournaments", J. Combin. Theory Ser. B 96 (2006) 374-387, proof of
Theorem 3, where it is used for 3-sets (giving F(3) >= 4). Here it is applied to 4-sets, without clones.

**Theorem.** There is a five-voter majority tournament with no dominating set of size at most 4. Hence F(3) >= 5.

Structure: Section 0 (definitions), Section 1 (the beater cost V and its pieces on an order type), Section 2
(certificates), Section 3 (generic nets), Section 4 (the net lemma and the proof of the Theorem, given Statement C),
Section 5 (Statement C: what the computation establishes and how check/verify_certs.py checks it), Section 6
(supplementary exact facts, not needed for the Theorem).

Conventions used throughout (they are literally those of check/verify_certs.py): points are labelled 0,1,2,3
(t = 4 in general t), coordinates are indexed 0,...,4, ranks are 0-based (rank 0 = largest value).

---------------------------------------------------------------------------------------------------------------------

## 0. Definitions

**Definition 0.1 (five-voter majority tournament)** [KNOWN, definition; ABKKW 2006, Section 1: "the tournament T
realized by the orders P_1,...,P_{2k-1} is the tournament on V in which an ordered pair uv is a directed edge if and
only if u lies above v in at least k of the orders"]. Let W be a finite set and >_0,...,>_4 linear orders on W
(repetitions allowed). The majority tournament T has an arc u -> v iff |{i : u >_i v}| >= 3. For u != v,
|{i : u >_i v}| + |{i : v >_i u}| = 5, so exactly one of u -> v, v -> u holds and T is a tournament. These are
ABKKW's 3-majority tournaments (k = 3, 2k-1 = 5 orders).

**Definition 0.2** [KNOWN, definition; ABKKW 2006, Section 1]. D is a *dominating set* of T if every v not in D has
some d in D with d -> v. gamma(T) is the least size of a dominating set. F(3) is the maximum (supremum) of gamma(T)
over all five-voter majority tournaments T.

(If one uses the reverse convention, "every v not in D has d in D with v -> d", the value of F(3) does not change:
reversing all five orders reverses every arc of T and gives again a five-voter majority tournament.)

**Definition 0.3.** T has property S_t if every t-set U of vertices has some z not in U with z -> u for all u in U.

**Lemma 0.4** [PROVED-HERE]. Let T be a tournament on W.
(a) A set U is not dominating iff some z not in U beats every member of U.
(b) If |W| >= t >= 1 and T has S_t, then T has S_s for every 1 <= s <= t, |W| >= t+1, and gamma(T) >= t+1.

*Proof.* (a) U is not dominating iff there is z not in U such that no u in U has u -> z; as z != u and T is a
tournament, "not u -> z" means z -> u. (b) Given an s-set U, extend it to a t-set U' (possible since |W| >= t); a
z not in U' beating all of U' is not in U and beats all of U. Applying S_t to one t-set gives a vertex outside it,
so |W| >= t+1. By (a) and S_1,...,S_t, no set of size at most t is dominating, so gamma(T) >= t+1. QED

---------------------------------------------------------------------------------------------------------------------

## 1. The beater cost V; order types; pieces

Delta = {p in R^5 : p_i >= 0, p_0+...+p_4 = 1}. For p = (p_0,...,p_{t-1}) in Delta^t write p_{j,i} (or p[j][i]) for
coordinate i of point j. Put

  X(p) = { x in R^5 : x >= 0, and for every j, |{i : x_i >= p_{j,i}}| >= 3 },    V(p) = inf { sum_i x_i : x in X(p) }.

For a choice T = (T_0,...,T_{t-1}) of 3-subsets of {0,...,4} put m_i(T,p) = max({0} U {p_{j,i} : i in T_j}) and
Phi_T(p) = sum_i m_i(T,p).

**Lemma 1.1 (attainment; 3-set form)** [PROVED-HERE]. For every p in Delta^t the infimum is attained and
V(p) = min over T of Phi_T(p). An optimal x is m(T*,p) for a minimising T*; each of its coordinates lies in
{0} U {p_{j,i} : j}.

*Proof.* Let P_T = {x >= 0 : x_i >= p_{j,i} for all j and all i in T_j}. If x is in X(p), choose for each j a 3-subset
T_j of {i : x_i >= p_{j,i}}; then x is in P_T. Conversely P_T is contained in X(p). So X(p) is the union of the 10^t
sets P_T. The constraints of P_T are coordinatewise lower bounds, so P_T = m(T,p) + R^5_{>=0} and the minimum of
sum_i x_i over P_T is Phi_T(p), attained at m(T,p). A minimum over finitely many sets, each attaining its minimum,
is attained and is the least of them. QED

**Corollary 1.2 (threshold form)** [PROVED-HERE]. V(p) = min { sum_i x_i : x in X(p), x_i in {0} U {p_{j,i} : j} for
every i } (a finite minimum). *Proof.* The restricted minimum is >= V(p) and m(T*,p) is admissible in it. QED

(check/eval_V.py evaluates V at given rational points by both forms, as a definition-level check.)

**Order types.** An order type of t labelled points is S = (S_0,...,S_4), each S_i a string that lists the labels
0,...,t-1 from the highest to the lowest value of coordinate i (S_i[q] is the label at rank q). pos_i(j) is the
index of label j in S_i. For p in R^{5t} define the linear forms

  g_{i,q}(p) = p[S_i[q]][i] - p[S_i[q+1]][i]   (0 <= q <= t-2),        g_{i,t-1}(p) = p[S_i[t-1]][i],

the *strict region* R_S = {p in Delta^t : g_{i,q}(p) > 0 for all i and all q <= t-2} and the *closure polytope*

  K_S = {p in R^{5t} : g_{i,q}(p) >= 0 for all i, q (0 <= q <= t-1), and sum_i p_{j,i} = 1 for all j}.

Since p[S_i[q]][i] = g_{i,q}(p) + ... + g_{i,t-1}(p), every p in K_S has p >= 0, so K_S is contained in Delta^t, and
K_S is exactly the set of points of Delta^t whose coordinates obey the orders S non-strictly. **Every p in Delta^t
lies in K_S for at least one S** (sort each coordinate, breaking ties arbitrarily). S is *non-empty* if R_S is
non-empty. D4 denotes the set of all 24^5 = 7,962,624 order types of 4 points.

**Pieces (the convention of check/verify_certs.py).** A piece is r = (r_0,...,r_4) with each r_i in {0,1,...,t}.
Point j is *covered by r in coordinate i* iff r_i < t and pos_i(j) >= r_i. So r_i = t is the zero threshold and
**covers no point**; coverage is decided by the type S alone, never by the values of p. A piece is *admissible* for
S iff every point j is covered in at least 3 coordinates. Its linear function is

  L_r(p) = sum over i with r_i < t of p[S_i[r_i]][i].

(The verifier's test is literally: for every j, |{i : r_i < t and pos_i(j) >= r_i}| >= 3.)

**Lemma 1.3 (V on a closed type is a minimum of pieces)** [PROVED-HERE]. For every type S (empty or not) and every
p in K_S:  V(p) = min over admissible r of L_r(p). In particular V(p) <= L_r(p) for every admissible r.

*Proof.* (<=) Let r be admissible and x_i = p[S_i[r_i]][i] if r_i < t, x_i = 0 if r_i = t. Then x >= 0. If j is
covered in coordinate i, then pos_i(j) >= r_i and the non-strict chain of K_S gives
p_{j,i} = p[S_i[pos_i(j)]][i] <= p[S_i[r_i]][i] = x_i. Each j is covered in >= 3 coordinates, so x is in X(p) and
V(p) <= sum x = L_r(p).
(>=) Take T* minimising in Lemma 1.1 and J_i = {j : i in T*_j}. If J_i is empty put r_i = t (then m_i = 0).
Otherwise put r_i = min{pos_i(j) : j in J_i} and j_i = S_i[r_i], which is in J_i. Every j in J_i has
pos_i(j) >= r_i, hence p_{j,i} <= p_{j_i,i} on K_S; since p_{j_i,i} >= 0 is one of the values, m_i(T*,p) = p_{j_i,i}.
So L_r(p) = Phi_{T*}(p) = V(p). And r is admissible: if i is in T*_j then j is in J_i, so r_i < t and
pos_i(j) >= r_i, i.e. j is covered in the 3 coordinates of T*_j. QED

*Remark on zeros.* If p_{j,i} = 0, the threshold x_i = 0 does satisfy x_i >= p_{j,i} in X(p), while the piece value
r_i = t covers nothing. Nothing is lost (the (>=) part never uses r_i = t for a coordinate to which a point is
assigned; it uses r_i = pos_i(j_i), whose value may be 0). Only the (<=) direction is used for the Theorem.

**Lemma 1.4 (symmetry)** [PROVED-HERE]. Let g be a permutation of the labels {0,...,t-1} and rho a permutation of
the coordinates {0,...,4}. For p in R^{5t} let (Psi p)[g(j)][rho(i)] = p[j][i], and let S' be the type with
S'_{rho(i)} = g(S_i) (g applied letterwise). Then Psi(Delta^t) = Delta^t, V(Psi p) = V(p), Psi(R_S) = R_{S'},
Psi(K_S) = K_{S'}, and r is admissible for S iff r' (r'_{rho(i)} = r_i) is admissible for S', with
L'_{r'}(Psi p) = L_r(p). Consequently max over K_S of V equals max over K_{S'} of V (both exist by continuity of V,
a minimum of finitely many continuous functions Phi_T, on a compact set; K_S is non-empty: it contains the point with
every coordinate equal to 1/5), and non-emptiness is an orbit invariant.

*Proof.* x' is in X(Psi p) iff for each point g(j) at least 3 coordinates rho(i) have x'_{rho(i)} >= p_{j,i}, iff
(x'_{rho(0)},...,x'_{rho(4)}) is in X(p); the sums agree, so V(Psi p) = V(p). In coordinate rho(i) of Psi p the point
g(S_i[q]) carries the value p[S_i[q]][i] and has rank q, which gives the statements on chains, regions, ranks,
coverage and pieces term by term. QED

The relabelling used by the verifier (replace every label ch in every string by g[ch]) and the sorting of the five
strings (a permutation of coordinates) are instances of (g, rho).

---------------------------------------------------------------------------------------------------------------------

## 2. Certificates

**Lemma 2.1 (soundness of a bound certificate)** [PROVED-HERE]. Fix a type S (empty or not) and a rational c.
Suppose there are admissible pieces r^1,...,r^K, rationals lambda_k >= 0 with sum_k lambda_k = 1, rationals
mu_{i,q} >= 0 (0 <= i <= 4, 0 <= q <= t-1) and rationals nu_j (0 <= j <= t-1) such that, identically in p in R^{5t},

  (*)   c - sum_k lambda_k L_{r^k}(p) = sum_{i,q} mu_{i,q} g_{i,q}(p) + sum_j nu_j (1 - sum_i p_{j,i}).

Then V(p) <= c for every p in K_S.

*Proof.* For p in K_S every g_{i,q}(p) >= 0 and every 1 - sum_i p_{j,i} = 0, so the right side of (*) is >= 0. By
Lemma 1.3, V(p) <= min_k L_{r^k}(p) <= sum_k lambda_k L_{r^k}(p) <= c. QED

Both sides of (*) are affine in the 5t variables p_{j,i}, so (*) is the equality of 5t + 1 rational coefficients:
the constant term (c = sum_j nu_j) and the coefficient of each p_{j,i}. This is how the verifier checks it
(Section 5). The verifier checks the admissibility of every listed piece (also those with lambda_k = 0).

LP formulation. For a type S, max over K_S of V = LP(S) := max { z : p in K_S, z <= L_r(p) for every admissible r }
(Lemma 1.3: V = min_r L_r on K_S). Its dual is min { sum_j nu_j : lambda >= 0, sum_r lambda_r = 1, mu >= 0, and (*)
holds identically with c = sum_j nu_j }; Lemma 2.1 is weak duality written out. The certificates were found from
floating-point LP solutions, but only the exact identity (*) is used.

**Lemma 2.2 (exact value from a closure point)** [PROVED-HERE]. If, in addition, p* is in K_S and
min over all admissible r of L_r(p*) = c, then max over K_S of V = c. If moreover S is non-empty, then
sup over R_S of V = c.

*Proof.* By Lemma 1.3, V(p*) = c, and V <= c on K_S by Lemma 2.1. If R_S contains a point q, then for p in K_S the
points (1-s)p + s q (0 < s <= 1) lie in R_S (each g_{i,q'} with q' <= t-2 is a convex combination of a value >= 0
and a value > 0, and Delta^t is convex) and tend to p as s -> 0; so K_S is the closure of R_S and, V being
continuous, sup over R_S of V = max over K_S of V. QED

**Lemma 2.3 (emptiness certificate, the verifier's form)** [PROVED-HERE]. If rationals nu_0,...,nu_{t-1} satisfy
sum_j nu_j = 0, every prefix sum P_{i,q} = nu_{S_i[0]} + ... + nu_{S_i[q]} (0 <= i <= 4, 0 <= q <= t-2) is >= 0,
and at least one of them is > 0, then R_S is empty.

*Proof.* For p in R_S, sum_i sum_j nu_j p_{j,i} = sum_j nu_j = 0. On the other hand, for each i,
sum_j nu_j p_{j,i} = sum_q nu_{S_i[q]} (g_{i,q}(p) + ... + g_{i,t-1}(p)) = sum_{q=0}^{t-1} P_{i,q} g_{i,q}(p), and
P_{i,t-1} = sum_j nu_j = 0; all other terms are >= 0 and at least one is a positive number times a positive
g_{i,q}(p), so the total is > 0. Contradiction. QED

Lemmas 2.2 and 2.3 are used only in Section 6 (they are not needed for the Theorem).

---------------------------------------------------------------------------------------------------------------------

## 3. Generic nets

**Definition.** For 0 <= c < 1, a *c-net* is a finite A contained in Delta such that every x in R^5 with x >= 0 and
sum_i x_i <= c has some a in A with a_i > x_i for all i. A is *generic* if no two points of A have the same value in
any coordinate. (ABKKW 2006 use a finite net of the simplex with no ties in the coordinate orders and state that it
can be taken [KNOWN, proof of Theorem 3]; the following lemma gives a complete proof of existence.)

**Lemma 3.1** [PROVED-HERE]. For every c with 0 <= c < 1 there is a generic c-net A; its points have all coordinates
> 0, and if c >= 1/2 then |A| >= 5.

*Proof.* Choose an integer N with 5/N < 1 - c and put theta = (1 - c - 5/N)/10 > 0. Let
Y = {y in (1/N)Z^5 : y >= 0, sum_i y_i < c + 5/N} (finite). For y in Y put delta_y = (1 - sum_i y_i)/5, so
delta_y > (1 - c - 5/N)/5 = 2 theta, and a_y = y + delta_y (1,1,1,1,1). Then a_y is in Delta, with all coordinates
>= delta_y > 2 theta.
*Net with margin.* Let x >= 0 with sum x <= c and y_i = ceil(N x_i)/N. Then x_i <= y_i < x_i + 1/N, so
sum y < c + 5/N and y is in Y, and (a_y)_i = y_i + delta_y > x_i + 2 theta. So A_0 = {a_y : y in Y} =
{a^1,...,a^M} has: every such x has some a in A_0 with a_i > x_i + 2 theta for all i.
*Perturbation.* Let d = (1,1,1,1,-4) and a^k(s) = a^k + k s d. For fixed i and k != l, a^k_i + k s d_i =
a^l_i + l s d_i holds for at most one s (as d_i != 0). Choose s in (0, theta/(4M)) outside this finite set. Then
sum_i a^k(s)_i = 1 (as sum d = 0); |k s d_i| <= 4 M s < theta, so every coordinate of a^k(s) exceeds
2 theta - theta > 0 and A = {a^k(s)} is contained in Delta; no two points of A tie in any coordinate; and for x as
above, with a^k from A_0, a^k(s)_i > x_i + 2 theta - theta > x_i. So A is a generic c-net.
*Size.* If c >= 1/2: for each i, x = c e_i gives a in A with a_i > c >= 1/2, hence a_{i'} < 1/2 for i' != i; the
five points obtained for i = 0,...,4 are distinct. QED

(For c = 225/236 the construction works with N = 108, the least N with 5/N < 1 - c; then |Y| = C(112,5) = 134,153,712,
but y and y + (1/N)(1,1,1,1,1) give the same point a_y, so A_0 has M = C(112,5) - C(107,5) = 27,845,146 distinct points
and |A| = M. This is only the size of this construction, not of a smallest net.)

---------------------------------------------------------------------------------------------------------------------

## 4. The net lemma (route R1) and the proof of the Theorem

**Hypothesis H(c).** c < 1 and every non-empty type S in D4 satisfies V(p) <= c for all p in R_S.

(Route R1 needs exactly H(c): with-source and no-source types alike. Statement C of Section 5 gives the stronger
fact that V <= 225/236 on K_S for every S in D4, empty types included; since R_S is contained in K_S this implies
H(225/236), and no emptiness decision is needed.)

**Lemma 4.1 (direct net lemma)** [PROVED-HERE, given H(c)]. Assume H(c) with c >= 1/2, and let A be a generic
c-net (Lemma 3.1). Let voter i rank A by coordinate i, largest first. Then the five-voter majority tournament T_A has
S_4, |A| >= 5, and gamma(T_A) >= 5.

*Proof.* The five orders are linear because A is generic, and a -> b iff a_i > b_i for at least 3 coordinates i.
|A| >= 5 by Lemma 3.1. Let U = {u_0,u_1,u_2,u_3} be 4 distinct points of A, labelled in any way, and
p = (u_0,u_1,u_2,u_3). As A has no ties, p lies in R_S for the type S read off from the coordinate orders of p; so S
is non-empty and V(p) <= c. Let x* attain V(p) (Lemma 1.1): x* >= 0 and sum x* <= c. The net gives z in A with
z_i > x*_i for all i. For each j the set I_j = {i : x*_i >= u_{j,i}} has at least 3 elements, and
z_i > x*_i >= u_{j,i} on I_j, so z is above u_j for at least 3 voters: z -> u_j (in particular z != u_j). Hence
z is in A \ U and beats all of U. This is S_4; Lemma 0.4(b) gives gamma(T_A) >= 5. QED

**Proof of the Theorem** [PROVED-HERE, given Statement C, which is COMPUTED]. By Statement C (Section 5), every type
S in D4 has a valid certificate (*) with some c_S <= 225/236 for the listed representative of its orbit; by Lemma
2.1 and Lemma 1.4, V <= 225/236 on K_S for every S in D4, hence on R_S. So H(225/236) holds, with
1/2 <= 225/236 < 1. Lemma 4.1 gives a five-voter majority tournament T_A with gamma(T_A) >= 5, i.e. with no
dominating set of size at most 4 (Lemma 0.4(a)). Therefore F(3) >= 5. QED

(Also: every p in Delta^4 lies in some K_S, so V(p) <= 225/236 for all p in Delta^4, ties and zero coordinates
allowed. This is the sentence "any four points of the 4-simplex have a common 3-of-5 coordinate beater of total cost
at most 225/236".)

Quantifier audit. (i) Only 4-sets are needed for S_4 (Lemma 0.4(b) handles smaller sets). (ii) The beater is outside
U because a tournament has no loops. (iii) |A| >= 5, so S_4 is not vacuous. (iv) Any labelling of any 4 distinct
points of a generic A realises a non-empty type of D4, and every type of D4 is covered by Statement C.
(v) With-source types are needed in R1 (a 4-set with a source still needs a beater outside it; no clones are used),
and they are covered: their maximum is 15/16.

---------------------------------------------------------------------------------------------------------------------

## 5. Statement C: what the computation establishes, and how it is checked

**Statement C** [COMPUTED]. Let data/orbits4.txt list the representatives (first 5 tokens of each non-comment line;
token 6 is the orbit size) and data/certs4.json the certificates. Then:

- **(C1) Completeness.** Every one of the 24^5 = 7,962,624 five-tuples of strict orders of {0,1,2,3} lies in the
  S_4 x S_5 orbit of a listed representative. There are 4,095 listed representatives, pairwise distinct, each in
  canonical form, and the listed orbit sizes are the true orbit sizes (they sum to 7,962,624).
- **(C2) Certificates.** For every listed representative S, the entry of data/certs4.json with "rep" = S gives a
  rational c_S, a list "lambda" of pairs (piece r, weight lambda_r), a 5 x 4 array "mu" and a 4-vector "nu" that
  satisfy all hypotheses of Lemma 2.1 for S.
- **(C3)** max over the 4,095 representatives of c_S = 225/236 < 1.

**How check/verify_certs.py checks Statement C** (standard library only: fractions, json, itertools, math; run as
`python3 -I check/verify_certs.py 4 data/orbits4.txt data/certs4.json --full`). All arithmetic in a decision is
exact (Python integers and fractions.Fraction; in data/certs4.json every rational is a JSON string such as "9/13",
read with Fraction, and every piece entry is a JSON integer).

1. *Canonical form.* A type is a 5-tuple of order strings (labels from highest to lowest). canon(S) = the
   lexicographically smallest tuple sorted(g(S_0),...,g(S_4)) over all 24 relabellings g (g applied letterwise).
   canon(S) is the image of S under some (g, rho) (sorting permutes coordinates), so it lies in the orbit of S;
   and it is constant on orbits (relabellings commute with coordinate permutations), so it is a complete invariant.
2. *(C1).* The verifier reads the list and the certificate file; fails on duplicates, on any representative present
   in one file and not the other, and on any size that differs between the two files; checks that every
   representative is a tuple of 5 valid order strings, sorted, and equal to its own canon. It then runs over all C(28,5) = 98,280 multisets of 5 orders
   (each 5-tuple has exactly one sorted form; a multiset with multiplicities m_o stands for 5!/prod(m_o!) tuples),
   computes canon, fails if it is not listed, and adds the weight to that orbit; the weights must sum to 24^5 and
   the per-orbit sums must equal the listed sizes. It checks Burnside's count (4,095). With `--full` it then loops
   over every one of the 7,962,624 tuples (itertools.product), maps each (through its sorted form) to its orbit and
   re-counts every orbit size tuple by tuple; the counts must equal the listed sizes.
3. *(C2), per representative S.* The verifier recomputes pos_i(j) from the strings of S alone. It reads c, lambda,
   mu, nu from data/certs4.json and checks: lambda is non-empty; every lambda_r >= 0; sum lambda_r = 1; every
   mu_{i,q} >= 0; nu has 4 entries; mu is 5 x 4; every piece r has 5 entries in {0,...,4} and is admissible
   by the rule of Section 1 (for every j, |{i : r_i < 4 and pos_i(j) >= r_i}| >= 3; the zero threshold r_i = 4
   covers no point); and the identity (*) coefficient by coefficient: c = sum_j nu_j (constant term) and, for
   every point j and coordinate i,
     -(sum of lambda_r over pieces with r_i < 4 and S_i[r_i] = j)
       = (mu_{i,pos_i(j)} - [pos_i(j) >= 1] mu_{i,pos_i(j)-1}) - nu_j,
   which is the coefficient of p_{j,i} on each side of (*) with g_{i,q} = p[S_i[q]][i] - p[S_i[q+1]][i] for q <= 2
   and g_{i,3} = p[S_i[3]][i]. The pieces' linear functions are never read from the file: they are rebuilt from r
   and S. It also checks that c equals the bound column of data/orbits4.txt.
4. *(C3).* It prints the maximum of c over non-empty orbits, over no-source and with-source non-empty orbits, and
   over all orbits (empty ones included), and the line `RESULT t=4: ALL CHECKS PASSED` only if no check failed.

The output (REPRODUCE.md step 1) reports 4,095 listed orbits, Burnside 4,095, multiset weights summing to 7,962,624,
the full tuple loop matching all listed sizes, 4,095 valid certificates, and maximum bound over all closures
225/236.

**Independent enumerations of the orbit list** (not needed for the logic, since (C1) is checked directly, but
required by the success criterion): the first enumerator (check/enumerate_orbits.py, Python with numpy:
canonicalises all 7,962,624 tuples by brute force and counts with np.unique, cross-checked by orbit-stabiliser) and
the second enumerator (check/enum_orbits.c, written independently in C: brute-force minimum over relabellings of
the sorted index tuple, with a brute-force stabiliser check) produce the same 4,095 representatives with the same
sizes; check/compare_orbits.py (second enumerator's author) re-canonicalises both lists and compares them;
check/verify_complete.c (second enumerator's author) re-generates all tuples in C and checks the list is complete.
check/enum_uf.c (first enumerator's author) computes the orbits as connected components under generators, with no
canonical-form function, and gives the same list. See REPRODUCE.md.

---------------------------------------------------------------------------------------------------------------------

## 6. Supplementary exact facts (checked, not used by the Theorem)

- **Realisability** [COMPUTED, checked by the verifier]. Each orbit carries exactly one of: a strict rational
  witness (4 points with entries >= 0, rows summing to 1, strictly decreasing along every S_i: the type is
  non-empty), or an emptiness certificate nu in the form of Lemma 2.3 (sum 0, prefix sums along every S_i at ranks
  0..2 all >= 0 and one > 0). Result: 2,631 non-empty orbits (5,721,000 types), 1,464 empty orbits (2,241,624
  types). The verifier also recomputes the source flag (some point above every other point in >= 3 coordinates).
- **Exactness of every bound** [COMPUTED, checked by the verifier]. For each of the 4,095 orbits the file gives a
  point p* in K_S (rows sum to 1, non-strict chains, lowest value >= 0) and the verifier computes the exact minimum
  over ALL admissible pieces of L_r(p*) and finds c_S. By Lemma 2.2, c_S = max over K_S of V exactly (and, for the
  non-empty orbits, c_S = sup over R_S of V).
- **The value 225/236 is attained** [COMPUTED]. data/extremal_config.txt gives four points of Delta with no ties in
  any coordinate, of type 0123 0123 1230 3021 3210 (no source), at which V = 225/236, computed from the definition
  by both Lemma 1.1 and Corollary 1.2 (check/eval_V.py). So 225/236 = max of V over Delta^4, and the constant of
  this method for 4-sets cannot be lowered.
- **Split by sources** [COMPUTED]. Non-empty no-source orbits: 448, maximum 225/236 (75 orbits). Non-empty
  with-source orbits: 2,183, maximum 15/16 (36 orbits). No empty orbit reaches 225/236 (the 75 orbits attaining
  225/236 over all closures are the no-source ones above).
- Lemma 2.5-type density arguments (that closures of empty types never exceed the maximum over non-empty types) are
  not used anywhere: the certificates bound every closure directly.
