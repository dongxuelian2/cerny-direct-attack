---
id: L-CELL-CAPACITY
status: proved
statement: "For a prescribed preimage pattern admitting P₃-clique kernel blocks, a corank ≤2 letter exists iff every input membership cell X admits a P₃-clique partition into at most its output capacity b and Σ_X max(0,|X|−b)≤2."
requires: [L-INITIAL-FLAGS]
---

# A cell-capacity test for realizing preimage patterns

[Route](main-entrances.md) · Uses [L-INITIAL-FLAGS](lem-initial-flags.md)

Specify the preimage of each protected single point as well as B,C,D.
The preimage of the protected output can only be a protected single point, B, or C; the preimage of B,C comes from the count set of the second layer, while the preimage of D comes from the count set of the third layer. In practice, if the short preimage is not a single point, it must also be a clique of P3.
Divide the input according to the membership relationships of these pre-images, and divide the output according to the membership relationships of the protected single point and B,C,D.
A letter must map each input cell to an output cell that belongs to the same member relationship.

Suppose the input set of a grid is X, and the size of the output grid is b. Let κ(X) denote the minimum number of partitions required to divide X into P3 groups (where points that do not belong to any group form their own separate group, i.e., P3 ). Such letters with a rank of at least N−2 exist if and only if

$$
\kappa(X)\le b\quad\text{ in every cell },\qquad\sum_{\text{ cells }}\max(0,|X|-b)\le2.
$$

The necessity arises from the requirement that each kernel block must be a clique of P3, and the total corank must be at most two.
For sufficiency, start by gradually splitting each minimum clique in each grid until there are min(|X|,b) blocks, and then inject them one-to-one into the corresponding output grid. Since the outputs of different grids do not intersect, the total corank obtained will exactly be the sum of the values mentioned above.
For any input point, every point in the output grid can become its image; this can be achieved by rearranging the output labels of that grid.
Therefore, the single-cell arrows obtained by the program are accurate under these limited conditions.

This is a finite condition criterion for single letters.**Does not include the complete short-pair distance or multi-letter composite conditions**.
Take the arrows for all passed preimage patterns and combine them with the supply symbols; this serves only as a relaxation of the larger letter pool.
B and C must each be supplied by some protected output. D must be supplied by the image of B or C. E must be supplied by the image of D. In addition, J=2 requires the simultaneous use of the same letter along with B,C.
The letter graph of this global pool must be strongly connected. The failure of any one condition can rule out the initial flag; however, even if all conditions are met, it is still not possible to confirm the existence of a genuine automaton.

## Distance of the first three layers in the common letter pool

After the capacity check, it is still necessary to ensure that all letters use the same set of P1, P2, P3 distances.
For a given pre-image pattern, enumerate all kernel partitions with a corank at most two: non-isolated kernel blocks can only consist of the set P3, while the remaining points each form their own separate block. Each kernel block must be located within an input member cell and must map one-to-one onto the corresponding output cell.
Assign a preimage kernel block to each output in the support of P3, allowing outputs to be missing. For the remaining outputs require only enough capacity in each cell for the remaining kernel blocks. This projects all complete letters exactly for one step without choosing an arbitrary permutation on the anonymous part.

For each core edge a projection records a merger, its target core edge, or exit from the core edge set. It also records the following restriction.
If a pair outside of P3 is mapped to the kernel edge e, then the merging distance of e must be three; otherwise, this external pair would merge within three steps. $\tau(P_3\cup f^{-1}P_3)\le3$ is also required because this edge is also included in P4⊆P6.
The same projection retains the union of all possible state arrows, as well as the supply flag of B,C,D,E.

Enumerate $\ell:P_3\to\{1,2,3\}$, requiring that the cluster edge distance of B,C be one, the cluster edge distance of D be at most two, and that the conditions of |P1|≤4, |P2|≤5, and P1⊊P2⊊P3 be satisfied.
For each distance vector, only those letter projections that will not result in a shorter distance are retained.
Each edge must also provide an opportunity for merging or reducing the distance; the independent reverse short-pair graph BFS has the same shortest distance as ℓ. All entrance relationships and the property of being strongly connected must also hold within this same set of letters.
Any finite alphabet is allowed here; there is no restriction that only two letters must be selected.

**A projection cannot be used as a complete letter in an iterative process.** This check retains the combination of single-letter functions and arrows, and the anonymous output identity has not yet been determined; powers and compound words must be verified separately.
