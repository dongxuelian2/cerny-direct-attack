---
id: L-SEVEN-CLOSURE
status: proved
statement: "At k=3 the remaining noncontiguous maximal-exit domain {M₀,M₁,M₂,M₃,M₅} is impossible."
requires: [L-ZIGZAG-ORDER, L-CYCLE-INTERIOR]
---

# The remaining seven-cycle case

[Route](main-odd-cycles.md) · Uses [L-ZIGZAG-ORDER](lem-zigzag-order.md), [L-CYCLE-INTERIOR](lem-cycle-interior.md)

<a id="problem4-odd-cycle-c7-paper-closure"></a>

**Analytic proof, k=3.** The continuous domain has been ruled out by two arguments based on distance relationships. The only remaining non-continuous domain can be expressed as D={M_0,M_1,M_2,M_3,M_5}, along with external behaviors M_4 and M_6.
All the singular kernels given in (OC-P3) are

$$
 K=\{E_0,E_1\},\quad\{E_1,E_2\},\quad
 \{E_0,E_1,E_2\}. \tag{OC-7a}
$$

Therefore, all strange letters map M_1 and M_2 to the same row. When the permutation of the dihedral row acts to output at most one D, there are only six possible cases; the numbers in the table are all congruent to 7 modulo 7:

| row action | Input row number for sending out D |
|---|---|
| i | none |
| i+2 | 2 |
| i−2 | 1 |
| 1−i | 2 |
| 3−i | none |
| 5−i | 1 |

This list is directly derived from the two empty positions {4,6} in D: rotation must cause these two empty positions to overlap with the original pair by at least one point, and the same principle applies to reflection; by substituting the seven translation amounts, the listed transformations can be obtained.
If the distance between two rows is neither M_1 nor M_2, then the only available permutations are the identity permutation and 3−i; the latter permutation swaps M_1 and M_2. The argument from the previous section regarding their common successors would force the distances between these two rows to be equal, leading to a contradiction.
Reflect 3−i, preserve D, and swap these two rows; thus, it is possible to renumber them so that d(M_1)=2 comes into place.
A strange letter cannot send M_1 to D, because it would also send M_2; therefore, each strange letter maps the entire set D into D.

Each E_i belongs to P_h, and its peripheral edge is not a one-step kernel; therefore, h≥2. The forced output edge of a singular letter cannot simultaneously be its own kernel edge, otherwise its merging distance would be both h and one.
By applying path classification to (OC-7a) item by item, a complete analytic proof of exclusion can be obtained.

If K={E_0,E_1}, then the input projection path is {M_0,M_1,M_2}—M_3—M_5. The three rows of the image must be three consecutive rows within D; only {M_0,M_1,M_2} or {M_1,M_2,M_3} can be in either order. The forcibly output edge is the difference between the image of M_5 and the middle row. Among these four cases, the only one where the kernel edge is not forcibly required is

$$
 (f(M_0),f(M_1),f(M_2),f(M_3),f(M_5))
 =(M_1,M_1,M_1,M_2,M_3).
$$

This results in the exit distances for all three different input rows being at most three, whereas within D, there are only two rows with exit distances of two and three respectively, thus creating a contradiction.

If K={E_1,E_2}, the input projection path is M_5—M_0—{M_1,M_2,M_3}.
Among the two identical output intervals and the two directions, the only one that does not enforce its own kernel edges is

$$
 (f(M_0),f(M_1),f(M_2),f(M_3),f(M_5))
 =(M_1,M_2,M_2,M_2,M_0). \tag{OC-7b}
$$

If K contains three edges, then the entire sequence {M_0, … ,M_3} projects into a single row, while M_5 forms another row.
In D, the difference between adjacent rows can only be E_0, E_1, or E_2; all of these values represent the edge of its own nucleus. Therefore, no valid output is allowed.

The synchronizing alphabet must contain strange letters; therefore, (OC-7b) must exist, and all strange letters must have this same row function. It determines d(M_0)≤3, and thus d(M_0)=3.
The permutation 3−i in the table results in d(M_2)≤3, and i−2 results in d(M_3)≤3, both of which violate the requirement of distinct distances; similarly, the actions that result in M_2 for the other two cases are also not allowed. Only the identity permutation and 5−i remain.
However, both of these permutations, as well as (OC-7b), maintain the row family {M_2,M_3}, preventing it from exiting F, which contradicts the concept of synchronization. With this, all non-continuous domains involving these seven cycles have been excluded analytically.
