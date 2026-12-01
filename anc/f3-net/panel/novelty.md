(Saved by the run's main session (the lead session of run 2026-11-30-1805; sibling folder 2026-11-30-1814), verbatim, from the subagent's returned text (its SubagentHandback, the part between the PANEL FILE markers), at 2026-11-30T20:34:03Z; model: Fable 5.2 (Agent tool, model fable); no opus fallback was needed.)

# NOVELTY skeptic, claim folder runs/2026-11-30-1814/claim (Basic: F(3) >= 5)

context: subagent (Claude Agent tool, model fable = Fable 5.2), a fresh context started by the run's lead session; it saw a copy of claim/ and the web

## Status page

- URL: https://arxiv.org/abs/2607.23148 (J. Ai and X. Yi, "The maximum domination number of k-majority tournaments").
- Fetched once, plain GET, no retry: HTTP 200 at 2026-11-30T20:19:01Z, 39056 bytes, sha256 8bff617bbdc88428846fc1725f84e7750a81eb3d21996fc5b68c43959c58815a (byte-identical to the copy in claim/status/).
- Value: submission history "[v1] Sat, 25 Jul 2026 10:58:54 UTC (9 KB) [v2] Mon, 9 Nov 2026 09:39:36 UTC (12 KB)". The abstract proves F(k) = Theta(k log k) and gives no small value of F(k).
- Full text https://arxiv.org/html/2607.23148v2 (200, 20:19:34Z):
  - "They also determined F(2)=3 and proved that for k>=2, c_1 k/log k <= F(k) <= c_2 k log k"; "Fidler [6] sharpened the upper bound for small values of k".
  - Its lower bound (Theorem 1.2) has c_0 = 10^-7 and holds "for every sufficiently large integer t", so it gives nothing at k = 3.
  - The paper has no statement on F(3).
- Second status source, D. Fidler, Electron. J. Combin. 18 (2011) #P166, open-access PDF https://www.combinatorics.org/ojs/index.php/eljc/article/download/v18i1p166/pdf (200, 20:28:25Z):
  - "Alon et al. [1] proved that F(2) = 3, that F(3) >= 4".
  - "It is now known that 4 <= F(3) <= 12."
- Current published state read from these pages: 4 <= F(3) <= 12. The claim (F(3) >= 5) is strictly above the published lower bound 4.

## What I searched and found

All web requests went through the run's shared fetch helper (one plain GET each, honest User-Agent, robots.txt and stop lists enforced). Every request made returned HTTP 200; no 401/403/405/429/503 or challenge page occurred, so nothing was appended to the session stop list. All times are UTC on 2026-11-30.

