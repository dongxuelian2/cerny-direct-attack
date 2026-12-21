# Literal histories and charged extensions

[All topics](../main.md) · [Node index](index-history.md)

## Target

For a globally shortest reset $w$ of length $L$, follow every literal inverse suffix from the terminal singleton back to $Q$. With $d$ the real rank of these indicators including both endpoints, is $L\le(n-1)(d-1)$ for **every** shortest reset? See [FH1](goal-full-history.md).

## Current Result

[L-BOOLEAN-CAPACITY](lem-boolean-capacity.md) gives $L\le |W\cap\{0,1\}^n|-c-1\le2^d-c-1$, where $W$ spans the history and $c$ counts singleton vectors in $W$. This proves FH1 for $d\le3$ and $d=4,n\ge5$. [T-OPTIMAL-LOGARITHMIC-HISTORY](thm-optimal-logarithmic-history.md) attains rank $d$ at $n=2^d-1$ on all shortest resets, showing why a linear dimension lower bound fails.

## Proof Routes

- **Capacity.** [Balanced hyperplanes](lem-hyperplane-capacity.md) and [binary guards](lem-balanced-guards.md) sharpen Boolean counting. [Global feasibility](thm-history-feasibility.md) adds monotone distance labels and realization of every step.
- **Counterexamples.** [Kari](thm-kari-decrease.md) forces an inverse decrease. [Products](thm-kari-products.md) force arbitrarily many. [Maximal jumps](thm-maximal-jumps.md), [saturation transfer](thm-saturation-transfer.md) and [a unique dependent reset](thm-unique-dependent-reset.md) test dimension arguments.
- **Controls.** [Optimal chains](calc-optimal-log-history.md) and [a finite coefficient obstruction](calc-small-history.md) have specific finite domains. [N-RAW-PRESSURE](note-raw-pressure.md) and [N-BINARY-SEVEN](note-binary-seven.md) are exploratory.

## Obstructions

[Inverse greedy](fail-inverse-greedy.md) need not find a shortest reset. [Optimal policy stages](fail-optimal-independence.md) need not be independent. Counting a subset of stages, normalizing away endpoints or proving existence of a good reset changes the assertion.

## Next Steps

In unsolved ranges combine [shortcut constraints](thm-history-feasibility.md) with the Boolean bound. Test candidate spans for realizable transitions before treating a large intersection with the cube as a counterexample.
