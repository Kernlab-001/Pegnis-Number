#!/usr/bin/env python3
"""
verify_pegis.py

Exhaustive bounded search for the proposed Pegis(n) bad-sequence tree.

Convention: words include the empty word. This is the standard convention
for finite words unless a problem explicitly excludes it.

The search is exact only if it finishes. A timeout is not evidence that the
maximum is a particular value. For n=3, the search can become expensive.
"""

from __future__ import annotations

import argparse
import itertools
import time
from typing import Iterable, Optional

Word = tuple[int, ...]
Sequence = tuple[Word, ...]


def is_scattered_subsequence(w1: Word, w2: Word) -> bool:
    """Return True iff w1 is a (not necessarily contiguous) subsequence of w2."""
    j = 0
    for symbol in w2:
        if j < len(w1) and w1[j] == symbol:
            j += 1
    return j == len(w1)


def words_of_length_at_most(n: int, max_length: int) -> Iterable[Word]:
    """Generate every word over {1,...,n} with length <= max_length."""
    for length in range(max_length + 1):  # includes epsilon at length 0
        yield from itertools.product(range(1, n + 1), repeat=length)


def can_append(sequence: Sequence, candidate: Word) -> bool:
    """A candidate is legal iff no earlier word is its scattered subsequence."""
    return all(not is_scattered_subsequence(previous, candidate)
               for previous in sequence)


def find_longest(n: int, timeout_seconds: float) -> tuple[Optional[Sequence], bool, int]:
    """
    Depth-first exhaustive search.

    Returns (best_witness, complete, visited_nodes). If complete is False,
    best_witness is only the longest witness found before timeout, not a
    proven maximum.
    """
    if n < 1:
        raise ValueError("n must be a positive integer")
    deadline = time.monotonic() + timeout_seconds
    best: Sequence = ()
    visited = 0
    timed_out = False

    def dfs(prefix: Sequence) -> None:
        nonlocal best, visited, timed_out
        if time.monotonic() >= deadline:
            timed_out = True
            return

        visited += 1
        if len(prefix) > len(best):
            best = prefix

        next_index = len(prefix) + 1
        for candidate in words_of_length_at_most(n, next_index):
            if time.monotonic() >= deadline:
                timed_out = True
                return
            if can_append(prefix, candidate):
                dfs(prefix + (candidate,))
                if timed_out:
                    return

    dfs(())
    return best, not timed_out, visited


def format_word(word: Word) -> str:
    return "ε" if not word else "".join(map(str, word))


def print_witness(witness: Sequence) -> None:
    for i, word in enumerate(witness, start=1):
        print(f"  w_{i} = {format_word(word)}  (length {len(word)})")


def check_blueprint_claims() -> None:
    """Print explicit counterexamples to the PDF's proposed values."""
    n1 = ((1,), ())
    n2 = ((1,), (2, 2), (2,), ())
    assert all(len(w) <= i for i, w in enumerate(n1, 1))
    assert all(len(w) <= i for i, w in enumerate(n2, 1))
    assert all(can_append(n1[:i], n1[i]) for i in range(len(n1) - 1))
    assert all(can_append(n2[:i], n2[i]) for i in range(len(n2) - 1))
    print("Counterexample under the empty-word-allowed convention:")
    print(f"  Pegis(1) >= {len(n1)} witnessed by:")
    print_witness(n1)
    print(f"  Pegis(2) >= {len(n2)} witnessed by:")
    print_witness(n2)
    print("Therefore the blueprint's claims Pegis(1)=1 and Pegis(2)=3")
    print("are inconsistent with this convention.")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--n", type=int, default=1, help="alphabet size")
    parser.add_argument("--timeout", type=float, default=10.0,
                        help="time limit in seconds (default: 10)")
    parser.add_argument("--check-blueprint", action="store_true",
                        help="print explicit counterexamples to proposed values")
    args = parser.parse_args()

    if args.check_blueprint:
        check_blueprint_claims()

    print(f"\nSearching Pegis({args.n}) with timeout {args.timeout:g}s...")
    witness, complete, visited = find_longest(args.n, args.timeout)
    print(f"Visited nodes: {visited}")
    print(f"Longest witness found: {len(witness or ())}")
    print_witness(witness or ())
    if complete:
        print("RESULT: exhaustive search completed; this witness is optimal.")
    else:
        print("RESULT: TIMEOUT; witness is a lower bound only, not an exact value.")


if __name__ == "__main__":
    main()