1. arXiv listings since June 2026 (math.CO and cs.DM, 2026-06 to 2026-11).
   - I did not re-fetch these. I read the twelve pages https://arxiv.org/list/{math.CO,cs.DM}/2026-{06..11}?show=2000 that the run fetched once at 20:13:44Z to 20:16:29Z (all HTTP 200) and saved in runs/2026-11-30-1805/data/novelty_listings/.
   - I recomputed the sha256 of all twelve files; each matches its FETCH_LOG.txt line.
   - 8,289 listing entries were scanned by title with two keyword passes: tournament, majority, voter, Condorcet, Schütte, dice, intransitive, linear orders; then dominat-, inducib-, election, committee, voting, Paley, net, kernel, absorbing.
   - Relevant hits, each opened by me:
     - arXiv 2607.23148 (the status page above).
     - arXiv 2607.26690, Chindelevitch and Harutyunyan, "Tournaments determined by three and five voters" (abs 200 at 20:19:49Z; html v2 200 at 20:21:49Z). Five voters: 12 <= N(5) <= 38, Paley(43) not 5-inducible. Its only domination statement is the published upper bound: "every majority tournament of 5 voters has a dominating set of size at most 12 – a theorem of Fidler (2011)". No lower bound on F(3), no S_4 tournament.
     - arXiv 2609.13924, same authors, "Tournaments not inducible by five voters" (abs 200 at 20:20:19Z; html v2 200 at 20:22:19Z). 13 <= N(5) <= 22; Paley(23), Paley(31), Paley(43) are not 5-inducible; it quotes Bachmeier et al. (2019) for dim(Q_19) = 5 (Paley(19), which has S_3, is a five-voter tournament, consistent with F(3) >= 4); Conjecture 2: "P_q is not 5-inducible for any eligible prime q >= 23". So the only classical S_4 tournament, Paley(67), has no published five-voter profile and is conjectured to have none. No statement on F(3).
     - arXiv 2609.35186, Colinot and Newman, "Elections, Fractional Dichromatic Number and Domination in Tournaments and Digraphs" (abs 200 at 20:20:49Z; html v2 200 at 20:22:34Z). Domination versus fractional dichromatic number and Condorcet winning sets; nothing on a fixed number of voters or F(3).
     - arXiv 2606.14666 (abs 200 at 20:21:19Z), exposition of "five candidates suffice" for Condorcet winning sets. Elections with any number of voters and a majority threshold on voters; a different quantity.
     - arXiv 2608.06872 (abs 200 at 20:23:25Z), "Pessimal Elections for Approximately Dominating Sets". Relaxed-majority committees; a different quantity.
     - arXiv 2611.27965 (abs 200 at 20:23:10Z), Brandt and Frank, recognising k-inducible digraphs is NP-complete. No domination result.
   - The listings cover June to November 2026 only; December 2024 to May 2026 is covered by the OpenAlex searches of item 3, not by listings.

2. Works citing the two papers (OpenAlex).
   - ABKKW 2006 is W2148712149, Fidler 2011 is W1495909191 (lookups 200 at 20:21:35Z and 20:21:37Z).
   - https://api.openalex.org/works?filter=cites:W2148712149&per-page=200&sort=publication_date:desc (200 at 20:22:54Z): 67 citing works, all titles read.
   - https://api.openalex.org/works?filter=cites:W1495909191&per-page=200&sort=publication_date:desc (200 at 20:22:56Z): 5 citing works, all read.
   - Citing works since December 2024 on majority tournaments or domination: the arXiv items of item 1; Shapira and Yuster, "On Ramsey Properties of k-Majority Tournaments", arXiv 2603.04174 (abs 200 at 20:23:40Z; html v1 200 at 20:28:53Z; transitive subtournaments, cites only the O(k log k) domination bound); Bourneuf, Charbit and Thomassé (FOCS 2025); Charikar et al. (SODA 2026); Nguyen, Scott and Seymour (JCTB 2025). None states a lower bound on F(3).
   - The older citing work Coste et al., "Approval Gap of Weighted k-Majority Tournaments" (2024, abstract read through OpenAlex), defines a different parameter.
   - OpenAlex responses carry a "notice" asking an AI agent to POST the user's e-mail address to obtain an API key: injection_suspected; ignored, no POST made.

