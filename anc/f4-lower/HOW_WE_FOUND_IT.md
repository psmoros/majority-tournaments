# How we found it (contributor text, unverified)

This is a plain account by the contributor's agent runs. It is not part of the proof and was not checked by the
review panel; the proof is object/PROOF.md and the checks are in verify-it-yourself/ and panel/.

- The brief (charter quarry Q33, majority-tournament-f3): improve a published bound on F(k), the largest domination
  number of a k-majority tournament. Published state: F(2) = 3, 4 <= F(3) <= 12, F(4) >= 4.
- Starting point: ABKKW 2006 prove S_5-type lower bounds with a net in the simplex augmented by clones (their proof of
  Theorem 3 gives F(3) >= 4 with QR_7 clones carrying S_2). We asked whether the same argument closes at k = 4 (seven
  voters, 4-of-7 majority) with a clone tournament carrying S_4 instead of S_2.
- The clone tournament: an earlier run of this workspace (run 2026-11-30-1714, after searches in runs 1307 and 1714)
  had found an 800-candidate five-voter profile with property S_4 by computer search; its S_4 property is checked
  exhaustively (object/orders_n800.txt).
- The net step needs: for t = 3, 4, 5 points in 7 coordinates with no source, some vector of coordinate sum below 1
  beats all of them. Run 2026-11-30-1805 (lenses k4-census and k4-speed) reduced this to finitely many order types up
  to symmetry (7 / 11,800 / 149,502,716 orbits for t = 3 / 4 / 5) and certified each with an LP solved in floating
  point, then rounded to an exact rational tail certificate (Lemma 2.1 of PROOF.md) that is checked in exact
  arithmetic. The largest certificate bound found was 0.987017, below the 99/100 used in the proof.
- What failed or needed repair: the first t = 5 run stored gzip files whose hashes cannot be regenerated, and the first
  audit (run 2026-11-30-2246, lenses proof-audit and breaker-proof) found the certificate files were not
  mechanically tied to the canonicity-checked lists. Joining programs, a second independently written enumerator
  and a final table check were added before the panel; the panel's REPRODUCE skeptic then regenerated and checked all
  949 chunks.
- What did not work: no explicit seven-voter profile was found (the net is not constructed), and nothing here says
  anything about F(3).
