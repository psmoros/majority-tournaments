#!/usr/bin/env python3
"""compare_orbits.py -- lens enum-c, run 2026-11-30-0811 (Q33).

Compare another lens's orbit list with ours (or any two lists) after re-canonicalising every line.

Input format (both files): one orbit per line; the first 5 whitespace-separated tokens are strict
orders of t points written as strings of point labels 0..t-1 from HIGHEST to LOWEST coordinate
value; the next token is the orbit size. Lines may come in any order, with the 5 strings in any
coordinate order and in any point labelling. Blank lines and lines starting with '#' are skipped.

Canonical form (the run's convention): the lexicographically smallest ascending-sorted 5-tuple of
strings over all t! relabellings of the points.

Usage:
  python3 compare_orbits.py OTHER [MINE]
MINE defaults to result/orbits{t}_c.txt next to this script (t from the string length in OTHER).
Exit code 0 iff the two lists are identical as sets of orbits with identical sizes and pass the
internal checks (no duplicate orbits inside a file, sizes summing to (t!)^5).
"""
import sys
import os
from itertools import permutations
from math import factorial


def canon(strings):
    t = len(strings[0])
    labels = [str(k) for k in range(t)]
    for s in strings:
        if len(s) != t or sorted(s) != labels:
            raise ValueError(f"not a permutation string of 0..{t-1}: {s!r}")
    best = None
    for sig in permutations(range(t)):
        img = tuple(sorted(''.join(str(sig[int(c)]) for c in s) for s in strings))
        if best is None or img < best:
            best = img
    return best


def load(path):
    """Return (t, dict canonical->size, list of problems)."""
    d, problems, t = {}, [], None
    with open(path) as f:
        for ln, line in enumerate(f, 1):
            line = line.strip()
            if not line or line.startswith('#'):
                continue
            tok = line.split()
            if len(tok) < 6:
                problems.append(f"{path}:{ln}: fewer than 6 tokens")
                continue
            strings, size = tok[:5], tok[5]
            try:
                c = canon(strings)
                size = int(size)
            except ValueError as e:
                problems.append(f"{path}:{ln}: {e}")
                continue
            if t is None:
                t = len(strings[0])
            elif len(strings[0]) != t:
                problems.append(f"{path}:{ln}: mixed t")
                continue
            if c in d:
                problems.append(f"{path}:{ln}: duplicate orbit {' '.join(c)} (also listed earlier)")
                continue
            d[c] = size
    return t, d, problems


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(2)
    other = sys.argv[1]
    t, D2, prob2 = load(other)
    if len(sys.argv) >= 3:
        mine = sys.argv[2]
    else:
        mine = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'result', f'orbits{t}_c.txt')
    t1, D1, prob1 = load(mine)
    total = factorial(t) ** 5 if t else 0
    ok = True
    print(f"MINE : {mine}: t={t1}, {len(D1)} orbits, size sum {sum(D1.values())}")
    print(f"OTHER: {other}: t={t}, {len(D2)} orbits, size sum {sum(D2.values())}")
    print(f"expected size sum (t!)^5 = {total}")
    for p in prob1 + prob2:
        print("PROBLEM:", p)
        ok = False
    if t1 != t:
        print("PROBLEM: different t")
        ok = False
    for name, D in (("MINE", D1), ("OTHER", D2)):
        if sum(D.values()) != total:
            print(f"PROBLEM: {name} sizes sum to {sum(D.values())}, not {total}")
            ok = False
    only1 = sorted(set(D1) - set(D2))
    only2 = sorted(set(D2) - set(D1))
    diffsize = sorted(c for c in set(D1) & set(D2) if D1[c] != D2[c])
    print(f"orbits only in MINE: {len(only1)}; only in OTHER: {len(only2)}; common with different size: {len(diffsize)}")
    for c in only1[:10]:
        print("  only MINE :", ' '.join(c), D1[c])
    for c in only2[:10]:
        print("  only OTHER:", ' '.join(c), D2[c])
    for c in diffsize[:10]:
        print("  size differs:", ' '.join(c), D1[c], D2[c])
    if only1 or only2 or diffsize:
        ok = False
    print("RESULT:", "IDENTICAL (same orbit set, same sizes)" if ok else "DIFFERENT")
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main()
