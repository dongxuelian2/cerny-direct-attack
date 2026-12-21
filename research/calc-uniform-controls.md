---
id: C-UNIFORM-CONTROLS
status: computer-assisted
statement: "The one-to-three-letter fibre controls on 120 machines exercise 8,595 inputs, 6,387 positive gains and 182 maximal multiple fibres."
requires: [L-FIBRE-BUDGET, T-CRITICAL-RANK]
---

# Independent controls for the uniform arguments

[Route](main-budgets.md) · Uses [L-FIBRE-BUDGET](lem-fibre-budget.md), [T-CRITICAL-RANK](thm-critical-rank.md)

<a id="problem4-uniform-controls"></a>

These checks exercise the structural statements above. The proofs
use no parameter cutoff. Commands are in the
[execution notes](../docs/RUNNING.md#uniform-compression-arguments).

* [Simultaneous restoration](../scripts/problem4/check_fibre_budget.py)
  checks (FB1), (FB2) and (FB7) using one to three letters on
  120 machines, with 8,595 input tests including half-integral
  mixtures, 6,387 positive gains and 182 maximal multiple fibres
  counted across the word tests. The second check generates both
  path orientations before applying the distance constraints on
  cycles of orders 11, 13, 15 and 17. For each order four surviving
  families reach the cycle with the wrong penultimate layer and
  two fail to reach the cycle by the deadline. It uses one
  representative isolate and tests the local path argument.
* [Restoration](../scripts/problem4/check_refill_recursion.py) compares
  (RF5) with ordinary pair BFS on 431 strongly connected synchronizing
  inputs from 840 seeded draws. The restored recursion uses 238
  smaller-defect leaves and discards 4313 dependent candidates.
  The empty-reservoir control gives the same distances. Eight
  two-block instances also check the first gain and the compression
  cost after that gain.
* [Shortest cuts](../scripts/problem4/check_shortest_cuts.py) checks
  400 seeded inputs and four two-block instances. The marked
  cuts use binary rank, the exterior cuts use labels modulo 101
  and rank over that field. The determinant proof works there too
  because the labels are distinct. There are 19 first gains before
  compression and 76 inputs with a multidimensional new-pair cut
  among the 400.
* [Fractional occupancy](../scripts/problem4/check_fractional_occupancy.py)
  enumerates vertices with exact rational elimination. It checks
  the two monotonicities and the mass comparisons on 175 machines
  (171 seeded and four cyclic controls), including 161 equalities
  and 598 strict comparisons at safe cuts. The rank checks use
  all 1024 labeled five-vertex graphs, the seven-cycle and its
  complement. Of 14 nonintegral optima, 12 attain (RG2).
  A separate loop checks the alternating-segment restriction for
  symmetric hole sets on odd orders five through fifteen, retaining
  50 weight patterns.
* [Matching overlap](../scripts/problem4/check_matching_overlap.py)
  verifies (MA1) directly on 1122 full-dimensional family and
  activation choices. These include the full three-bit domain
  and seeded higher-dimensional controls. Fifty controls reconstruct
  the two possible final shifts in (MA3). A prospective extremal
  construction uses one outside singleton, a split shift and a
  return letter. The 25 tests, one per odd $k=3,5,\ldots,51$,
  give $c(S)=2k+4$ and a second appearance by $2k+2$.
* [Rotation](../scripts/problem4/check_rotation_entry.py) directly
  applies 962 boundary words, checks 4200 endpoint tests and 1224
  visit tests, and uses pair BFS on 13 sharp two-block examples.
