---
id: R-TWO-HITS
status: proved
statement: "Under Proposition I with Δ=o(n/log(2n)), every X=Qa with |a|=o(n²/log(2n)) satisfies min_F |X|x(F)/n≥2−o(1), and the minimum limiting rank density at this scale is ≥2α."
requires: [T-COMMON-PREFIX, T-INTEGER-CAPACITY]
---

# An obstruction for a single unavoidable output

[Route](main-selectors.md) · Uses [T-COMMON-PREFIX](thm-common-prefix.md), [T-INTEGER-CAPACITY](thm-integer-capacity.md)

<a id="global-two-hits"></a>

**Corollary LVII.** Under [Proposition I](prop-inverse-mass.md) suppose
$\Delta=o(n/\log(2n))$. For every $X=Qa$ with
$|a|=o(n^2/\log(2n))$,
$$
          \min_{F\in\mathcal F}\frac{|X|\,x(F)}{n}\ge 2-o(1).       \tag{AD8}
$$
Write $m_0$ for the minimum limiting rank density at this
length scale, on an extracted subsequence. Then
$m_0\ge2\alpha$. Moreover in [Theorem LIV](thm-integer-capacity.md) with this shorter
scale in place of $o(n^2)$ for choosing $A$ and approximating
the uniform row, one has $k_F\ge2$ for every retained target.

*Proof.* If (AD8) fails by a fixed positive amount, choose
$T=\lceil Cn\rceil$ with $C$ a sufficiently large fixed
constant. Use $l=|a|+T\Delta$ and $b=\lceil C'\log(2n)\rceil$.
The cost $n+bl+|a|$ is $o(n^2)$, so $M=x(F)+o(1)$ in
[(AD6)](thm-common-prefix.md). Its right side is at most $1+\theta$ with a fixed
$\theta<1$, uniformly for each fixed $C'$. The antichain
follows from [Proposition I](prop-inverse-mass.md). Taking $C'$ sufficiently large
contradicts [(AD5)](thm-common-prefix.md). Summing (AD8) over the disjoint family
and using $\sum_F x(F)\le n$ gives $m_0\ge2\alpha$ by
letting the tolerance in [Proposition I](prop-inverse-mass.md) tend to zero.
For the last assertion take $T/n\to\infty$ sufficiently slowly
in [(AD1)](lem-stable-coupling.md), with $T\Delta=o(n^2/\log(2n))$. Then [(AD2)](thm-integer-capacity.md) and
(AD8) give the claim. $\square$
