# Ancillary files: programs, certificates and full proof texts

Programs, certificates and full proof texts for the note in `../paper/` (P. Moros, review draft, version 0.2, 2 December
2026).

| Folder | Result | Paper section |
|---|---|---|
| `upper-bound/` | F(k) <= C(2k-1,k) for every k (written proof; finite checks of the argument on small cases) | 2 |
| `f4-lower/` | F(4) >= 6 (computer-assisted). Also holds the 800-candidate five-voter profile `object/orders_n800.txt` with property S_4, which gives F(3) >= 5, and its checkers | 3 and 4 |
| `f3-net/` | A second, independent computer-assisted proof of F(3) >= 5 (not needed for the note) | 3, last sentence |
| `f8-lower/` | F(8) >= 7 (computer-assisted; new in version 0.2; see `README-v0.2.md`) | 5, 6, 7.1, 7.2, 7.4 |
| `f10-lower/` | F(10) >= 8 (computer-assisted; new in version 0.2; see `README-v0.2.md`) | 5, 6, 7.1, 7.3, 7.4 |

Each of the first three folders is self-contained: `README.md` says what is claimed, `RUN_IT_YOURSELF.md` gives the commands, `object/` holds
the proof text and data, `verify-it-yourself/` holds short checkers, `how-we-built-it/` holds the full programs and
`SHA256SUMS` lists the files. Run each folder's `sh verify-it-yourself/run_checks.sh` from inside that folder.

`extras/` holds three things that are not part of those folders: `extras/orbit_reps_n800.txt` (the 160 orbit
representatives that define the 800-candidate profile, Section 3 of the note), `extras/crw-check/` (exact evaluation
of the thresholds in the comparison with Charikar, Ramakrishnan and Wang, Remark 2.6) and
`extras/independent-check/` (a second, independently written exact checker for the t = 5 certificates, with the
results of a complete run). `SHA256SUMS-extras` lists them.

`f8-lower/` and `f10-lower/` are described in `README-v0.2.md` and listed in `SHA256SUMS-v0.2`; each holds a full
proof text (`PROOF.md`), the commands (`RUN_IT_YOURSELF.md`) and the programs with their expected outputs (`check/`).

The first three folders and `extras/` were produced by an automated research workflow using Claude (Anthropic) and keep that workflow's own
wording: "workspace", "run", "panel" and "skeptic" refer to its internal stages, and `panel/` holds its review reports.
Folder names of the form `2026-..-psmoros-........` inside the texts are the workflow's package identifiers.
