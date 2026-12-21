---
id: C-HALF-COVER
status: computer-assisted
statement: "The residual replacement identities on up to five positions, the two half-integral roundings through eight positions, and the cost decrease for N in {1,8,27} pass the finite checks of check_half_cover.py."
requires: []
---

# Exact checks for selection with two remaining outputs

[Route](main-pair-orbits.md) · [Source](../scripts/direct_attack/check_half_cover.py)

Run from the repository root with assertions enabled.

```sh
python3 run.py script scripts/direct_attack/check_half_cover.py
```

The counts are

```text
4840 2232 1560 residual replacements, nonempty readings, cross coincidences
19352 253344 roundings, singleton and pair inequalities
349605 79328 150458 cost bounds, first rounding needed, second rounding needed
```

* For [alignment](lem-align-tests.md) take one to five positions
  with colours $0,1,2$, using zero for absence. Sort the first
  row and take every distinct permutation as the second.
  Enumerate nonempty subsets of discrepancies as marks.
  Keep nontrivial residual replacements preserving the colour
  counts. Test maps to two slots or the complement, with
  distinct hits within each row, marks isolated and equal
  residual readings per slot and colour. Check the total
  readings and joint separation at the slots after replacement.
  The two last counts include only nonempty residual readings
  and, respectively, cases of coincidence across the two
  original rows at distinct positions.
* The [two roundings](lem-half-cover-cost.md) use the same
  row pairs through eight positions, now in half-units. Check
  the mass and unit count changes directly, as well as the
  cover of every singleton and pair covered by both inputs.
* For $N=1,8,27$ integrate the stated slope on the retained
  intervals using rational arithmetic, at every integer from
  zero to $3N$. Enumerate $0\le K\le\lfloor3N/2\rfloor$,
  $J=3N-2K$ and all nonzero discrepancy triples $a,b,c$
  with $a+b$ even and at most $2K$, $b+c$ even and at most
  $2J$. These necessary conditions include triples for all
  smaller half-entry counts. Test the gain against
  $(a+b+c)/(2000N^{2/3})$. Both roundings are needed at
  some points of this larger domain.

These checks concern the indicated finite identities.
[Selection itself](thm-two-remaining-outputs.md) uses the
word dynamics and a separate length argument.
