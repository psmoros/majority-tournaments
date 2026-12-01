# How we found it (contributor text, unverified)

- The brief (run 2026-11-30-0811): apply the simplex-net method of Alon et al. (2006) to 4-sets. If every four
  points of the 4-simplex have a common 3-of-5 coordinate beater of total cost below 1, then a fine generic net of
  the simplex gives a five-voter tournament with no dominating 4-set.
- On a fixed order type the beater cost V is the minimum of finitely many linear pieces, so its maximum over the
  closed type is a linear program. Two lenses wrote separate orbit enumerators (Python with numpy; C with brute-force
  canonicalisation) for the 24^5 order types of four points; both found the same 4,095 orbits.
- For each orbit a floating-point LP (SciPy's HiGHS) suggested the active pieces; the dual solution was then
  rebuilt in exact rational arithmetic and checked as a coefficient identity, with a closure point attaining the
  bound, so every bound is the exact maximum. The largest value is 225/236, attained by 75 orbits, all without a
  source point.
- The pre-registration allowed a fallback (the product route) in case a type with a source point reached 1; it was
  not needed: the largest bound among types with a source point is 15/16.
- The run's three-skeptic panel passed the claim, but a workspace check then failed for reasons outside the claim,
  so the claim was re-panelled in a new folder (2026-11-30-1814), whose panel files are in panel/.
