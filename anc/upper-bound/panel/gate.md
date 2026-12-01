# Honesty gate (kit RUN.md step 7), repair folder 2026-12-01-0102 of run 2026-11-30-2246 (claim: Theorem B, F(k) <= C(2k-1,k), F(3) <= 10)

Written by the run's lead session at 2026-12-01T01:54:23Z after reading all three panel files in full.
Panel: three fresh subagents on Fable 5.2 (Agent tool, model fable; no opus fallback was needed):
reproduce.md pass: true; novelty.md pass: true (status page fetched 2026-12-01T01:16:20Z, HTTP 200; no prior
statement found; record only at k = 3 and k = 4, as CLAIM.md says); criterion.md pass: true.

status: CONFIRMED_PARTIAL
confirmed_scope: PROOF.md contains a complete proof, which I re-derived step by step and found correct, that for all 1 <= t <= m every finite (t,m)-asymmetric bipartite majority tournament (A,B) in Fidler's sense (lists may coincide, sides may be empty) has at most C(m,t) vertices of A dominating B or at most C(m,t-1) vertices of B dominating A, hence that every finite k-majority tournament has a dominating set of at most C(2k-1,k) vertices for every k >= 1 and in particular F(3) <= 10, which meets the upper-bound form of the Best rung (F(3) <= 11, already banked by the workspace) and is below Fidler's published 12, while for k >= 5 the bound is weaker than what Charikar-Ramakrishnan-Wang's Remark 1 implies; the finite programs test the proof's steps only for |V| <= 5 and the corollary's reduction only for n <= 6, the second program's separate authorship is attested and not verified here, and novelty and the breaker condition are judged separately.

Downgrade triggers checked (kit RUN.md step 7), none applies:
- hedging panelist: none. CRITERION's scope sentence itself limits the record to what is shown (k >= 5 weaker than
  Charikar-Ramakrishnan-Wang's Remark 1; finite checks test steps only; second program's authorship attested).
- reproduction mismatch: none.
- value not strictly better: F(3) <= 10 < 12 (Fidler, published) and < 11 (this workspace, unpublished); F(4) <= 35 < 44.
- scope: the gate keeps CRITERION's sentence exactly; for k >= 5 nothing is claimed as best known.
- bundle: one theorem, its corollary and one instance (CRITERION: one result).
PREREG item 3 (breaker): lens binom-break (sibling folder 2026-11-30-2354) returned SURVIVES on the same proof; the
proof text here differs only by the errata the 2354 panel asked for. PREREG item 2's second program: check/coro_indep.py,
written by lens coro-indep of this folder, a different session, which opened no other check program (its report,
attempts/coro-indep/report.md, says so). The authorship is recorded in the run's transcript.
Panel table fetch at 01:16:20Z: under 6 h old at this gate. The earlier gate of folder 2026-11-30-2354 stays PROMISING
and is not edited. Documentation errata found by this panel: claim_ERRATA.md. Package: outbox, kept on this machine.
