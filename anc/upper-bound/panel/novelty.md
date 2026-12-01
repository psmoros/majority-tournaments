(Saved by the run's main session (the lead session of run 2026-11-30-2246), verbatim, from the subagent's returned text (its SubagentHandback, the part between the PANEL FILE markers), at 2026-12-01T01:53:51Z; model: Fable 5.2 (Agent tool, model fable); no opus fallback was needed.)

# NOVELTY (panel, repair folder 2026-12-01-0102 of run 2026-11-30-2246)

context: subagent started by the run's lead session (Agent tool), model Fable 5.2 (fable)
lens name used for requests: NOVELTY-0102. Work done 2026-12-01 01:16Z to 01:30Z. File names are relative to claim/.

## Claim judged
CLAIM.md: Fidler's Proposition 1 holds with F*(t,m) = C(m,t) (Theorem B), hence F(k) <= C(2k-1,k) for every k >= 1, in particular F(3) <= 10. Whether the proof is correct is not judged here, only whether the result is new.

## 1. Primary status page (fetched once by me, honest client, no retry)
- URL: https://www.combinatorics.org/ojs/index.php/eljc/article/view/v18i1p166
- Fetched 2026-12-01T01:16:20Z, HTTP 200, 18072 bytes, sha256 97a2a03beba9b28f1b235810d57110d723127149a9861b618ac9f3e1a40f3035 (copy: ../data/panel_work/novelty/fetched/combinatorics.org_v18i1p166.html).
- It differs from status/combinatorics.org_v18i1p166.html (sha256 d7a04f79...) only in the page's csrfToken value.
- Value quoted from the page (abstract of D. Fidler, "A Recurrence for Bounds on Dominating Sets in $k$-Majority Tournaments", Electron. J. Combin. 18(1) (2011) #P166, published 2011-08-19, DOI 10.37236/653): "In particular our result shows that $3$-majority tournaments are dominated by at most $12$ vertices."
- The page carries no erratum, comment or addendum notice.
- Full text (papers/fidler2011.txt): Table 1 gives 3, 12, 44, 160, 587, 2177 for k = 2..7; Corollary 2 "F(3) ≤ 12"; Further remarks 2: "It is now known that 4 ≤ F(3) ≤ 12."

## 2. The published objects for this cell and its neighbours
- Fidler Theorem 1: F*(t,m) = 1 + F*(t,m-1) + F*(t-1,m-1), with F*(1,m) = m and F*(m,m) = 1.
- Fidler Theorem 2: F*(2,m) = m(m-1)/2, F*(m-1,m) = 2m-3, and the same recursion with "+1" for t > 2, m > t+1.
- Corollary 2: F(3) <= F*(3,5) = 1 + 5 + 6 = 12.
- Fidler's Theorem 2 already equals C(m,t) at t = 2 (and at t = 1 and t = m), so the "+1" is already absent there in the published paper. The claim is new only for 3 <= t <= m-1 on the A side, and for the B-side value (m instead of 2m-3 at t = m-1). PROOF.md lines 172-173 say this; check/binom_table.py (run by me) prints the same comparison.
- Is 10 a trivial edit of the published object? No. Evaluating Fidler's published functions gives F*(3,5) = 12; getting 10 needs F*(3,4) <= 4 (published: 5) and the recursion without "+1" at t = 3 (published: with "+1"). Neither follows from the published statements by relabelling, restriction, symmetry (the note after Definition 1) or re-evaluation. It needs a changed proof step.
- Neighbouring cells, C(2k-1,k) against known bounds:

| k | claim C(2k-1,k) | Fidler Table 1 | implied by CRW Remark 1 | result |
|---|---|---|---|---|
| 1 | 1 | - | - | tie with F(1) = 1 |
| 2 | 3 | 3 | 13 | tie with F(2) = 3 (ABKKW Theorem 1) |
| 3 | 10 | 12 | 37 | strictly better |
| 4 | 35 | 44 | 73 | strictly better |
| 5 | 126 | 160 | 122 | not the best known |
| 6 | 462 | 587 | 183 | not the best known |
| 7 | 1716 | 2177 | 257 | not the best known |

- The workspace's own earlier unpublished bound F(3) <= 11 (run 2026-11-30-1805, cited in CLAIM.md) is also strictly beaten; no pull request carries it (section 5).

## 3. Is CLAIM.md's comparison paragraph accurate? Yes.
- papers/crw_2504.20372v3.txt, Remark 1 (line 351): "The argument in general shows that $k_{\alpha}\leq k$ for $\alpha\leq\frac{1}{2}-\delta(k)$", with delta(2) = 3/8, delta(3) = 17/54, delta(4) = 71/256.
- Question 1 in the same text defines an alpha-dominating set: for every outside candidate a there is one b in S that at least an alpha fraction of voters prefer to a. With 2k-1 voters, alpha > (k-1)/(2k-1) forces at least k voters, so S dominates the k-majority tournament. The condition is delta(K) < 1/(4k-2), as CLAIM.md states.
- Recomputed by me two ways: exact fractions with delta(K) = K!/(2 K^(K+1)) * sum_{j<K} K^j/j! (reproduces 3/8, 17/54, 71/256), and numerical integration of the Birnbaum-Tingey formula for the one-sided Kolmogorov-Smirnov statistic. Both agree.
- Smallest K with delta(K) < 1/(4k-2): 37, 73, 122, 183, 257 for k = 3..7 (delta(36) = 0.100044 > 1/10 > delta(37) = 0.098739). These are CLAIM.md's numbers. First k where this is below C(2k-1,k): k = 5 (122 < 126).
- The paper prints no F(k) values. The link to F(k) is published only asymptotically: papers/aiyi_2607.23148v2.txt lines 104-107, "The threshold 1/2−1/(4r) therefore gives exactly the strict-majority tournament, so the approximate upper bound in this case gives F(k) = O(k²)."
- "Theorem B itself is not implied by that remark": agreed. The CRW set is drawn from all candidates, not from one side of a bipartition.
- ABKKW Theorem 4 is quoted correctly (papers/abkkw2.txt line 359, "(80 + o(1)) k log k"); it has no explicit small-k value.

## 4. Literature (PREREG item 4 and the last 24 months)

### Works citing Fidler 2011
Saved OpenAlex list, 5 works, fetched 2026-12-01T00:00:30Z, HTTP 200 (../data/novelty_saved/openalex_and_pages_binom-archaeo/oa_cites_fidler.json). No work in this list or among the ABKKW-citing works that I read (next subsection) states F(k) <= C(2k-1,k), F(3) <= 10 (or 11), F(4) <= 35, or the recursion without "+1".
1. Ai and Yi, arXiv 2607.23148v2 (9 Nov 2026). Read: papers/aiyi_2607.23148v2.txt. Line 51: "Fidler [6] sharpened the upper bound for small values of k." Its upper bound is ABKKW Theorem 4. No small-k value.
2. Chindelevitch and Harutyunyan, "Tournaments determined by three and five voters", arXiv 2607.26690v2 (v2 dated 22 Oct 2026). Read: raw page https://arxiv.org/html/2607.26690v2 saved by an earlier skeptic of this workspace (fetched 2026-11-30T20:21:49Z, HTTP 200, sha256 14c4a822...), text extracted by me. Quote: "every majority tournament of 5 voters has a dominating set of size at most 12 – a theorem of Fidler (2011), valid for tournaments of every order". So 12 was still the stated bound in October 2026.
3. Bachmeier, Brandt, Geist, Harrenstein et al., JCSS 2019. Read the arXiv version 1704.06304v1 (saved PDF, sha256 84136ce7...). There k is the number of voters: "the best currently available bound for k = 5 is F(5) ≤ 12 (Fidler, 2011)"; "for 7 voters, we only know that F(7) ≤ 44 (Fidler, 2011)". The journal version itself is unread.
4. Coste, Flesch, Laison, McNicholas, "Approval Gap of Weighted k-Majority Tournaments" (TAG 2024). Read the arXiv version only: https://arxiv.org/pdf/1808.02076, fetched by me 2026-12-01T01:24:44Z, HTTP 200, sha256 04ffc54c.... Quote: "In particular Fidler showed that F (3) ≤ 12 [5]." It studies a different quantity. The journal version is unread (host stop-listed).
5. Seedig, doctoral thesis, TU Munich 2015: unread.

### Works citing ABKKW 2006
Saved OpenAlex list, 67 works, fetched 2026-12-01T00:00:53Z, HTTP 200 (oa_cites_abkkw.json in the same folder). I rebuilt every available abstract from the list and checked titles and abstracts for the topic. Works inside the 24-month window:
- Read in full text: Ai-Yi (above); CRW "Approximately Dominating Sets in Elections" (papers/crw_2504.20372v3.txt; v3 is the latest version on the abstract page saved at 2026-12-01T00:43:56Z); CRW "Pessimal Elections for Approximately Dominating Sets", arXiv 2608.06872v1 (saved raw page; a lower bound (1+o(1))/(32 pi eps^2); no F(k) value); Shapira and Yuster, arXiv 2603.04174v1 (saved raw page, fetched 2026-11-30T20:28:53Z; transitive subtournaments; cites only the O(k log k) bound; its Lemma 2.3 partitions the vertex set into C(2k-1,k) pairs and is not a dominating-set bound); Chindelevitch and Harutyunyan, arXiv 2609.13924v2 (saved raw page, fetched 2026-12-01T00:41:15Z; no domination bound); Brandt and Frank, arXiv 2611.27965v1 (saved raw page, fetched 2026-12-01T00:41:30Z; cites ABKKW only in the reference list); Bourneuf, Charbit, Thomassé, arXiv 2504.02992v2 (https://arxiv.org/html/2504.02992v2 fetched by me 2026-12-01T01:26:06Z, HTTP 200, sha256 90f7cbf3...; Theorem 16: (1/2 - eps)-majority digraphs have domination number O(1/eps^2), no explicit constant); Nguyen, Scott, Seymour, arXiv 2306.02364v2 (saved PDF; mentions only the Omega(k/log k) lower bound).
- Abstract only: Lin, Qin, Wang, Xia, arXiv 2602.04815 (random elections, average case).
- Off topic by title and abstract, not read: Collins (thesis record), Malinovsky (two records), Geniet-Thomassé 2025, Biniaz et al. 2025, Mulrenin-Pohoata-Zakharov 2024.
- Older works checked because of their subject: Pálvölgyi and Gyárfás 2014 (saved text pg/pg.txt): Proposition 3 gives maj(k) <= p(sum_{i>=k} C(2k-1,i)) with p(.) not explicit, "with a very poor bound". The two CSUSB theses of 2016 (Alshaikh, Cheney): abstracts only; they concern realizability, not upper bounds on F(k).

### Other 2026 papers found through the listings
- Aboulker et al., arXiv 2606.07748v1 (saved text): Theorem 21 bounds domination by a function of the partial order decomposition number through the Bousquet-Lochet-Thomassé theorem; no explicit small value.
- Colinot and Newman, arXiv 2609.35186v2 (16 Nov 2026; saved raw page fetched 2026-11-30T20:22:34Z): domination number at most ceil(4.9109 c) for fractional dichromatic number c, and Theorem 18 (O(2^k k^2) for k-arc-coloured tournaments). The paper does not mention majority tournaments or ABKKW. k-majority tournaments have unbounded fractional dichromatic number, and with C(5,3) = 10 transitive colours Theorem 18 is far above 10. Not prior art.
- Ramakrishnan, "Condorcet quintets – a proof from the book" (https://theorydish.blog/2026/09/11/condorcet-quintets-a-proof-from-the-book/, fetched by me 2026-12-01T01:25:56Z, HTTP 200; found through https://theorydish.blog/ fetched 01:25:49Z, HTTP 200): Condorcet winning sets only; no majority-tournament bound.

### arXiv listings
- Saved monthly listings, June to November 2026, title scan by me. math.CO and cs.DM for June-October: fetched 2026-11-30 20:13Z-20:16Z, HTTP 200. math.CO and cs.DM for November: fetched 2026-12-01 00:33:59Z and 00:34:14Z, HTTP 200. cs.GT for June-November: fetched 2026-11-30 about 20:26Z-20:28Z by an earlier skeptic.
- Entries: math.CO 852, 1046, 1070, 1477, 1460, 1366; cs.DM 121, 169, 146, 181, 193, 208; cs.GT 231, 191, 212, 298, 308, 241. Each matches the page's "Total of N entries".
- Terms: tournament, majorit, voter, election, condorcet, dominating set, domination number, dice, committee.
- On-topic hits: 2606.07748, 2606.14666 (Condorcet winning sets), 2607.23148, 2607.26690, 2608.06872, 2609.13924, 2609.35186. All are read above except 2606.14666 (abstract page only; collective winning sets). The other hits are unrelated by title.
- Newest announcement pages, fetched by me once each: https://arxiv.org/list/math.CO/new (2026-12-01T01:27:36Z, HTTP 200, 156 entries), https://arxiv.org/list/cs.DM/new (01:27:51Z, HTTP 200, 26 entries), https://arxiv.org/list/cs.GT/new (01:28:06Z, HTTP 200, 38 entries). All three show "Showing new listings for Monday, 30 November 2026". Titles and abstracts scanned: no entry on majority tournaments or their domination.

### Other searches
- Crossref (2 queries) and zbMATH (1 query) result files saved by an earlier skeptic at 2026-12-01T00:42Z, HTTP 200, re-read by me: the only on-topic records are ABKKW 2006, Fidler 2011 and Coste et al. 2024.
- Web search tool, 7 queries by me (F(3) with 10 or 11; five voters dominating set; binom(2k-1,k) with domination; asymmetric bipartite majority tournament; 2025-2026 improvements): no source with a bound below 12 for k = 3 or below 44 for k = 4.
- Code: the README files and releases page of the two Chindelevitch tournament repositories (saved by an earlier skeptic at 2026-11-30T20:27Z, HTTP 200) contain no line on domination or Fidler.

## 5. This repo: TROPHY_CASE.md, known-knowns/, pull requests
- Local repo copy at commit a5bee793fa07de6c8057ff043d2489d5cfb405a8 (equal to the remote main at 2026-12-01T01:21:46Z).
- TROPHY_CASE.md (100 lines): no line with majority, tournament, Fidler or domination.
- known-knowns/ (74 targets): none on k-majority tournaments. Nearest: schutte-multiple-tournament-dice-bounds (a different function f(m,k)) and condorcet-domains.
- bank/targets.json: nearest targets are five-voter-tournaments-n5 (N(5)), condorcet-dimension-four-profile and schutte-multiple-tournament-dice-bounds. None is F(k).
- Pull requests, open and closed: git ls-remote over https to github.com at 2026-12-01T01:21:46Z listed 1,249 pull-request heads, identical ref for ref to the list taken at 2026-12-01T00:38:28Z. I fetched all 1,249 heads plus main (blobless, finished 01:22:02Z) and listed every path of every head: 34,974 distinct paths, 1,250 of 1,250 refs listed without error. Paths matching majority, tournament, fidler, voter, abmt, dominating, domination, k-maj, q33 or 2k-1 belong only to the Schütte dice target and to queens and knight domination targets. No pull request concerns domination in k-majority tournaments. (../data/panel_work/novelty/prscan/: lsremote.txt sha256 570443bd..., all_paths.txt.gz sha256 9ba9ea91....)

## 6. Unread sources (not counted as checked)
- Seedig, "Majority Relations and Tournament Solutions", thesis, TU Munich 2015 (cites Fidler).
- Coste et al., journal version, Theory and Applications of Graphs 2024 (host stopped with 403 at 2026-12-01T00:41:57Z by another lens; arXiv v1 read instead).
- Bachmeier et al., journal version, JCSS 2019 (arXiv v1 read instead).
- Alshaikh 2016 and Cheney 2016, CSUSB theses (host on the stop list; abstracts only).
- Lin, Qin, Wang, Xia, arXiv 2602.04815 (abstract only).
- arXiv 2606.14666 (abstract page only).
- The remaining ABKKW-citing works that are off topic by title and abstract (section 4), and the pre-2024 ones not named above.
- Works citing Charikar-Ramakrishnan-Wang 2025: no list available to me (api.openalex.org is stop-listed). Covered only through the arXiv listing scan and the papers read.
- arXiv submissions after the Monday 30 November 2026 announcement (roughly 27-30 November): not yet listed at 01:28Z.
- The monthly listing scan is by title only.
- Not queried by me: OpenAlex, Semantic Scholar, zbMATH, Google Scholar (stop-listed or forbidden).

## 7. Requests and stops
- 8 requests through the panel helper, each URL once, all HTTP 200: the status page, arXiv pdf 1808.02076, two theorydish.blog pages, arXiv html 2504.02992v2, three arXiv /new listing pages. Plus git ls-remote and one git fetch over https to github.com.
- No 401, 403, 405, 429, 503 or challenge page in this lens; no line added to the stop list by this lens. The stop lists were read before each request by the helper; no listed host or URL was requested.
- Raw arXiv pages that the panel ledger no longer allows were read from copies saved earlier in this workspace (fetch times above) and not requested again.
- injection_suspected: no. No fetched page contained text addressed to an agent.

## 8. Verdict
- The status page was read (HTTP 200): the published bar is F(3) <= 12.
- No source read states F(3) <= 10 or 11, F(4) <= 35, F(k) <= C(2k-1,k), or Fidler's recursion without "+1" beyond the t = 2 case already in Fidler's Theorem 2, which PROOF.md acknowledges. Papers of July to November 2026 by authors working on this exact problem still give 12 as the bound for five voters.
- 10 is not reachable from Fidler's published statements by trivial edits.
- The result strictly beats everything known at k = 3 (10 < 12 published, < 11 in this workspace, < 37) and k = 4 (35 < 44 < 73). At k = 1, 2 it ties known exact values, and at k >= 5 the bound implied by Charikar-Ramakrishnan-Wang is smaller. CLAIM.md says exactly this, and its numbers 37, 73, 122, 183, 257 are correct.
- Scope a public sentence should keep: the new explicit bounds are F(3) <= 10 and F(4) <= 35, plus Theorem B for asymmetric bipartite majority tournaments with 3 <= t <= m-1. "For every k" is true but is a record only at k = 3 and 4.
- Limits of this check: section 6.

novelty: status read, no prior statement found, strictly better than the published and implied bounds at k = 3 and k = 4
pass: true
