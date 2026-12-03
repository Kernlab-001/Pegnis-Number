# Pegis-Number

A research workspace for a proposed finite-word bad-sequence function and a
recursive large-number construction.

> **Mathematical status: preliminary.** The supplied project blueprint contains
> small-value claims that conflict with its stated definition under the standard
> convention that finite words include the empty word. Do not cite the proposed
> values as established results.

## Definition used in this draft

Let \(\Sigma_n=\{1,\ldots,n\}\). A sequence \(w_1,\ldots,w_k\) is admissible
when:

1. \(|w_i|\le i\) for every \(i\);
2. for every \(i<j\), \(w_i\) is **not** a scattered subsequence of \(w_j\).

This draft includes the empty word \(\varepsilon\). A scattered subsequence
need not be contiguous; the empty word is a subsequence of every word.

The resulting maximum length, whose finiteness follows from Higman's lemma
together with König's lemma, is denoted \(\operatorname{Pegis}(n)\).

## Important inconsistency in the source blueprint

The original guide proposes:

- \(\operatorname{Pegis}(1)=1\)
- \(\operatorname{Pegis}(2)=3\)

But with the empty word allowed:

- \((1,\varepsilon)\) is admissible, so \(\operatorname{Pegis}(1)\ge 2\).
- \((1,22,2,\varepsilon)\) is admissible, so
  \(\operatorname{Pegis}(2)\ge 4\).

Therefore those proposed exact values cannot be correct under this
convention. If empty words were intended to be excluded, the definition must
say so and the values must be recomputed.

## Files

- `pegis_number.tex` — formal preliminary manuscript, including the finiteness
  argument and the convention conflict.
- `verify_pegis.py` — exhaustive depth-first search with a timeout. A completed
  search gives an exact result; a timeout gives only a lower-bound witness.
- `README.md` — project overview and current mathematical status.

## Run the verification script

Requires Python 3.10+; no third-party packages are needed.

```bash
python verify_pegis.py --check-blueprint
python verify_pegis.py --n 1 --timeout 10
python verify_pegis.py --n 2 --timeout 10
python verify_pegis.py --n 3 --timeout 10
```

The search is exhaustive only when it reports `RESULT: exhaustive search
completed`. `TIMEOUT` must never be presented as an exact value.

## Finiteness argument

The tree of admissible finite sequences is finitely branching because at
position \(i\) there are finitely many words of length at most \(i\). If
admissible sequences existed at arbitrarily large depths, König's lemma would
produce an infinite branch. That branch would be an infinite bad sequence for
the scattered-subsequence ordering, contradicting Higman's lemma. Thus the
maximum depth is finite.

This establishes finiteness, not a practical bound, an exact value, or a
comparison with Graham's number.

## Hyper-resonance operator: unresolved specification

The source guide proposes a recursion using
\(\operatorname{Pegis}^{\,b}(a)\), then defines higher levels with
\(\diamond_m\). The notation must be clarified as function iteration (if that
is intended), and domains, base cases, and recursion order must be stated
precisely. The final index in the source's expression for \(\mathfrak P\) is
also ambiguous. No numerical value for \(\mathfrak P\) is claimed here.

## Growth claims

No comparison with Googolplex, Graham's number, or a fast-growing hierarchy
is currently established. Such claims require explicit, proved inequalities
and a specified hierarchy convention. Higman's lemma alone does not establish
those comparisons.

## References

- G. Higman, “Ordering by divisibility in abstract algebras,” *Proceedings of
  the London Mathematical Society*, 3(2), 1952, 326–336.
