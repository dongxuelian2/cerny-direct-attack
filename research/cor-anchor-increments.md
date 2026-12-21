---
id: R-ANCHOR-INCREMENTS
status: proved
statement: "For 2≤r≤n−3, B_{r+1}(n)−B_r(n)=⌊log₂r⌋. For fixed k≥2 the distance B_{n−k}(n) grows as n log₂ n, while B_{n−1}(n)=(n−1)²."
requires: [T-ANCHOR-DISTANCE]
---

# Information increments, boundary regimes, and anchor placement

[Route](main-anchors.md) · Uses [T-ANCHOR-DISTANCE](thm-anchor-distance.md)

<a id="anchors-layout-and-information-theorems"></a>
<a id="anchors-layout-and-information-theorems--information-increments-boundary-regimes-and-anchor-placement"></a>

Status: **PROVED** paper corollaries and new layout theorems. No formal status.

<a id="anchors-layout-and-information-theorems--exact-marginal-information-gain-and-boundary-formulas"></a>
## Exact marginal information gain and boundary formulas

The all-parameter theorem implies, for 2<=r<=n-3,

    B_(r+1)(n)-B_r(n)=floor(log2 r).

Indeed E(r+1)-E(r)=floor(log2 r)+2, by its dyadic closed form. Thus the
marginal value of a contiguous extra anchor is logarithmic, constant on
each dyadic block. The exceptional first increments are B1-B0=0 and
B2-B1=2n-4 (n>=3).

For 2^(h-1)<r<=2^h, h>=1, n>=r+2,

    B_r(n)=3n+(h-1)r-2^h-3.

For every fixed k>=2 and n>=k+2,

    B_(n-k)(n)=n+2k-3+E(n-k)
              =(h+2)n-(h-1)k-2^h-3,
    h=ceil(log2(n-k)).

In particular B_(n-2)(n)=n+1+E(n-2) for all n>=4. All these growing-r
boundaries have order n log n. At r=n-1 the feature is injective, restoring
the classical Cerny threshold (n-1)^2. The last information increment is

    B_(n-1)(n)-B_(n-2)(n)=n^2-3n-E(n-2),  n>=4,

and has order n^2. The quadratic value uses the classical threshold
theorem, not a new proof of the Cerny conjecture. The new formula measures
information-restricted abstract distances.

More precisely, with x=r/2^h in (1/2,1],

    E(r)=r log2 r + r*(1-1/x-log2 x).

The parenthesized term is nonnegative and at most
1-1/log_e 2-log2(log_e 2), attained at x=log_e 2. Thus the main theorem
also describes the bounded dyadic oscillation in the linear error term.
