# Theorem B: Fidler's recursion without the "+1", and F(k) <= C(2k-1,k); in particular F(3) <= 10

Proof text for this claim folder (run 2026-11-30-2246, repair folder 2026-12-01-0102 of sibling folder 2026-11-30-2354, quarry Q33). Paths are
relative to claim/. Sources: papers/fidler2011.txt (Fidler 2011) and papers/abkkw2.txt (ABKKW 2006). Labels: KNOWN (exact citation), PROVED-HERE (argument written here),
NUMERICAL (exhaustive finite check of the steps; never used as proof).

## Credits
- D. Fidler, "A recurrence for bounds on dominating sets in k-majority tournaments", Electron. J. Combin. 18 (2011),
  #P166: asymmetric bipartite majority tournaments (Definition 1), the (a,b) domination scheme (Definition 2), the
  case skeleton of Theorem 1, the t = 1 / t = m base case (Theorem 1, case 1), Lemma 1 (the 2-product) and
  Eq. (1). Everything below except the removal of the "+1" is his.
- N. Alon, G. Brightwell, H. A. Kierstead, A. V. Kostochka, P. Winkler, "Dominating sets in k-majority tournaments",
  J. Combin. Theory Ser. B 96 (2006) 374-387: the problem (F(k), F(2) = 3, F(3) >= 4, F(k) = O(k log k)).
- The step "Fidler's +1 is unnecessary" was found in run 2026-11-30-2246 (V3R1T4S workspace, lens clone-general)
  and re-derived independently by a second session (lens binom-reprove), whose text this is.

## 1. Definitions (KNOWN; quoted from Fidler 2011)
- Notation, Section 1.1: "Given two distinct sets of vertices A and B, we write A → B if A dominates B, meaning for
  every v ∈ B there exists u ∈ A such that (u, v) ∈ E." "For a linear order L on a set of vertices, let L(u) denote
  the index of a vertex u. A vertex u is said to beat a vertex v in L if L(u) < L(v)". "Given a subset A ⊂ V and a
  linear order L, the list induced by A is obtained by deleting V \ A from L, and retaining the order between the
  vertices of A."
  Conventions used here: X → Y is vacuously true when Y is empty, and the empty set dominates only the empty set.
  Lists may coincide (Definition 1 does not require them to be distinct).
- Definition 1: "A (t, m)-asymmetric bipartite majority tournament (ABMT), T = (V, E), consists of m ordered lists
  on a set V, an integer t, such that 1 ≤ t ≤ m, a disjoint ordered pair of sets (A, B) satisfying V = A ∪ B, and a
  set of edges E, such that for every u ∈ A, v ∈ B, (u, v) ∈ E if and only if u beats v in at least t lists, else
  (v, u) ∈ E."
- Note after Definition 1: "a (t, m)-ABMT given by (A, B) and L1, ..., Lm, is identical to the (m − t + 1, m)-ABMT
  given by (B, A) and L1, ..., Lm." (Fact S. Reason: for a ∈ A, b ∈ B exactly one of them beats the other in each
  list, so "a beats b in at most t − 1 lists" iff "b beats a in at least m − t + 1 lists".)
- Definition 2: "The (a, b) domination scheme of (A, B) in Li, is a pair (δA, δB), such that δA and δB are the
  greatest indices in Li which satisfy: 1. There exists a subset C of A satisfying |C| ≤ a, such that Li(x) ≥ δA for
  every x ∈ C, and such that C → y whenever y ∈ B satisfies Li(y) < δA. 2. There exists a subset D of B satisfying
  |D| ≤ b, such that Li(x) ≥ δB for every x ∈ D, and such that D → y whenever y ∈ A satisfies Li(y) < δB."
  Here indices are 1..n, n = |V|. Call d "A-feasible" if it satisfies condition 1 with d in place of δA, and
  "B-feasible" likewise. d = 1 is A- and B-feasible (take the empty set), so δA and δB exist.
- Proposition 1 (Fidler): "There exists a function, F*: N × N → N, such that for every (t, m)-ABMT given by (A, B)
  and m lists, there exists a subset C ⊆ A, |C| ≤ F*(t, m), and C → B, or there exists a subset D ⊆ B,
  |D| ≤ F*(m − t + 1, m), and D → A."
