# Cluster and circular families

[All topics](../main.md)

## Target

Prove the square reset bound using a one-cluster action and determine what remains true when that action requires a word of length greater than one.

## Current Result

For a synchronizing $n$-state DFA with one-cluster letter of cycle length $m\ge2$ and level $\ell$, [T-ONE-CLUSTER](thm-one-cluster.md) gives $\operatorname{rt}\le(m-1)(n-1)+m\ell\le(n-1)^2$. For $m=1$ powering suffices. [T-PAID-CLUSTER](thm-paid-cluster.md) gives the cost-adjusted bound for a word of length $s$.

## Proof Routes

- **Annuli.** [Cycle extension](thm-one-cluster.md) works on a unique cycle. In [the paid version](thm-paid-cluster.md), subtract $(s-1)(n-1+(m-2)h)$ from $s((m-1)(n-1)+m\ell)$, where $h=\lceil(n-m)/\ell\rceil$ for $\ell>0$ and zero otherwise.
- **Returns.** [Almost-circular return words](lem-almost-circular-returns.md) give a restricted alphabet for a particular level-one action. [The head bound](thm-head-cluster.md) uses additional radical conditions in reducible $\mathcal E_2$.

## Obstructions

[Several cycles](fail-multicluster-annulus.md) defeat the annular calculation on the union of cyclic states. [Two paid returns](fail-paid-returns.md) can cost 26 when the square is 25. [T-LONG-RUN](thm-long-run.md) forces a run of at least $n-1$ rotations in any square reset of $C_n$ for $n\ge4$.

## Next Steps

Look for inexpensive extra returns as in [F-PAID-RETURNS](fail-paid-returns.md), keeping entry cost in the budget. For a permutation with several cycles, use [cycle-count and flow arguments](main-cycles.md) instead of the single-cycle annulus.
