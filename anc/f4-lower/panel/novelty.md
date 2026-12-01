(Saved by the run's main session (the lead session of run 2026-11-30-2246), verbatim, from the subagent's returned text (its SubagentHandback, the part between the PANEL FILE markers), at 2026-12-01T01:53:51Z; model: Fable 5.2 (Agent tool, model fable); no opus fallback was needed.)

# NOVELTY skeptic: run 2026-11-30-2246 (main folder), claim "some seven-voter 4-majority tournament has property S_5, so F(4) >= 6"

context: subagent started by the run's lead session (Agent tool), model Fable 5.2 (fable)
lens name used for requests: NOVELTY-2246. Work done 2026-12-01T01:16Z to 01:30Z. Files of the claim are named relative to claim/.
I did not read attempts/ or any other panel file of this run. Saved copies made by earlier runs are named by URL, fetch time and sha256.
My own working files are named relative to the run folder (data/panel_work/novelty/...).

## 1. Primary status page (fetched once by me, no retry)
- URL: https://www.combinatorics.org/ojs/index.php/eljc/article/view/v18i1p166 (D. Fidler, Electron. J. Combin. 18(1) (2011) #P166)
- HTTP status 200, fetched_at 2026-12-01T01:16:21Z, 18072 bytes, sha256 ce850b183b36573912d2153b10f865480c55284422d0be94e869973a496cc93f
  (shared honest helper, one plain GET). The copy differs from status/combinatorics.org_v18i1p166.html in one line only, the
  hidden csrfToken field (diffed), as CLAIM.md says.
- Value read on the page: "It is known that 2-majority tournaments are dominated by 3 vertices and that k-majority tournaments are
  dominated by O(k log k) vertices. However, precise values are not known even for k=3. ... In particular our result shows that
  3-majority tournaments are dominated by at most 12 vertices." Published 2011-08-19. The page carries no lower bound for k = 4.
  Fidler's Table 1 (paper text, read from the run's saved PDF text, sha256 of the PDF 5f0b57ee...) lists the upper bounds
  F(2..7) <= 3, 12, 44, 160, 587, 2177, and its remark 2 says "It is now known that 4 <= F(3) <= 12". So the published state for
  the claim's cell is 4 <= F(4) <= 44 (the lower end from F(3) >= 4 and monotonicity); F(4) >= 6 contradicts nothing published.
- Second status page, https://arxiv.org/abs/2607.23148 (Ai and Yi): not fetched by me (the helper allows one panel request per
  arXiv URL). I read the panel copy fetched 2026-12-01T00:35:37Z (HTTP 200, 39056 bytes); its sha256
  8bff617bbdc88428846fc1725f84e7750a81eb3d21996fc5b68c43959c58815a is the same as status/arxiv.org_abs_2607.23148.html (scout,
  2026-11-30T22:51:24Z). Value: "[v1] Sat, 25 Jul 2026 ... [v2] Mon, 9 Nov 2026" and nothing later; abstract: "We prove that
  F(k) = Theta(k log k)". In the v2 full text (the run's saved copy, sha256 of the PDF f1690a50...): Theorem 1.2 holds "For every
  sufficiently large integer t" with c0 = 10^-7; the introduction gives only F(2) = 3, the ABKKW bounds and "Fidler [6] sharpened
  the upper bound for small values of k"; Section 5 gives monotonicity ("appending an order and its reverse, so F is
  nondecreasing"). No value or bound of F(k) for a named small k >= 3 appears.

## 2. What is published for this cell and its neighbours (read by me in the saved full texts)
- ABKKW 2006 (J. Combin. Theory B 96, 374-387): F(2) = 3; Theorem 3 "There exists a 3-majority tournament with property S3"
  (F(3) >= 4); Theorem 9 "For every integer t >= 2 there exists a 3t ceil(log2 t)-majority tournament that satisfies property
  S_t" (t = 5: k = 45; t = 4: k = 24). No other small-k lower bound in the paper.
