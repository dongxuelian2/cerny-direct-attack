# Contracting protected states

[All topics](../main.md)

## Target

Reduce the number $r$ of protected states at fixed codimension $m$ and $q=n-r$, while preserving the properties needed to realize a [Problem 4 instance](def-avoid-compress.md).

## Current Result

For $m\ge4$ and $q\ge3m$, [T-MARK-STABILIZATION](thm-mark-stabilization.md) shows that the unrestricted finite-alphabet maximum stabilizes in $r$ by $q-2m$. [T-PARAMETER-ORDER](thm-parameter-order.md) proves monotonicity separately in $q$ and $r$ at fixed $m$. These statements concern extrema.

## Proof Routes

1. Given $\operatorname{ac}\ge L\ge m+3$ and slack $k=q-L$, [T-SLACK-COLLAPSE](thm-slack-collapse.md) produces a strongly connected model with $\min(r,k+1)$ marks. [L-SPARSE-ENTRANCES](lem-sparse-entrances.md) sharpens the entrance count under the two sparse-layer hypotheses.
2. Put $J=\max_f|Af\setminus A|$. [Synchronization](thm-sync-collapse.md) costs up to $J+1$ marks. [Initial reachability](thm-reachable-collapse.md) uses $m+J$. [Neutral permutations](lem-neutral-lift.md) reduce the latter to $m+J-1$ for $m\ge2$.
3. [Stabilization](thm-mark-stabilization.md) follows for arbitrary finite alphabets. Independently [cycle insertion](thm-cycle-insertion.md) works in a binary setting with a fixed-point and coprimality condition.

## Obstructions

The first contraction may add letters and carries no automatic synchronization or reaching word. [A one-step delay](lem-protected-delay.md) and [an odd-core calculation](calc-odd-core.md) concern restricted transitions. They cannot establish binary stabilization in general.

## Next Steps

Apply the sharpest applicable contraction before enumerating [entrance flags](main-entrances.md). For binary transfer, identify which neutral moves can be realized at the original cost without enlarging the alphabet.
