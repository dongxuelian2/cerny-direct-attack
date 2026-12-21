---
id: N-ORBIT-GAP
status: blocked
statement: "Under strongly connected cubic delay with Δ=n^o(1), the first possible value R(1+)/α=8 forces a single rank drop below two, from eight to four at r₀∈[3/2,32/19]. Excluding the remaining profiles is open."
requires: [T-DIAMETER-COEFFICIENTS, R-EARLY-RANK-DROP, R-CAPACITY-WINDOWS, T-RESIDUE-WINDOWS]
---

# Eight followed by four

[Route](main-pair-orbits.md) · Uses [T-DIAMETER-COEFFICIENTS](thm-diameter-coefficients.md), [R-EARLY-RANK-DROP](cor-early-rank-drop.md), [R-CAPACITY-WINDOWS](cor-capacity-windows.md) and [T-RESIDUE-WINDOWS](thm-residue-windows.md)

For $\Delta=n^{o(1)}$, [T-DIAMETER-COEFFICIENTS](thm-diameter-coefficients.md)
excludes six followed by three. The earlier two-output comparison
allowed equality at $r_0=3/2$. The saving comes from charging
[actual mergers](lem-residue-mergers.md) globally while keeping
[one narrow interval of residues](thm-residue-selection.md)
separate only locally.

Suppose the initial ratio is eight. A strict drop below two
follows from [R-EARLY-RANK-DROP](cor-early-rank-drop.md).
The only possible successor there is four by divisibility
and the factor of three. Its first exponent is at least $3/2$.
On the first interval [R-CAPACITY-WINDOWS](cor-capacity-windows.md)
permits at most three unavoidable outputs on a constant
subinterval. With $p=s\downarrow1$ the strengthened
[residue estimate](thm-residue-windows.md) gives
$1+(19/6)(2-r_0)\ge2$ or $r_0\le32/19$.

More specifically, put $k=8\alpha/B(s)$ on this first
interval. If $k\ge5$ at points arbitrarily close to one,
then [T-RESIDUE-WINDOWS](thm-residue-windows.md) would give
$3(2-r_0)\ge2$, impossible. Thus $k$ starts at three or
four. The bound above uses the unweighted
[three-output choice](thm-two-remaining-outputs.md) at its
first step. The [signature argument](thm-three-residues.md)
reduces the cost when the tolerance times the logarithm of
the number of exceptions is small. The remaining issue is
to control successive losses of outputs within the total
time budget.
