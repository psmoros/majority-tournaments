# Dominating sets in majority tournaments: 5 ≤ F(3) ≤ 10 and F(4) ≥ 6

Pavlos Moros, November 2026.

Voters rank a set of candidates, and one candidate beats another when a majority of the voters rank it higher. A
set of candidates is dominating if every other candidate is beaten by one of its members. F(k) is the least size
that always suffices with 2k-1 voters, however many candidates there are. It was known that 4 ≤ F(3) ≤ 12 (Alon,
Brightwell, Kierstead, Kostochka and Winkler 2006; Fidler 2011). This note proves:

| Voters | Before | Now | How |
|---|---|---|---|
| 5 | 4 ≤ F(3) ≤ 12 | 5 ≤ F(3) ≤ 10 | upper bound by hand; lower bound computer-assisted |
| 7 | 4 ≤ F(4) ≤ 44 | 6 ≤ F(4) ≤ 35 | upper bound by hand; lower bound computer-assisted |

The upper bounds come from F(k) ≤ C(2k-1,k) for every k, a one-page proof that removes the additive constant from
Fidler's recursion. For k ≥ 5 a smaller bound follows from a remark of Charikar, Ramakrishnan and Wang (2025).

**Status.** Review draft, 30 November 2026. Comments and corrections are welcome (open an issue).

## Contents

| Path | What it is |
|---|---|
| `paper/majority-tournaments.pdf` | The note (10 pages). |
| `paper/majority-tournaments.tex` | Its LaTeX source. |
| `anc/` | Programs, certificates and full proof texts for each result; see `anc/README.md`. |

To rebuild the PDF: `cd paper && latexmk -pdf majority-tournaments.tex` (any recent TeX Live).
To rerun the computer checks: `cd anc/<folder> && sh verify-it-yourself/run_checks.sh` for each of `upper-bound`,
`f4-lower` and `f3-net` (seconds to a minute each); the full re-check of the seven-voter certificates is described
in `anc/f4-lower/RUN_IT_YOURSELF.md` and `anc/extras/independent-check/README.md`.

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