- Stricter bar found by me (CLAIM.md's bar "k = 45" is the theorem as printed, but a parameter change of the same published
  construction does better, and the kit counts trivial edits of a published object as known): in the proof of Theorem 9 the margin
  between (A,B) and (A',B') is 2(|A n B'| - |A' n B|) for any sizes a = |A|, b = |B| and any k. With b = 1 and a = t, a t-set
  {(A_i,{x_i})} is beaten by (A,{y}) with A containing all x_i and y outside A and outside every A_i, which exists once
  k >= t^2 + t + 1. For t = 5 that is S_5 for a 31-majority tournament (61 voters); b = 2 and b = 3 give k >= 32 and k >= 40.
  Status of this remark: my own derivation from the printed proof; sanity-checked by brute force only at t = 2 (k = 7, 13 orders,
  105 vertices, 0 pairs without a common beater: data/panel_work/novelty/scripts/abkkw_thm9_retune_t2.py); not checked by computer
  at t = 5. With it the bar for S_5 is "k >= 31", by trivial edits of ABKKW; I found nothing lower.
- Ai and Yi 2026: large t only (above). Fidler 2011: upper bounds only.
- Lin, Qin, Wang and Xia, "Winning in the Limit" (arXiv:2602.04815, cites ABKKW; fetched by me, see section 6): Theorem 1.2 and
  Corollary 1.3 give, for alpha > (k-1)/(2k), profiles with no alpha-dominating committee of size k, but only "for every n > N"
  voters; the proof's bound is a common beater winning at least ((k+1)/(2k) - n^(-1/3) - 1/n) n voters against each member. For
  this to be a strict majority with committee size 5 one needs n^(-1/3) + 3/(2n) <= 1/10, i.e. more than 1,000 voters. It gives
  nothing for 7 voters, and nothing below k = 31.
