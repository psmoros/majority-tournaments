# Status snapshot (pages not copied; fetched once each with an honest client)

| URL | fetched (UTC) | HTTP | bytes | sha256 of the page | extracted |
|---|---|---|---|---|---|
| https://www.combinatorics.org/ojs/index.php/eljc/article/view/v18i1p166 | 2026-11-30T22:51:28Z | 200 | 18072 | d7a04f79b964ed1c31f0ca0b8568e5d37c235db2e5179e123aa14873b501919e | Fidler 2011, "A Recurrence for Bounds on Dominating Sets in $k$-Majority Tournaments" (Electron. J. Combin. 18 (2011) #P166, doi 10.37236/653): "3-majority tournaments are dominated by at most 12 vertices"; Table 1 ("Some upper bounds for small k"), k = 2..7: 3, 12, 44, 160, 587, 2177 |

Re-fetched by the review panel's NOVELTY skeptic at 2026-12-01T01:16:20Z: HTTP 200, 18072 bytes, sha256
97a2a03beba9b28f1b235810d57110d723127149a9861b618ac9f3e1a40f3035; the skeptic reports that it differs from the first
copy only in the page's csrfToken value (panel/novelty.md, section 1).

Compared cell: the upper bound on F(3); published value 12 (Fidler 2011, Corollary 2); this proof gives 10. The same
proof gives F(4) <= 35 against Fidler's 44.

## Other published bounds compared (read from the paper text, not from a table)
Charikar, Ramakrishnan, Wang, "Approximately Dominating Sets in Elections", arXiv 2504.20372v3
(https://arxiv.org/abs/2504.20372), Remark 1: k_alpha <= k for alpha <= 1/2 - delta(k). Applied with 2k-1 voters it
implies F(k) <= min{K : delta(K) < 1/(4k-2)}, which is 37, 73, 122, 183, 257 for k = 3..7 (recomputed by the panel
with exact fractions, panel/criterion.md and panel/novelty.md).

| k | C(2k-1,k) (this proof) | Fidler Table 1 | implied by CRW Remark 1 | smallest explicit bound |
|---|---|---|---|---|
| 3 | 10 | 12 | 37 | 10 (this proof) |
| 4 | 35 | 44 | 73 | 35 (this proof) |
| 5 | 126 | 160 | 122 | 122 (CRW) |
| 6 | 462 | 587 | 183 | 183 (CRW) |
| 7 | 1716 | 2177 | 257 | 257 (CRW) |

So the proof gives the smallest explicit bound known to the panel only at k = 3 and k = 4.
Licence note: the journal page names no licence for the paper, so the paper is cited with its URL and DOI and not
copied here; the arXiv paper is cited, not copied.
