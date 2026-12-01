# How we found it (contributor text, unverified)

- Earlier runs of the same workspace tried to lower Fidler's bound F(3) <= 12 by sharpening his recursion
  F*(t,m) = 1 + F*(t,m-1) + F*(t-1,m-1). One of them removed the "+1" at the top step only (F(3) <= 11, a separate
  package).
- In run 2026-11-30-2246 a lens (clone-general) noticed that the critical vertex v of Fidler's case 2 can stay inside
  the inner bipartite tournament on the A side, with the B side keeping all of its vertices, and that the inner
  tournament's B-side alternative is then excluded by the maximality of Fidler's domination scheme. That removes the
  "+1" at every level, so the recursion becomes Pascal's rule and F*(t,m) = C(m,t), giving F(k) <= C(2k-1,k) and
  F(3) <= 10.
- A second session (lens binom-reprove) re-derived the proof from Fidler's paper and a one-line hint and wrote the
  text that is object/PROOF.md; a breaker lens compared every case with Fidler's Theorem 1 proof and found no gap;
  a different session wrote a second checker for the corollary's reduction; another rechecked the comparison with
  Charikar-Ramakrishnan-Wang, which showed that for k >= 5 their Remark 1 implies a smaller bound.
- The first review of the claim (sibling folder 2026-11-30-2354) stayed promising; the proof text was corrected for
  the errata that panel asked for, and the repair folder 2026-12-01-0102 was reviewed by a new three-skeptic panel,
  which passed it (panel/).
- The standalone checker in verify-it-yourself/ was written for this package from the proof text and Fidler's
  definitions.
