---
id: R-THIRD-HIT
status: proved
statement: "Under strongly connected cubic delay and Δ=n^o(1), R(1+)≥3α. For sufficiently small fixed ξ>0, each target satisfying (AE10) meets all images through n^(1+ξ) at least twice, and all but o(n) Proposition I targets meet a minimum image there at least three times."
requires: [T-SELECTOR-WIDTH, T-FEWER-HITS, T-INTEGER-CAPACITY]
---

# Three representatives in the first interval for small diameter

[Route](main-rank-ratios.md) · Uses [T-SELECTOR-WIDTH](thm-selector-width.md), [T-FEWER-HITS](thm-fewer-hits.md), [T-INTEGER-CAPACITY](thm-integer-capacity.md)

<a id="global-third-representative"></a>

**Corollary LXII.** Suppose $\Delta=n^{o(1)}$. On the first
open interval of constancy just to the right of $1$,
$$
                            R(1+)\ge3\alpha .                       \tag{AE11}
$$
In fact for all sufficiently small fixed $\xi>0$, every target
satisfying [(AE10)](thm-selector-width.md) meets every image of length at most $n^{1+\xi}$
in at least two points. On an image attaining $r(n^{1+\xi})$,
all but $o(n)$ of the targets from [Proposition I](prop-inverse-mass.md) meet it in at
least three points.

*Proof.* The first interval exists by [(AE1)](thm-integer-ratios.md) and monotonicity.
Fix $p,q$ in it with $p<2$, and fix $0<\eta<\beta$ in [(AE9)](thm-selector-width.md).
Take $0<\xi<\eta$ with $1+\xi$ in the interval. Apply [(AE10)](thm-selector-width.md)
and [Theorem LXI](thm-selector-width.md) for the first assertion about the targets.
For the minimum image $X=Qa$ at $n^{1+\xi}$, [(AD1)](lem-stable-coupling.md) with
$T=\lceil 6n\log(2n)\rceil$ has right hand side $o(n)$
by continuity of the rank density. Apply [(AD2)](thm-integer-capacity.md) to get
$|X|x(F)/n=|X\cap F|+o(1)$ except on $o(n)$ targets.
If this count is two, [(AD11)](thm-fewer-hits.md) holds with $T=\lceil Cn\rceil$
for a sufficiently large fixed $C$. By [Theorem LVIII](thm-fewer-hits.md) some
word of length $O(n^{1+\xi}\log(2n))\le n^{1+\eta}$ hits $F$
in fewer than two points. This contradicts [(AE10)](thm-selector-width.md) or
[Theorem LXI](thm-selector-width.md). Now sum the counts over the disjoint family
and let the tolerance in [Proposition I](prop-inverse-mass.md) decrease. $\square$
