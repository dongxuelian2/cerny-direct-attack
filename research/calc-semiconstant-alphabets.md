---
id: C-SEMICONSTANT-ALPHABETS
status: computer-assisted
statement: "Among four-element sets of permutations and semiconstants on four labelled states, 300 are minimal synchronizing and 228 of these are strongly connected. Of the latter, 96 consist of orbit trees with a unit cycle satisfying the degree condition. The other 132 comprise six classes under state relabelling, of thresholds five through seven. On five states 1,520 five-element sets of transpositions and units are strongly connected and minimal synchronizing."
requires: [D-DELETION-KERNELS, L-SEMICONSTANT-SPLIT, T-SEMICONSTANT-EQUALITY]
---

# Small controls and the four-state exceptions

[Map](main-deletion.md) · Uses [D-DELETION-KERNELS](def-deletion-kernels.md),
[L-SEMICONSTANT-SPLIT](lem-semiconstant-split.md) and the construction of
[T-SEMICONSTANT-EQUALITY](thm-semiconstant-equality.md)

Run the [Python control](../scripts/direct_attack/check_semiconstant_alphabets.py)
from the repository root. It reuses the [pair and digraph searches](../scripts/direct_attack/check_deletion_kernels.py).

```text
python run.py script scripts/direct_attack/check_semiconstant_alphabets.py
```

## Extremal counts

For $n=2,3,4$ take all permutations except the identity and all
semiconstants on the labelled set. A minimal alphabet cannot contain
the identity. For $n=5$ take only transpositions and units. For each
unordered set of exactly $n$ distinct maps, run direct subset BFS
from $Q$ for a shortest reset. On success repeat after each single
deletion. Determine strong connectivity separately by reachability
on states. The tree and cycle test reads the original rows, checks
the orbit sizes and edge counts, follows a single cycle on the orbits
and verifies the local degree condition. All sets passing that test
are checked for synchronization, minimality and strong connectivity.
The converse is checked in the stated domain except for the list below.

| $n$ | sets | minimal synchronizing | also strongly connected | tree and cycle |
|---:|---:|---:|---:|---:|
| 2 | 3 | 0 | 0 | 0 |
| 3 | 364 | 6 | 6 | 6 |
| 4 | 249900 | 300 | 228 | 96 |
| 5 | 142506 | 4700 | 1520 | 1520 |

The tree and cycle counts by sorted orbit sizes are $6$ for $(3)$,
$84$ for $(4)$, $12$ for $(2,2)$, $1220$ for $(5)$ and $300$ for
$(2,3)$. The stated reset bounds are checked by the same BFS.

## Exceptions on four points

For each exceptional set compute the minimum of its sorted list of
rows over all 24 simultaneous relabellings. The rows use input
positions $0,1,2,3$ and symbols for outputs in that order. The
counts include every labelled set exactly once.

| canonical rows | threshold | count |
|---|---:|---:|
| `0023 0132 2103 2301` | 7 | 24 |
| `0023 0213 1023 3210` | 6 | 24 |
| `0023 0213 1123 3210` | 5 | 24 |
| `0023 0223 1032 2301` | 5 | 24 |
| `0023 0223 1032 3210` | 5 | 12 |
| `0023 1023 2103 2301` | 6 | 24 |

All six have a permutation moving more than two points. The
[square bound](cor-semiconstant-square.md) has an independent
analytic proof at this order.

## Two controls with no extremal assumption

* On two and three states use **all** transformations, including
  identity and arbitrary companions. For every set of zero through
  three letters, split its semiconstants. Compare shortest lengths
  to send each nonempty input set into each nonempty target by
  independent subset searches before and after splitting. The
  counts are $135$ and $161896$ comparisons, including unreachable
  pairs. The two-target idempotent in the splitting lemma is tested
  separately.
* For the nonidentity permutation and semiconstant pools on
  $2,3,4$ points use all sets of zero through three letters,
  respectively $8,470,22152$ tests. Form the conjugate arcs by
  closing the moves under the selected permutations. Compare
  disjointness of reachable terminal component sets with pair
  search and count those components against the minimum subset
  size. Repeat on all strongly connected extremizers above, including
  the five-state transposition and unit domain. These tests control
  the [kernel description](lem-semiconstant-graph.md) independently
  of the proofs.
