# Status snapshot (pages not copied; each fetched once with an honest client)

| URL | fetched (UTC) | HTTP | bytes | sha256 of the page | extracted |
|---|---|---|---|---|---|
| https://www.combinatorics.org/ojs/index.php/eljc/article/view/v18i1p166 | 2026-11-30T22:51:28Z (run scout) | 200 | 18072 | d7a04f79b964ed1c31f0ca0b8568e5d37c235db2e5179e123aa14873b501919e | D. Fidler, Electron. J. Combin. 18 (2011) #P166: "precise values are not known even for k=3", F(3) <= 12 (Corollary 2); no lower bound for k = 4 on the page |
| https://www.combinatorics.org/ojs/index.php/eljc/article/view/v18i1p166 | 2026-12-01T01:16:21Z (panel NOVELTY skeptic) | 200 | 18072 | ce850b183b36573912d2153b10f865480c55284422d0be94e869973a496cc93f | same page; differs from the scout copy only in a hidden page token (csrfToken), as diffed by the skeptic |
| https://arxiv.org/abs/2607.23148 | 2026-11-30T22:51:24Z (run scout) | 200 | 39056 | 8bff617bbdc88428846fc1725f84e7750a81eb3d21996fc5b68c43959c58815a | J. Ai and X. Yi, "The maximum domination number of k-majority tournaments", v1 and v2 only; Theorem 1.2 "for every sufficiently large integer t"; Section 5: F is nondecreasing (append an order and its reverse); no small values |

The scout's two copies are kept in the claim folder (status/), not here; the sha256 values above are those of the
saved copies (claim SHA256SUMS.txt) and of claim CLAIM.md's status record. The panel re-fetch is from
panel/novelty.md section 1.

Extracted bar (the compared cell):
- Published lower bound on F(4): 4. Fidler's paper (remark 2 of the paper text) states "It is now known that
  4 <= F(3) <= 12"; F(3) >= 4 is from Alon, Brightwell, Kierstead, Kostochka, Winkler, J. Combin. Theory Ser. B 96
  (2006) 374-387; F is nondecreasing (Ai and Yi, Section 5), so F(4) >= 4. Published upper bound F(4) <= 44 (Fidler,
  Table 1).
- Property S_5 for a k-majority tournament was published only for k >= 45 (ABKKW Theorem 9 as printed); the panel's
  NOVELTY skeptic remarks that a retune of the parameters of ABKKW Theorem 9 gives k >= 31, and found nothing lower.
- This package: S_5 at k = 4 (seven voters), so F(4) >= 6 (value 6 against the table value 4).

Sources not read (blocked to agents or behind a login; not treated as checked): Cheney's 2016 CSUSB thesis
(scholarworks.lib.csusb.edu, HTTP 403), Google Scholar "cited by" pages, erdosproblems.com, Springer login pages.
The journal pages of ABKKW and Ai-Yi full texts were read from saved copies of the run (not copied here).
Licence note: no third-party page, PDF or dataset is copied into this package; the papers are cited.
