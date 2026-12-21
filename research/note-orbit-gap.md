---
id: N-ORBIT-GAP
status: blocked
statement: "With Δ=n^o(1), first plateau endpoint q₀ and Theorem XLIX exponent ξ, the comparison gives only 2−q₀≥ξ/2. A strict contradiction, including the equality case with the initial ratio four, is missing."
requires: [R-QUADRATIC-EXCEPTIONS, T-INTEGER-RATIOS, T-FOURTH-HIT, R-EARLY-RANK-DROP]
---

# Comparing the exceptional-set exponents

[Route](main-pair-orbits.md) · Uses [R-QUADRATIC-EXCEPTIONS](cor-quadratic-exceptions.md), [T-INTEGER-RATIOS](thm-integer-ratios.md), [T-FOURTH-HIT](thm-fourth-hit.md), [R-EARLY-RANK-DROP](cor-early-rank-drop.md)

Take a sequence with $\Delta=n^{o(1)}$. Write $q_0$ for
the right endpoint of the first interval of constancy after
one and choose $\xi$ from [Theorem XLIX](thm-polynomial-relation.md). For $p$ near one
inside that interval, [(AE2)](thm-integer-ratios.md) gives an upper exponent for
the number of exceptional inputs tending to $2-q_0$.
With [(AG13)](cor-quadratic-exceptions.md) this requires $2-q_0\ge\xi/2$. The first
possible value $R(1+)/\alpha=4$ would force a later ratio
two below exponent two, hence $q_0\ge3/2$ by [(AF4)](thm-fourth-hit.md).
The equality case of the budget requires separate work.

Try to spread the unused row at several points in one
application of [(AG2)](thm-pair-fans.md). Its proof adds one available neighbour
at cost $2n+|v|$. Reusing previously separated points could
lower the factor $h^2$ in [(AG13)](cor-quadratic-exceptions.md). The other route is to
lower $|v|$ in [(AA13)](cor-quadratic-protection.md), or to get a smaller exceptional set
than the total variation estimate in [(AD1)](lem-stable-coupling.md). In each case
check independence after every shared suffix. A favourable
choice of word for one companion may move all the others.