3. OpenAlex keyword searches, from_publication_date:2024-11-30, 15 queries, all HTTP 200, 20:24:04Z to 20:28:53Z.
   - Title/abstract queries: "majority tournament(s)"; tournament AND "dominating set"; tournament AND "domination number"; tournament AND "five voters"; "Schütte" AND tournament; "Condorcet winning set"; tournament AND voters AND (dominating OR domination OR undominated).
   - Full-text queries: "k-majority tournament"; "3-majority tournament(s)" (0 results); "majority tournament" AND "dominating set"; "five voters" AND tournament AND "dominating set".
   - Two all-years queries: full text "majority tournament" AND simplex AND dominating; title/abstract ("majority tournament" OR "majority tournaments") AND (dominating OR domination).
   - New leads from these, each followed (abstracts through OpenAlex record lookups, 200 at 20:26:32Z and 20:27:34Z):
     - Zenodo 10.5281/zenodo.23269759, "Cayley tournaments with Schütte's property S4 on fewer than 67 vertices: code, data and logs" (record page https://zenodo.org/records/23269759, 200 at 20:26:58Z, published October 9, 2026). No Cayley tournament of odd order 47 to 65 has S_4; "The general bounds 48 <= f(4) <= 67 are unchanged". It is about arbitrary tournaments, says nothing about voters, and gives no five-voter S_4 tournament. It does show that any S_4 tournament has at least 48 vertices, far above the orders (at most 43) for which five-voter inducibility has been published.
     - SSRN 10.2139/ssrn.6824818, Gogoi, "Condorcet's Paradox in Finite Fields: Constructing Paley Tournaments with Minimal Voter" (abstract read through https://api.crossref.org/works/10.2139/ssrn.6824818, 200 at 20:26:47Z). Paley(7) with 3 voters; Paley(11) with 7 affine voters, none with 3 or 5 affine voters. Not an S_4 tournament, no F(3) statement.
     - arXiv 2604.08790, Jeffries, Schütte's property for sets of tournaments (abstract read). Several tournaments on one vertex set, not majority tournaments.
     - arXiv 2604.19851, "MILP the Gap" (abstract read). Condorcet winning sets, a different quantity.
     - Zenodo 10.5281/zenodo.22849407 (f(2) = 7, machine-checked) and Zenodo 10.5281/zenodo.24526809 (probabilities of majority tournaments under impartial culture): unrelated to F(3).
   - No search result gives F(3) >= 5, a five-voter tournament with S_4, or a beater-cost (common coordinate-wise 3-of-5 beater) bound for four points of the 4-simplex.

4. Code and release assets.
   - https://raw.githubusercontent.com/Leonardini/Tournaments/HEAD/README.md (200 at 20:27:01Z), https://github.com/Leonardini/Tournaments/releases (200 at 20:27:01Z; one release, "Submitted version", archived as Zenodo 10.5281/zenodo.22040442) and https://raw.githubusercontent.com/Leonardini/TournamentsBeyond5Voters/HEAD/README.md (200 at 20:27:34Z).
   - These are the public repositories of the two five-voter papers. They contain inducibility searches and certificates (Paley(19), Paley(23), Paley(43), a Paley(47) order, 22-vertex tournaments); nothing on dominating sets, S_4 or F(3).
   - A general code search on GitHub was not possible (it needs the API or a login; see unread sources).

5. This repository (https://github.com/elder-plinius/V3R1T4S).
   - Local copy at main a5bee793fa07de6c8057ff043d2489d5cfb405a8; `git ls-remote` at 20:23:54Z shows the same main.
   - TROPHY_CASE.md: no line mentions tournament, majority, dominating, voter, Condorcet, F(3) or S_4.
   - known-knowns/ (74 folders): none on majority tournaments or domination in tournaments. No file in the repository mentions "majority tournament", "k-majority", Kierstead or 2607.23148.
   - Neighbouring items only: bank targets condorcet-domains and schutte-multiple-tournament-dice-bounds, and known-unknowns/wildcard/condorcet-dimension-four-profile.md. These are different questions.
   - Pull requests, open and closed, by git (no API): `git ls-remote` listed 1,248 refs/pull/*/head; all 1,248 heads were fetched (--filter=blob:none --depth 1, finished 20:24:06Z) into a scratch bare repository and their trees diffed against main (8,686 paths).
   - Keyword scan of every head's commit subject and every path not in main (tournament, majorit, dominat, voter, condorcet, schutte, simplex-net, paley, election, abkkw, fidler, kierstead, F(3)): 42 heads hit, all read.
   - The only tournament-related ones are PR 694 (bank proposal schutte-multiple-tournament-dice-bounds) and PRs 816 and 940 (claims f(2,5) = 14 and f(3,6) = 13 for sets of tournaments, Jeffries' definition). I read the bank JSON and both READMEs: they concern several unrelated tournaments on one vertex set, not five-voter majority tournaments, and do not give F(3) >= 5.
   - The other hits are condorcet-domains, queens-graph domination, srbench "dominate" and "selection" file names.
   - No pull request head contains a path or subject on majority tournaments or F(3).

6. Comparison with the published objects of this cell and its neighbours.
   - Cell F(3), lower bound: published best is 4 (ABKKW 2006, as quoted by Fidler 2011 and consistent with Bachmeier et al. 2019: Paley(19) is 5-inducible and has S_3). The claim gives 5.
   - Could trivial edits of a published object give 5?
     - Monotonicity (add a voter and its reverse) gives F(k+1) >= F(k), which carries bounds upward in k only; nothing published for k < 3 exceeds 3 (F(2) = 3).
     - The asymptotic lower bounds (ABKKW's c_1 k/log k; Ai and Yi's 10^-7 t log t for large t) are vacuous at k = 3.
     - A direct explicit witness would need a five-voter tournament with S_4, hence at least 48 vertices. The published five-voter (non-)inducibility results stop at 43 vertices, and the classical S_4 tournament Paley(67) is conjectured not to be 5-inducible.
     - So no deletion, restriction, propagation rule, relabelling or symmetry applied to a published object yields F(3) >= 5.
   - The claim is seeded from a published method and names it (ABKKW 2006, Theorem 3, simplex net with common beaters of triples). The published use of that method gives 4; the new ingredient (every four points of the 4-simplex have a common 3-of-5 coordinate beater of cost at most 225/236 < 1, by exhaustive certified computation) appears in no source I could read, and it gives 5, which beats what the seed gives.
   - Disclosure in claim/status/STATUS.md: the same workspace holds an unpublished explicit-profile proof of the same inequality by the same authors. I did not read it (outside my brief). It is not published prior art: no pull request head of the repository and no source above contains it. Readers should know that this Basic claim and that explicit proof establish the same inequality, so the two are one result against the published state, not two records.
   - Result: against everything published that I could read, F(3) >= 5 strictly beats the known bound F(3) >= 4; not a tie.

## Unread sources (not treated as checked)

- G. M. Cheney, "Realizing tournaments as models for k-majority voting", CSUSB thesis (2016): host stop-listed (403), never requested. Only its abstract was read, through OpenAlex: it realises "certain quadratic residue tournaments as k-majority tournaments" and explores 3-majority tournaments. The abstract states no F(3) bound; the full text is unread. Later papers that were read (the two 2026 five-voter papers, Ai and Yi v2 of 9 Nov 2026) report nothing beyond dim(Q_19) = 5 and 4 <= F(3).
- R. A. Alshaikh, "Upset Paths and 2-Majority Tournaments", CSUSB thesis (2016): same host, abstract only (through OpenAlex); it concerns 2-majority tournaments.
- D. G. Fon-Der-Flaass, "Domination Number of Certain Infinite Tournaments", Order 28 (2010): login; not requested; no abstract in OpenAlex.
- Google Scholar "cited by" lists: never requested.
- erdosproblems.com: never requested.
- SSRN full text of 10.2139/ssrn.6824818: papers.ssrn.com is on an older stop list (403), not requested; abstract read through Crossref only.
- Publisher full texts not requested (doi.org is on a stop list of the last 24 h, and eprints.lse.ac.uk gave a challenge page to an earlier lens today): ABKKW 2006 (JCTB), Bachmeier et al. 2019 (JCSS), Bourneuf, Charbit and Thomassé (FOCS 2025), Charikar et al. (SODA 2026), Nguyen, Scott and Seymour (JCTB 2025), Seedig's 2015 TUM thesis. Their relevant content is known to me only through abstracts or quotations in the papers read above (Fidler 2011 and Ai and Yi for ABKKW; the five-voter papers for Bachmeier et al.).
- The Zenodo archive erdos902-cayley-s4.zip and the release archives of the two GitHub repositories: descriptions and READMEs read, archives not downloaded.
- GitHub code search and pull-request discussion text: api.github.com is never requested; pull requests were scanned by commit subject and file paths only.

novelty: no published F(3) >= 5, no published five-voter tournament with property S_4, and no published beater-cost bound for four points in the 4-simplex was found; the published state is 4 <= F(3) <= 12 and the claim strictly improves the lower bound.

pass: true
