# Cover bounds at high codimension

[All topics](../main.md) · [Node index](index-cover.md)

## Target

At codimension $m$ with $n\ge2m$, bound $c(S)$ from a lower bound on the minimum vertex cover of [the short-pair layer](def-short-pairs.md) $P_h$.

## Current Result

In a synchronizing DFA, $h\ge1$ and $\tau(P_h)\ge m$ imply $c(S)\le h+2m-3$ for $m\ge13$ by [T-LARGE-COVER](thm-large-cover.md). For every fixed integer $a\ge1$, [T-UNBOUNDED-DEFICIT](thm-unbounded-deficit.md) gives $h+2m-a-1$ beyond an explicit threshold $M(a)$. Neither result needs a reachable $S$. For strongly connected synchronizing DFAs, [T-FIVE-COVER](thm-five-cover.md) gives $h+7$ at $m=5$ by a finite exclusion.

## Proof Routes

- **Base inequality.** [Critical cycles](lem-critical-cycle.md) and [cycle preservation](lem-cycle-preservation.md) give [the uniform bound](thm-uniform-cover.md) $h+2m-2$ in the strongly connected case.
- **Explicit threshold.** [Separate reset rows](lem-reset-separation.md) and [bound preserved rank](lem-preserved-rank.md). [Four near-extremal core types](thm-near-rank.md) reduce via [cycle exclusions](thm-subdivision-reduction.md) and [odd subdivisions](lem-subdivision-rank.md) to [T-LARGE-COVER](thm-large-cover.md).
- **Asymptotic improvement.** [Corank constraints](thm-saturated-defect.md) and [escape from common images](lem-common-escape.md) combine with the finite-basis argument in [T-UNBOUNDED-DEFICIT](thm-unbounded-deficit.md).
- **Special shape.** A single [odd cycle with isolates](main-odd-cycles.md) admits the sharper $h+m+1$ for $m\ge4$.

## Obstructions

At cover $m-1$, [static rank](fail-static-rank.md) can be too large. Even in Černý automata, [safe-family rank](fail-safe-rank.md) can reach $n-2m+1$ and [one protected column](fail-single-column.md) can remain regular until $n-1$ while $\operatorname{ac}=3$.

## Next Steps

Reduce the threshold for fixed $a$ or couple actual orbit rows at two depths when the cover falls short. The unbounded improvement alone gives neither a matching example nor [the linear formula](goal-linear.md).