- k-majority tournament (Fidler, Section 1): realized by 2k − 1 lists on V; "(u, v) ∈ E if and only if the index of
  u is smaller than the index of v in at least k of the lists." A dominating set is W ⊆ V such that every
  v ∈ V \ W has some u ∈ W with (u, v) ∈ E. F(k) is "the supremum of the size of a smallest dominating set in a
  k-majority tournament" (Fidler, Section 1, following ABKKW).
- C(m,t) is the binomial coefficient. Used identities: C(m,1) = m, C(m,0) = C(m,m) = 1,
  C(m,t) = C(m−1,t) + C(m−1,t−1) (Pascal), C(m,t−1) = C(m,m−t+1), C(m−1,m−t−1) = C(m−1,t),
  C(m−1,m−t) = C(m−1,t−1).

## 2. Theorem B (PROVED-HERE)
**For all 1 ≤ t ≤ m, every (t,m)-ABMT (A,B) on lists L1..Lm has C ⊆ A with |C| ≤ C(m,t) and C → B, or D ⊆ B
with |D| ≤ C(m,t−1) and D → A.** Equivalently (C(m,t−1) = C(m,m−t+1)), Fidler's Proposition 1 holds with
F*(t,m) = C(m,t).

**Proof.** Strong induction on m. S(m) denotes: "the statement holds for every t with 1 ≤ t ≤ m".

**Step 0 (empty sides).** If B = ∅, C = ∅ works. If A = ∅, D = ∅ works. From now on A ≠ ∅ and B ≠ ∅.

**Step 1 (t = 1, any m ≥ 1; KNOWN: Fidler Theorem 1, case 1, reproduced).** C(m,1) = m and C(m,0) = 1. Let a_i be
the vertex of A with the smallest index in Li and C = {a_1, ..., a_m}, so |C| ≤ m. If C → B we are done. Otherwise
some b ∈ B has (a_i, b) ∉ E for every i; as t = 1, a_i beats b in no list, so b beats a_i in Li, hence b beats every
vertex of A in Li (a_i is the first vertex of A in Li), for every i. Then every a ∈ A beats b in 0 < t lists, so
(b, a) ∈ E: D = {b} → A and |D| = 1 = C(m,0).

**Step 2 (t = m, any m ≥ 1).** By Fact S the (m,m)-ABMT (A,B) is the (1,m)-ABMT (B,A). Step 1 applied to it gives
D ⊆ B with |D| ≤ m = C(m,m−1) and D → A, or C ⊆ A with |C| ≤ 1 = C(m,m) and C → B.

For m ≤ 2 every t ∈ {1, ..., m} is 1 or m, so S(1) and S(2) hold. Let now m ≥ 3 and 2 ≤ t ≤ m − 1, and assume S(m−1).

**Step 3 (the scheme).** Put a = C(m−1,t) and b = C(m−1,t−2) (these are Fidler's parameters F*(t,m−1) and
F*(m−t+1,m−1) of Theorem 1, case 2, with F* = C). Let (δA, δB) be the (a,b) domination scheme of (A,B) in L1
(Definition 2), and write idx(x) = L1(x). Fix witnesses: C_A ⊆ A with |C_A| ≤ a and C_A → B1, where
B1 = {y ∈ B : idx(y) < δA}; and D_B ⊆ B with |D_B| ≤ b and D_B → A2, where A2 = {y ∈ A : idx(y) < δB}.

