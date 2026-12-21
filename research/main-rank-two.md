# Rank-two kernels and terminal pairs

[All topics](../main.md)

## Target

Determine exact reset time when all singular letters have rank two and at least one occurs. Here rank refers to the images of original letters, distinct from [former rank two](main-e2.md).

## Current Result

[T-RANK-TWO-LETTERS](thm-rank-two-letters.md) gives $\operatorname{rt}=2+\min_{i,j}T_{ij}\le n+1$ in synchronizing DFAs. $T_{ij}$ is the shortest permutation transport of the pair $Qd_i$ into one fibre of $d_j$. [T-RANK-TWO-PERIODS](thm-rank-two-periods.md) gives sharpness for odd $n\ge3$ in the binary strongly connected case.

## Proof Routes

- **General transport.** [Rainbow loss](lem-rainbow.md) bounds a shortest witness for an $r$-set by $n-r+1$. Apply it at $r=2$ in [T-RANK-TWO-LETTERS](thm-rank-two-letters.md).
- **One singular letter.** [Signed components](thm-signed-components.md) improve the cap to $|M|+1$ for the union of the two output orbits. With one permutation and outputs on distinct cycles, [T-RANK-TWO-PERIODS](thm-rank-two-periods.md) gives $p+q-\gcd(p,q)+1$.

## Obstructions

The connected triples in [F-THREE-COLORS](fail-three-colors.md) do not support the signed-pair inference at three colours. [A bounded orbit test](calc-rank-two-orbits.md) concerns a particular pair action and cannot classify all groups.

## Next Steps

For a higher-rank extension start from the first non-rainbow transport in [L-RAINBOW](lem-rainbow.md). Account separately for the cost to continue after that collision. Compare the required configuration with [F-THREE-COLORS](fail-three-colors.md).
