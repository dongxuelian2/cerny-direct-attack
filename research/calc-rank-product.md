---
id: C-RANK-PRODUCT
status: computer-assisted
statement: "The rank product holds for the 5741894 specified parameter choices across all 10636 strongly connected unordered binary DFAs on two to four labelled states with letters allowed to coincide. The two scalar bounds in the finite iteration hold on the specified rational grids."
requires: []
---

# Exact controls for the product and the scalar iterations

[Route](main-rank-ratios.md) · [Source](../scripts/direct_attack/check_rank_product.py)

Run at the repository root with assertions enabled.

```sh
python3 run.py script scripts/direct_attack/check_rank_product.py
```

The expected output is

```text
10636 9447 49 5741894 2649 2649 strongly connected, synchronizing, profiles, products, gains, flat gains
8385 7994 16641 growth tests, positive cases, squaring tests
```

Enumerate every unordered pair with repetition of maps on
each labelled ground set of size two through four. Retain
the strongly connected cases. Breadth-first search on
subsets gives the minimum ranks up to their first attainment
of the overall minimum at time $l$. Group only identical
triples of state count, diameter and full rank sequence.
The [product comparison](lem-rank-product.md) is tested
with $0\le s,t,h\le l$ and $1\le T\le n+1$, clearing
denominators. Counts use the multiplicities of the profiles.
The last two counts record upper bounds strictly below
$\min(r(s),r(t))$, first in all cases and then with zero
reference loss and reference rank above one. Thus all strict
gains in this small sample have a flat reference.

For the [first iteration](thm-finite-rank-loss.md) normalize
$U=1$ and take $d,F$ nonnegative multiples of $1/8192$ with
$d+F\le1/64$. Test the smallest nonnegative $e$ on this mesh
satisfying $F\le e+(d+F+e)^2$. The new value of $W$ increases
with $e$. Record separately the cases with positive $W$.
For the second iteration check the derivative bound on
all ordered pairs of multiples of $1/1024$ in $[0,1/8]$.

The controls check finite rank profiles and two local
inequalities. The analytic proofs handle arbitrary automata
and lengths.
