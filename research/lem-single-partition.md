---
id: L-SINGLE-PARTITION
status: proved
statement: "Under cubic delay, for each prescribed n≤H_n=o(n²) a single realized partition satisfies (4) with simultaneous mass control throughout that window."
requires: [T-WEIGHTED-PACKING]
---

# Simultaneous control on a prescribed shorter window

[Route](main-inverse.md) · Uses [T-WEIGHTED-PACKING](thm-weighted-packing.md)

The expectation in (7) concerns one test at a time. The following
variant gives a **single realized partition** satisfying (4) together
with mass control on any prescribed $n\le H_n=o(n^2)$.

Keep $b=1$, $s=B$ and the price of Theorem 2, and multiply $\Phi$
in (8) by $\theta=\sqrt{H_n}/n$. The same length, rank and suffix
bounds hold. Every active word now satisfies, simultaneously for
all words,
$$
 D_{\mathcal F}(w)\le\lambda |w|+\theta n
$$
for the entire partition, by direct comparison with $wu$ and
$0\le\Phi\le n$. In (10) replace $\lambda$ by $\lambda/\theta$,
since the curvature term in (9) gains the factor $\theta$.
Taking $\gamma=\theta^{1/4}/\sqrt{H_n}$ leaves at most
$O_\delta(n\sqrt{\theta})=o(n)$ failures in expectation.
Choose one active word attaining this bound and select a positive
density of one common bounded size as before. Its fibres satisfy
(4) and
$$
 \max_{F,\ |w|\le H_n}|xw(F)-x(F)|\le\theta^{1/4}=o(1).
$$
The family and row may depend on the chosen window. This construction
links the two time scales without exchanging an average over partitions
with a maximum over words.