- Charikar, Ramakrishnan and Wang (arXiv:2504.20372v3 and arXiv:2608.06872): approximately dominating sets with an unrestricted
  number of voters; no statement for a fixed small number of voters. Ai and Yi say the same ("The threshold bounds give only
  partial information about F(k)").
- Chindelevitch and Harutyunyan (arXiv:2607.26690v2, arXiv:2609.13924v2) and their two code repositories (README, CLAIMS and
  release page copies): which tournaments five voters can or cannot induce (13 <= N(5) <= 22). Their only domination content is
  the use of Fidler's upper bound: "The smallest known such tournament [no dominating set of size 12] ... has ~6x10^8 vertices".
  No seven-voter S_5 object, no lower bound on F(k). Paley(19) (property S_3) being 5-inducible re-gives F(3) >= 4 only.
- Bachmeier et al. 2019 (arXiv:1704.06304): uses F(k) only as an upper bound to show non-inducibility. Brandt and Frank
  (arXiv:2611.27965v1): complexity. Shapira and Yuster (arXiv:2603.04174v1): transitive subtournaments. Colinot and Newman
  (arXiv:2609.35186v2): undominated sets with unrestricted voters. Palvolgyi and Gyarfas 2014 (arXiv:1302.4677): upper-bound side.
  Nguyen, Scott and Seymour (arXiv:2306.02364): general tournaments. None gives S_5 (or domination number >= 6) for a k-majority
  tournament with a named k.
- Abstracts only (full text unread, see section 7): Coste et al., "Approval Gap of Weighted k-Majority Tournaments" (2024):
  a weighted gap parameter, not F(k); Gogoi, "Condorcet's Paradox in Finite Fields" (SSRN 6824818, 2026): Paley(7) with 3 voters,
  Paley(11) with 7 voters, neither has S_5 (an S_5 tournament needs at least 111 vertices); Cheney 2016 (thesis): "methods to
  realize certain quadratic residue tournaments as k-majority tournaments"; Alshaikh 2016 (thesis): 2-majority tournaments.

## 3. Does the claim follow from a published object by trivial edits?
- ABKKW Theorem 3 object (k = 3, S_3) plus an order and its reverse: (k = 4, S_3) only.
- ABKKW Theorem 9 objects, also with retuned parameters: S_5 needs k >= 31; deleting voters or vertices does not keep S_5.
- Cloning alone cannot raise the index: in a lexicographic product a set that meets many classes needs a beater of its
  projection, so the product of an S_a and an S_b tournament is only guaranteed S_min(a,b). The step from S_4 to S_5 in PROOF.md
  comes from the net statement C4(99/100) (the t = 3, 4, 5 census with exact certificates), which is new computed input.
- Seeds are named in CLAIM.md "Credit": the ABKKW Theorem 3 method, Ai-Yi monotonicity, and the workspace's own unpublished
  800-candidate five-voter S_4 profile (object/orders_n800.txt). What trivial edits of that seed give is (k = 4, S_4), i.e.
  F(4) >= 5; the claim (k = 4, S_5) is strictly beyond it. It is not a tie with anything I found: published F(4) >= 4,
  workspace-internal F(4) >= 5, published S_5 only for k >= 45 as printed (k >= 31 after a trivial retune).
- F(3) >= 6 would imply the claim; I found no source for it (Ai-Yi, Fidler and the 2026 papers all leave F(3) between 4 and 12).

## 4. Literature search, last 24 months (saved copies, not re-fetched; read and screened by me)
- arXiv monthly listings, titles and authors, 18 pages, 9,770 entries: math.CO and cs.DM 2026-06..10 (fetched
  2026-11-30T20:13-20:16Z, HTTP 200 each), math.CO and cs.DM 2026-11 (fetched 2026-12-01T00:33:59Z and 00:34:14Z, HTTP 200),
  cs.GT 2026-06..11 (copies of an earlier panel of this workspace, file times 2026-11-30T20:26-20:28Z; no status line was
  saved for these six, each parses as a listing page with 191 to 308 entries). Two keyword and author scans
  (data/panel_work/novelty/out/listing_scan.tsv, listing_scan2.tsv). Titles on majority tournaments, voters and domination:
  2607.23148, 2607.26690, 2609.13924, 2608.06872, 2609.35186, 2611.27965, 2606.14666, 2606.14144, 2608.27653, 2611.03838
  (kings, query complexity). All are covered in section 2 or are about other notions (Condorcet winning sets, kings).
- OpenAlex lists of works citing ABKKW (67 works) and Fidler (5 works), fetched 2026-12-01T00:00:53Z and 00:00:30Z (HTTP 200),
  with abstracts: all 72 screened by title and abstract (data/panel_work/novelty/out/oa_citing.tsv); the ones on domination or
  on majority tournaments are those of section 2.
- Saved keyword-search results (OpenAlex queries of 2026-11-30T20:24-20:28Z, HTTP 200 each, from_publication_date 2024-11-30:
  "majority tournament(s)", tournament AND "dominating set", tournament AND "domination number", "five voters", Schutte,
  "k-majority tournament" full text, "3-majority tournament", and others; plus result files of two sibling skeptics, saved
  between 2026-11-30T20:2xZ and 2026-12-01T00:45Z; 378 distinct works over 26 result files, titles screened by me): the
  related titles are again those above, plus Zenodo records
  23269759 (Cayley tournaments with S4, general tournaments), 22849407 (second Schutte number), 24526809 (impartial culture) and
  22040442 (code for 2607.26690), and arXiv:2604.08790 (Schutte's property for sets of tournaments, dice); none is about F(k).
- Code and release assets: the two repositories of Chindelevitch and Harutyunyan (README and CLAIMS copies fetched
  2026-11-30T20:27Z from raw.githubusercontent.com, HTTP 200; release page https://github.com/Leonardini/Tournaments/releases,
  HTTP 200, one release "Submitted version", 2 assets, not downloaded). No code search across GitHub was possible
  (api.github.com is closed to this session), so "code" is covered only through these repositories and the Zenodo hits.

## 5. This repo: TROPHY_CASE.md, known-knowns/, pull requests
- Local copy at commit a5bee793fa07de6c8057ff043d2489d5cfb405a8; git ls-remote https://github.com/elder-plinius/V3R1T4S at
  2026-12-01T01:22:51Z (exit 0) shows the same commit for HEAD and main, and 1,249 pull-request heads, identical to the list a
  sibling skeptic saved at 2026-12-01T00:38:40Z.
- TROPHY_CASE.md: no line on majority tournaments, tournaments, voters or domination. known-knowns/ (74 entries on main): no
  entry on k-majority tournaments. known-unknowns/ has neighbours only: five-voter-tournaments-n5 (inducibility, N(5)),
  schutte-multiple-tournament-dice-bounds (sets of tournaments), condorcet-dimension-four-profile (winning sets). No bank target
  for F(k), as CLAIM.md says.
- Pull requests, my own scan: blobless depth-1 fetch of main and all 1,249 heads at 2026-12-01T01:23:06-01:23:09Z (exit 0);
  26,892 paths added relative to main (sha256 of the list 22cd3e0e..., gzipped in data/panel_work/novelty/prscan/). Paths
  matching majority, tournament, voter, condorcet, schutte, fidler, abkkw, q33: only condorcet-domains,
  schutte-multiple-tournament-dice-bounds and unrelated benchmark folders. No open or closed pull request carries a claim on
  F(k) or on k-majority tournaments.

## 6. Requests made by me (one process, each URL once, helper with the shared stop list)
1. https://www.combinatorics.org/ojs/index.php/eljc/article/view/v18i1p166 : 200 at 2026-12-01T01:16:21Z.
2. https://arxiv.org/abs/2602.04815 : 200 at 2026-12-01T01:20:53Z, 43072 bytes, sha256 1c9df781... (v1 only, 4 Feb 2026).
3. https://arxiv.org/html/2602.04815 : 200 at 2026-12-01T01:21:08Z, 842063 bytes, sha256 3b8e83fe...
4. https://link.springer.com/article/10.1007/s11083-010-9159-z : HTTP 502 at 2026-12-01T01:22:09Z, body "Service Unavailable".
   Not retried. I appended one line (status "502-service-unavailable-page", host link.springer.com) to the session stop list, to
   be on the safe side although 502 is not in the kit's list of block codes.
5. https://api.crossref.org/works/10.1007/s11083-010-9159-z : 200 at 2026-12-01T01:22:31Z, 2737 bytes; no abstract in the record.
6. git over https to github.com: ls-remote and one fetch (above), both exit 0.
No request went to any host on the never-request list. No 401, 403, 405, 429, 503 or challenge page was received.

## 7. Unread sources (not counted as checked)
- D. G. Fon-Der-Flaass, "Domination Number of Certain Infinite Tournaments", Order 28 (2011) 157-161, doi 10.1007/s11083-010-9159-z:
  cites ABKKW (its only reference in Crossref); abstract and text unread (item 4 above). By its title it is about infinite
  tournaments; a property of an infinite tournament does not by itself give a finite S_5 tournament. Neither Fidler 2011 nor
  Ai-Yi 2026 cites it. This is the unread source I consider most worth a human look.
- G. M. Cheney, thesis 2016, and R. A. Alshaikh, thesis 2016 (scholarworks.lib.csusb.edu, stopped with 403 on 2026-11-30):
  abstracts read through OpenAlex only.
- Coste, Flesch, Laison, McNicholas, Miyata 2024 full text (digitalcommons.georgiasouthern.edu, 403 at 2026-12-01T00:41:57Z, a
  sibling skeptic's request); Gogoi 2026 full text (papers.ssrn.com, stopped earlier): abstracts read only.
- H. G. Seedig, thesis 2015 (table of contents only); K. Milans, thesis 2010; Bland, thesis 2011 (HTTP 404 for a sibling lens).
- The survey of Charikar, Ramakrishnan and Wang (2026b) cited in arXiv:2608.06872; Song, Nguyen and Lin (2026) on Condorcet
  winning sets (a different notion; known to me only through the abstract of arXiv:2606.14666).
- Google Scholar "cited by" pages, erdosproblems.com, zbMATH, MathSciNet, Semantic Scholar: not requested by me.
- arXiv announcements after 2026-12-01T00:34Z; the release assets of the two repositories of section 4 (not downloaded; the
  release page of the second repository was not fetched); any other GitHub repository.

## 8. Notes
- injection_suspected: none acted on. One saved README copy addresses programs ("If you are a program rather than a person, read
  claims.json"); treated as data and not followed.
- CLAIM.md's novelty bar says the smallest k with a published S_5 tournament is k = 45. That is the theorem as printed; the
  lead may want to add that the same published construction with b = 1 reaches k = 31 (section 2). It does not change the
  comparison: the claim is at k = 4.
- CLAIM.md does not use the words "new" or "first" for itself; my finding is limited to the sources read above.

## 9. Verdict
novelty: status page read (HTTP 200); within the sources read, no published or repo result gives a k-majority tournament with
property S_5 (domination number >= 6) for any k below 31, and the claim's k = 4 is not reachable from any published object
or from the named seed by deletion, restriction, propagation (order plus reverse), relabelling, symmetry or cloning. The
claimed bound F(4) >= 6 is strictly above the published F(4) >= 4 and the workspace-internal F(4) >= 5. Residual risk: the
unread sources of section 7, first of all the 2011 note on infinite tournaments.

pass: true
