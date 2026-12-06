# Dominating sets in majority tournaments: 5 ≤ F(3) ≤ 10 and F(4) ≥ 6

Pavlos Moros, November and December 2026.

Voters rank a set of candidates, and one candidate beats another when a majority of the voters rank it higher. A
set of candidates is dominating if every other candidate is beaten by one of its members. F(k) is the least size
that always suffices with 2k-1 voters, however many candidates there are. It was known that 4 ≤ F(3) ≤ 12 (Alon,
Brightwell, Kierstead, Kostochka and Winkler 2006; Fidler 2011). This note proves:

| Voters | Before | Now | How |
|---|---|---|---|
| 5 | 4 ≤ F(3) ≤ 12 | 5 ≤ F(3) ≤ 10 | upper bound by hand; lower bound computer-assisted |
| 7 | 4 ≤ F(4) ≤ 44 | 6 ≤ F(4) ≤ 35 | upper bound by hand; lower bound computer-assisted |
| 15 | F(8) ≥ 4 (≥ 6 by version 0.1) | F(8) ≥ 7, so F(k) ≥ 7 for every k ≥ 8 | computer-assisted (new in version 0.2) |
| 19 | F(10) ≥ 5 (≥ 6 by version 0.1) | F(10) ≥ 8, so F(k) ≥ 8 for every k ≥ 10 | computer-assisted (new in version 0.2) |

The upper bounds come from F(k) ≤ C(2k-1,k) for every k, a one-page proof that removes the additive constant from
Fidler's recursion. For k ≥ 5 a smaller bound follows from a remark of Charikar, Ramakrishnan and Wang (2025).

**Status.** Review draft, version 0.2, dated 2 December 2026 and released on 6 December 2026 (version 0.1: 30 November
2026). Not peer reviewed. Comments and corrections are welcome (open an issue).

**New in version 0.2.** The lower bounds F(8) ≥ 7 and F(10) ≥ 8 (Sections 5 to 7 of the note; folders
`anc/f8-lower` and `anc/f10-lower`). The "before" column for these two rows is the bound max{4, floor((k+1)/2)} known
before this note (Alon et al. with monotonicity, and the first version of Ai and Yi's preprint); version 0.1 gave 6
for both, since F is non-decreasing. The results and proofs of version 0.1 are unchanged.

## Contents

| Path | What it is |
|---|---|
| `paper/majority-tournaments.pdf` | The note (29 pages; version 0.1 had 10). |
| `paper/majority-tournaments.tex` | Its LaTeX source. |
| `anc/` | Programs, certificates and full proof texts for each result; see `anc/README.md`. |

To rebuild the PDF: `cd paper && latexmk -pdf majority-tournaments.tex` (any recent TeX Live).
To rerun the computer checks: `cd anc/<folder> && sh verify-it-yourself/run_checks.sh` for each of `upper-bound`,
`f4-lower` and `f3-net` (seconds to a minute each); the full re-check of the seven-voter certificates is described
in `anc/f4-lower/RUN_IT_YOURSELF.md` and `anc/extras/independent-check/README.md`. The two folders added in version
0.2 are laid out differently: see `anc/README-v0.2.md` and each folder's `RUN_IT_YOURSELF.md` (minutes; the first
programs for F(8) ≥ 7 need numpy and scipy).

## AI assistance

The arguments, programs and text were developed with Claude (Anthropic), running in an automated workflow set up and
directed by the author, and were re-checked there by separate review passes and separately written programs. The
mathematical claims and their presentation remain the author's responsibility.

## Licence

The paper (text and figures) is licensed under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). The
programs in `anc/` are licensed under the MIT licence (see `LICENSE.md`).

## How to cite

Please cite the Zenodo record, https://doi.org/10.5281/zenodo.24707864 (all versions). The paper as a PDF is in
the record and at `paper/majority-tournaments.pdf`.
