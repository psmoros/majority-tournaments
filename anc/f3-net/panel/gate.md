# Honesty gate, run folder 2026-11-30-1814 (sibling of 2026-11-30-1805; Q33 majority-tournament-f3; claim: Basic rung)

Written by the run's lead session at 2026-11-30T20:34:29Z (date -u), after reading all three panel files and the claim.

status: CONFIRMED_PARTIAL
confirmed_scope: There is a five-voter (3-majority) tournament with no dominating set of size at most 4, hence F(3) >= 5, proved (Basic rung only) by the Alon-Brightwell-Kierstead-Kostochka-Winkler simplex-net argument applied to 4-sets as written out in PROOF.md together with 4,095 exact rational dual certificates, one for each S_4 x S_5 orbit of the 24^5 order types of four points in five coordinates (orbit list verified complete), which show that every four points of the 4-simplex have a common 3-of-5 coordinate beater of total cost at most 225/236 < 1; the tournament is a non-explicit generic net of about 2.8e7 points, and neither novelty against the literature nor anything beyond a second proof of an inequality that the same workspace also holds by an unpublished explicit profile is confirmed here.

## Panel (all three on Fable 5.2, model "fable"; no fallback to opus was needed)
- REPRODUCE (panel/reproduce.md): pass: true. Three enumeration methods of its own (multisets, Burnside, full loop;
  plus connected components without a canonical form), its own exact verifier of all 4,095 certificates, every
  PROOF.md step re-derived, all 66 expected lines of REPRODUCE.md matched; note N1 (wording) in claim_ERRATA.md.
- NOVELTY (panel/novelty.md): pass: true. Status page https://arxiv.org/abs/2607.23148 fetched 2026-11-30T20:19:01Z,
  HTTP 200; published state 4 <= F(3) <= 12; no published F(3) >= 5, five-voter S_4 tournament or four-point
  beater-cost bound found; unread sources listed.
- CRITERION (panel/criterion.md): pass: true; scope sentence above, copied exactly. Its condition is kept: F(3) >= 5
  is ONE result with two proofs in this workspace (the explicit 800-candidate profile of folder 2026-11-30-1714 and
  this computer-assisted proof); the report never counts them as two bounds.

## Downgrade checklist (lead, kit RUN.md step 7)
- hedging panelist: no (CRITERION's "not confirmed here" clause is scope: novelty is NOVELTY's lane, and NOVELTY passed).
- reproduction mismatch: none. sample presented as complete: no (exhaustive over all 7,962,624 types).
- value strictly better than the live status: yes (5 > 4). stretched criterion or hidden quantifier: none found.
- scope wider than reproduced: no. capped search as exclusion / probable prime: not applicable.
- evasion: none (session stop list empty). bundled objects: no. benchmark baseline: not applicable.
- Text blemishes (REPRODUCE N1-N3, CRITERION's two wording slips): recorded in claim_ERRATA.md; none touches a
  value, object or proof step.
Panel status fetch age at gate time: under 1 hour (20:19Z).
Earlier gate of the same claim: run 2026-11-30-0811, panel 3 of 3, gate kept at PROMISING then because check_run
failed on the old co-author mail store (moved out of the workspace by the human at 17:00Z); that gate is unchanged.

The status above stands only if check_run prints CHECK_RUN: PASS (kit RUN.md step 7); the result is recorded below.
