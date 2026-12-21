---
id: T-THIRD-CAPACITY
status: proved
statement: "On strongly connected synchronizing sequences of diameter Δ let r,I,C be as in L-FIBRE-CAPACITY. If nonempty sets of bounded size meet every image through h and (nΔ+s)log n=o(h) with s≥0, then limsup C(h)/r(s)≤1/3. Under cubic delay, 1+γ<p<q<2 and p,q+1 continuity points imply R(q+1)≤liminf I(⌊n^q⌋)/n≤limsup C(⌊n^q⌋)/n≤R(p)/3."
requires: [L-FIBRE-CAPACITY, T-SIMULTANEOUS-THINNING, L-TRIPLE-NECESSITY, T-PACKING, T-INTEGER-RATIOS]
---

# A factor of three for fractional and integer occupancy

[Route](main-rank-ratios.md) · Uses [L-FIBRE-CAPACITY](lem-fibre-capacity.md), [T-SIMULTANEOUS-THINNING](thm-simultaneous-thinning.md), [L-TRIPLE-NECESSITY](lem-triple-necessity.md), [T-PACKING](thm-packing.md) and [T-INTEGER-RATIOS](thm-integer-ratios.md)

The upper bound concerns every nonnegative row with mass at
most one in each short fibre. It uses only a bounded set that
cannot be avoided. No near-equality assumptions on masses or
ranks are required.

*Proof.* Suppose $C(h)/r(s)$ exceeds $1/3$ by a fixed positive
amount on a subsequence. Take $a$ attaining $r(s)$ and a
maximizing row $z$ for $C(h)$. The row $x=nz/C(h)$ has mass
$n$ and reads at most $M=n/C(h)$ on all singleton targets
through $h$. Now
$$
                  |Qa|M/n = r(s)/C(h)\le 3-\epsilon
$$
for fixed $\epsilon>0$. Use [T-SIMULTANEOUS-THINNING](thm-simultaneous-thinning.md)
with $k=3$ and $H=h$. It gives a single word $d$ of length
$o(h)$ on whose image every word through $h/2$ has all
fibres of size at most two. By
[L-TRIPLE-NECESSITY](lem-triple-necessity.md) every bounded
set is avoidable in $O(n+|d|)=o(h)$ letters, a contradiction.

Under cubic delay [(2)](thm-packing.md) supplies a bounded
unavoidable set through $h=\lfloor n^q\rfloor$. Use
$s=\lfloor n^p\rfloor$ and [L-FIBRE-CAPACITY](lem-fibre-capacity.md)
for the lower bound, noting that $(n-1)h\le n^{q+1}$.
This proves the profile comparison. $\square$

In particular when $R(p)=3R(q+1)$ both occupancy densities
converge to $R(q+1)$. The conclusion also holds for every
intermediate relaxation, such as the clique constraints.
If $R(p)=3\alpha$, it forces $R(q+1)=\alpha$.
