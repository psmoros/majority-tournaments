# Status snapshot (pages not copied; fetched once each with an honest client, plain GET, no retries)

| URL | fetched (UTC) | HTTP | bytes | sha256 of the page | extracted |
|---|---|---|---|---|---|
| https://arxiv.org/abs/2607.23148 | 2026-11-30T08:14:46Z | 200 | 39056 | 8bff617bbdc88428846fc1725f84e7750a81eb3d21996fc5b68c43959c58815a | J. Ai and X. Yi, "The maximum domination number of k-majority tournaments", v2 (9 Nov 2026) is the latest; F(k) = Theta(k log k); no small value of F(k) |
| https://www.combinatorics.org/ojs/index.php/eljc/article/view/v18i1p166 | 2026-11-30T08:14:54Z | 200 | 18072 | 38107957a379ef31dbceff8c9cfa8f7a1fd65a8cd3008c033e4ef66d9dfc6124 | Fidler 2011 abstract: "precise values are not known even for $k=3$"; 3-majority tournaments are dominated by at most 12 vertices |

The journal page is generated dynamically: a later fetch (2026-11-30T13:11:06Z, same length 18072 bytes) had sha256
2135b6073aa3d6e456f10e0fd478d76eb4f75b636a81266530fdccbc3767d548 (recorded in package 2026-11-30-psmoros-b8a8c4e9).
The review panel's NOVELTY skeptic re-fetched the pages (see panel/novelty.md for its times and hashes).
Compared cell: the lower bound on F(3); published value 4 (Alon et al. 2006); this object gives 5.