**Lemma M (maximality; PROVED-HERE, the argument of Fidler's Lemma 2, case 1).**
(M_B) No D ⊆ B with |D| ≤ b and idx(x) > δB for all x ∈ D dominates A' := {y ∈ A : idx(y) ≤ δB}.
(M_A) No C ⊆ A with |C| ≤ a and idx(x) > δA for all x ∈ C dominates B'' := {y ∈ B : idx(y) ≤ δA}.
*Proof of M_B.* If δB < n, such a D satisfies condition 2 of Definition 2 for the index δB + 1: its members have
index ≥ δB + 1, and A' = {y ∈ A : idx(y) < δB + 1}. That contradicts δB being the greatest such index. If δB = n,
no vertex has index > n, so D = ∅, while A' = A ≠ ∅; the empty set does not dominate A'. M_A is the mirror image
(swap A and B, a and b, δA and δB).

**Step 4 (the case split, exhaustive).**
- Case I: every y ∈ B with idx(y) ≤ δB has idx(y) < δA.
- Case II: every y ∈ A with idx(y) ≤ δA has idx(y) < δB.

*Exhaustiveness.* Suppose Case I fails: some y ∈ B has δA ≤ idx(y) ≤ δB; in particular δA ≤ δB. If δA < δB, every
vertex of A with index ≤ δA has index < δB, so Case II holds. If δA = δB, then y is the vertex v with index
δA = δB, and v ∈ B; so every vertex of A with index ≤ δA has index < δA = δB, and Case II holds. (Both cases may
hold at once; then either branch below may be used.)

**Step 5 (Case I gives the A-side set; PROVED-HERE).** Let A' = {y ∈ A : idx(y) ≤ δB} and
B' = {y ∈ B : idx(y) > δB}. (If the vertex v with index δB lies in A, it is in A': this is "putting v on the A side
of the inner ABMT".) Every u ∈ A' beats every w ∈ B' in L1.
Let G be the (t−1, m−1)-ABMT given by (A', B') and the lists induced by A' ∪ B' from L2, ..., Lm
(1 ≤ t−1 ≤ m−1). *Edge identity:* for u ∈ A', w ∈ B', (u,w) ∈ E(T) iff u beats w in at least t of L1..Lm iff
(since u beats w in L1) u beats w in at least t−1 of L2..Lm iff (u,w) ∈ E(G); otherwise (w,u) is the edge in both.
So for X ⊆ A', Y ⊆ B' (or X ⊆ B', Y ⊆ A'), X → Y in G iff X → Y in T.
By S(m−1) for G, either (i) some A3 ⊆ A' with |A3| ≤ C(m−1,t−1) has A3 → B' in G, or (ii) some D ⊆ B' with
|D| ≤ C(m−1,(t−1)−1) = C(m−1,t−2) = b has D → A' in G. In case (ii), D → A' in T, D ⊆ B, |D| ≤ b and every member
of D has index > δB: this contradicts M_B. So (i) holds, and A3 → B' in T.
*Cover:* B = {y ∈ B : idx(y) ≤ δB} ∪ B'. By the Case I condition the first set lies in B1, and C_A → B1.
Hence C_A ∪ A3 ⊆ A dominates B, and |C_A ∪ A3| ≤ C(m−1,t) + C(m−1,t−1) = C(m,t) by Pascal's rule.

**Step 6 (Case II gives the B-side set; PROVED-HERE, mirror of Step 5).** Let A'' = {y ∈ A : idx(y) > δA} and
B'' = {y ∈ B : idx(y) ≤ δA}. Every w ∈ B'' beats every u ∈ A'' in L1.
Let H be the (m−t, m−1)-ABMT given by (B'', A'') (B'' first) and the lists induced from L2, ..., Lm
(1 ≤ m−t ≤ m−2). *Edge identity:* for w ∈ B'', u ∈ A'', (w,u) ∈ E(T) iff w beats u in at least m−t+1 of L1..Lm
(Fact S) iff (since w beats u in L1) w beats u in at least m−t of L2..Lm iff (w,u) ∈ E(H); otherwise (u,w) is the
edge in both.
By S(m−1) for the (m−t, m−1)-ABMT H = (B'', A''), either (i) some B3 ⊆ B'' with
|B3| ≤ C(m−1,m−t) = C(m−1,t−1) has B3 → A'', or (ii) some C ⊆ A'' with |C| ≤ C(m−1,(m−t)−1) = C(m−1,m−t−1) =
C(m−1,t) = a has C → B''. In case (ii), C → B'' in T, C ⊆ A, |C| ≤ a and every member of C has index > δA: this
contradicts M_A. So (i) holds and B3 → A'' in T.
*Cover:* A = {y ∈ A : idx(y) ≤ δA} ∪ A''. By the Case II condition the first set lies in A2, and D_B → A2.
Hence D_B ∪ B3 ⊆ B dominates A, and |D_B ∪ B3| ≤ C(m−1,t−2) + C(m−1,t−1) = C(m,t−1) by Pascal's rule.

Steps 4-6 prove the statement for 2 ≤ t ≤ m−1 and Steps 1-2 for t ∈ {1, m}; so S(m) holds. By induction S(m)
holds for every m ≥ 1. ∎

**Remark (where Fidler pays the +1, and why it is not needed).** In Fidler's case 2(a)i (δA > δB, v ∈ A) the inner
ABMT is (A2, B2 \ ∆B) and v is added to dominate ∆B, giving 1 + F*(t,m−1) + F*(t−1,m−1); his case 2(b) pays the
mirror "+1" for v ∈ B. Here v stays inside the inner ABMT on the A side, the B side keeps all of B2 (∆B included),
and the B-side alternative of the inner ABMT is excluded by Lemma M (a B-side witness would also dominate v, so it
would make δB + 1 feasible). In Fidler's case 2(a)ii (v ∈ B) Step 5 is his argument; v ∈ B1 by the Case I
condition. Lemma 2 of Fidler is not used. Case I contains Fidler's 2(a)i, 2(a)ii and 2(c) with v ∈ A; Case II
contains 2(b) and 2(c) with v ∈ B.

## 3. Corollary (PROVED-HERE from Theorem B; the reduction is Fidler's Lemma 1 and Eq. (1), KNOWN)
**For every k ≥ 1, every k-majority tournament has a dominating set of at most C(2k−1,k) vertices; hence
F(k) ≤ C(2k−1,k).**

*Proof.* Let T = (V,E) be realized by L1..L_{2k−1} (Fidler, Section 1). Fidler's Lemma 1: "A 2-product of a
tournament T = (V, E) is a tournament T* which is composed of two disjoint copies of T, such that if v* is a copy of
v and u ∈ V, u ≠ v, then (u, v*) ∈ E(T*) iff (u, v) ∈ E, else (v*, u) ∈ E(T*). In addition, ∀w ∈ V,
(w, w*) ∈ E(T*). ... k-majority tournaments are closed under the 2-product construction, by inserting a copy of
each vertex directly under it in each list."
Let Li* be Li with v* inserted directly after v, for every v, and consider the (k, 2k−1)-ABMT (V, V*) on
L1*..L*_{2k−1} (V* = {v* : v ∈ V}). For u ≠ v: u beats v* in Li* iff u beats v in Li (nothing lies between v and v*),
so (u, v*) is an edge iff u beats v in ≥ k lists iff (u,v) ∈ E. Likewise u* beats v in Li* iff u beats v in Li, so
by Fact S (m − t + 1 = k) (u*, v) is an edge iff u beats v in ≥ k lists iff (u,v) ∈ E. Finally v beats v* in every
list, so (v, v*) is an edge and (v*, v) is not.
Theorem B with t = k, m = 2k − 1 gives one of:
- C ⊆ V, |C| ≤ C(2k−1,k), C → V*. For v ∈ V \ C, some u ∈ C has (u, v*) an edge and u ≠ v, so (u,v) ∈ E. So C is a
  dominating set of T.
- D ⊆ V*, |D| ≤ C(2k−1,k−1) = C(2k−1,k), D → V. Write D = {u* : u ∈ W}. Every v ∈ V has some u* ∈ D with (u*, v) an
  edge; then u ≠ v and (u,v) ∈ E. So W (|W| = |D|) dominates every vertex of V, in particular W is a dominating set.
So every k-majority tournament has a dominating set of size ≤ C(2k−1,k), and F(k) ≤ C(2k−1,k). This is Fidler's
chain F(k) ≤ F̄(k) ≤ F*(k, 2k−1) (Eq. (1)) with F*(k,2k−1) = C(2k−1,k), written out directly. ∎

**The instance k = 3: F(3) ≤ C(5,3) = 10.** (Theorem B with (t,m) = (3,5): its scheme pair is (a,b) = (C(4,3), C(4,1))
= (4,4), and both Case I and Case II lead to a (2,4)-ABMT, with bounds (C(4,2), C(4,1)) = (6,4); Theorem B at (2,4) uses
(1,3) and (2,3), and (2,3) uses (1,2).) With ABKKW's F(3) ≥ 4 this gives 4 ≤ F(3) ≤ 10 from
published lower bounds; Fidler's Corollary 2 states F(3) ≤ 12.

At k = 1: C(1,1) = 1 (a 1-majority tournament is transitive). At k = 2: C(3,2) = 3 = F(2) (ABKKW).

## 4. Table: C(2k−1,k) against Fidler's Table 1 (NUMERICAL arithmetic, check/binom_table.py)
Fidler 2011, Table 1 ("Some upper bounds for small k"): k = 2..7, F(k) ≤ 3, 12, 44, 160, 587, 2177.

| k | C(2k−1,k) (Theorem B) | Fidler Table 1 | Fidler minus Theorem B |
|---|---|---|---|
| 2 | 3 | 3 | 0 |
| 3 | 10 | 12 | 2 |
| 4 | 35 | 44 | 9 |
| 5 | 126 | 160 | 34 |
| 6 | 462 | 587 | 125 |
| 7 | 1716 | 2177 | 461 |

Comparison with other published bounds (see CLAIM.md): Remark 1 of Charikar-Ramakrishnan-Wang (arXiv 2504.20372v3),
applied with 2k − 1 voters, implies F(k) ≤ min{K : δ(K) < 1/(4k − 2)} = 37, 73, 122, 183, 257 for k = 3..7. So C(2k−1,k)
is the smallest of these explicit bounds only for k = 3, 4; for k ≥ 5 it is not.
A recomputation of Fidler's Theorem 2 function reproduces his Table 1 for k = 2..7 (same file). Per (t,m), C(m,t)
equals his Theorem 2 value for t ∈ {1, 2, m} and is smaller for 3 ≤ t ≤ m−1 (e.g. m = 5: C(5,3) = 10 vs 12,
C(5,4) = 5 vs 7).

## 5. Finite checks of the steps (NUMERICAL; they test the deduction, the proof does not depend on them)
Programs in check/ (written by the re-deriving session, not reusing other code); commands in REPRODUCE.md.
- thmB_exec.c executes Steps 0-6 as an algorithm: δA, δB computed exactly (all subsets, every index), maximality
  re-checked at δ+1, Case I/II exhaustiveness asserted, both branches executed when both cases hold, inner-ABMT edge
  identity checked pair by pair, Lemma M checked by exhausting every candidate witness of the excluded alternative,
  inner side/size/subset checked, cover identities checked, output checked against the edges at every level and
  by an independent recount at the top. Enumeration: n = |V| = 1..5, L1 = identity, L2..Lm all multisets of
  permutations, all 2^n splits (A,B):
  - (2,3): 237,302 ABMTs, 0 failures; (2,4): 9,489,746, 0 failures; (3,4): 9,489,746, 0 failures.
  - Also all ordered tuples L2..Lm (the algorithm's inner scheme list depends on the order): (2,3) 470,322;
    (2,4) 55,518,946; (3,4) 55,518,946 ABMTs; 0 failures.
  - Negative controls (scheme parameter a or b lowered by one at every level): every one fails, always at the
    maximality step ("excluded alternative has a witness"): a−1: (2,3) 49,176, (2,4) 191,288, (3,4) 1,395,581
    failing ABMTs; b−1: (2,3) 49,176, (2,4) 1,403,362, (3,4) 216,951.
- coro_check.py (independent Python implementation of the same proof) checks the corollary's reduction: it builds
  the 2-product lists, checks that they realize Fidler's combinatorial 2-product and give exactly the (k,2k−1)-ABMT
  edges, runs the proof algorithm, and then projects EVERY set allowed by Theorem B's two alternatives (not only
  the algorithm's), checking directly that the projection dominates T with size ≤ C(2k−1,k); it also checks on
  every subset that "C → V* in the ABMT" is equivalent to "C dominates T" (liveness: the non-dominating subsets are
  counted). Coverage (P1 = identity, P2.. all multisets): k = 2 exhaustive n ≤ 5 (7,585 tournaments); k = 3
  exhaustive n ≤ 4 (17,682) plus 3,000 random at n = 5 (seed 11) and 40,000 random at n = 5 (seed 21); k = 4
  exhaustive n ≤ 4 (475,490) plus 1,000 random at n = 4 (seed 12); 0 failures. Commands with seeds: REPRODUCE.md.
- coro_indep.py (written by a different session, from Fidler's definitions only) checks the corollary's reduction
  again: the 2-product edges are exactly those of Fidler's Lemma 1; every C ⊆ V with C → V* dominates T (and
  conversely); every D ⊆ V* with D → V projects to a dominating set; one of Theorem B's alternatives exists and its
  projection has size ≤ C(2k−1,k). Exhaustive: k = 2, n ≤ 6 (267,145 tournaments); k = 3, n ≤ 5 (17,682 + 9,078,630);
  k = 4, n ≤ 4 (475,490); plus 23,870 seeded random tournaments at n ≤ 14; 0 failures. Four wrong products (copy
  inserted above, one copy moved one step lower, all copies at the bottom, all at the top) are each detected.
- Extra (m = 5, n ≤ 5, multisets): (2,5), (3,5), (4,5): 290,797,990 ABMTs each, 0 failures.
