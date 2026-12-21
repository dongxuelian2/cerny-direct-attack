---
id: N-UNIFORM-PARTITIONS
status: blocked
statement: "Applying the partition discrepancy estimate (AE4) to a word chosen separately for each target is unresolved. For general linear diameter the current coupling does not reach below exponent two."
requires: [T-INTEGER-RATIOS, L-STABLE-COUPLING, T-JOINT-DIMENSION]
---

# A uniform estimate for arbitrary diameter

[Route](main-rank-ratios.md) · Uses [T-INTEGER-RATIOS](thm-integer-ratios.md), [L-STABLE-COUPLING](lem-stable-coupling.md), [T-JOINT-DIMENSION](thm-joint-dimension.md)

Focus on [(AE6)](lem-equal-fibre-mass.md)–[(AE8)](thm-integer-ratios.md). They work with arbitrary alphabet and
diameter on the open interval $(2,3)$. The main loss is the
factor $n$ in the determinant design when switching from a
fixed prefix to a prefix chosen for each individual target.
Try a comparison using one relation across many targets or
one targeted low-dimensional space of differences. The rank
estimate for [(J3)](thm-joint-dimension.md) is useful if several prefixes share a
suffix. Keep the dependence of the optimizing partition on
the input row, and ensure that every word inside the average
in [(AE4)](lem-equal-fibre-mass.md) is chosen independently of that partition.

A second approach is to improve [(AD1)](lem-stable-coupling.md). The current comparison
uses $O(n\log n)$ separate routes, hence reaches powers only
above $1+\gamma$. A law comparing an arbitrary row with a
uniform image row in subquadratic time would move the integer
constraints into the window of [Proposition I](prop-inverse-mass.md). A precise test
case is linear diameter with a sparse set of states through
which all long directed paths must pass.
