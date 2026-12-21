---
id: L-CYCLE-COLUMNS
status: proved
statement: "For k≥2, an odd-cycle equality letter of corank c≥1 with kernel pairs on the cycle has a matching of c≤k kernel edges and at most c−1 isolates entering the core."
requires: [L-CYCLE-CROSSING]
---

# Generating all columns of equality letters on odd cycles

[Route](main-odd-cycles.md) · Uses [L-CYCLE-CROSSING](lem-cycle-crossing.md)

<a id="problem4-odd-cycle-column-generation"></a>

**Paper-based reduction for any k≥2.** Let the verification of N=2k+1 and f belong to C_N, and let f maintain at least k+2 members of F. In the case of permutation, all isolated vertices are preserved; after removing these independent inputs / and their corresponding output coordinates, what remains is a permutation on the kernel. In the singular case, exactly k+2 members are preserved, and their set is denoted as U, with a corank of c. The kernel consists of a cycle edge matching of size c≤k, and the omitted output represents the continuous segments Z formed by the separated points of (OC-E2).
The number of isolated vertices in the tight core t≤c−1. The following construction completely generates its single-letter signature, without the need to enumerate any transition tables.

Each edge of the cycle {x,y} corresponds exactly to two independent sets of maximum size, and the difference in their respective characteristics is e_x−e_y.
These row pairs form another cycle of type N on the N members of F, which is hereinafter referred to as the row-adjacent cycle.
Since all rows in F are linearly independent, this expression represents the difference vector uniquely in the basis of F.
The equality hold condition ensures that the entire null space of the row corresponding to f is contained within span U; therefore, the endpoints of the adjacent cycles corresponding to each kernel edge must belong to U.

Fix a kernel match that satisfies this condition for U. Project each row of U according to the kernel blocks: for each block, record whether its coordinates are selected by the independent set; any row with all zero coordinates remains unchanged. The coordinates of isolated vertices can be recovered by dividing the sum of the coordinates of the kernel blocks by k; removing them does not change the row rank. The c rows that form a kernel match have adjacent cycle edges, which together constitute a forest. Merge the k+2 selected rows into ell=k+2−c groups; rows within the same group have the same projected coordinates, while rows from different groups cannot have the same projected coordinates, since the rank of the projected images is exactly k+2−c. As a result, ell distinct projected rows are obtained.

Given (OC-E2), the output family must consist of ell maximal independent sets V that all avoid Z.
In the row-adjacent cycle, V is one of ell consecutive members. When arranged in this order, the non-zero vertex sequence consists of two parts: c−1 columns all containing the same value, and 2(ell−1) columns containing distinct non-constant values.
The latter consists, in order, of all non-empty proper prefixes on the ell row and their complements. The remaining c columns are all zero, which is precisely Z.
This can also be directly observed from the sliding window approach, where one vertex is removed and one vertex is added from the adjacent maximum set at each time step.

Exhaustive search for all bijections from ell groups to V. Given a bijection, each non-constant input kernel block column must match a unique output column with the same pattern; therefore, the output is completely determined. If there are duplicate non-constant input columns, or if no output column can be matched to an input column, such a bijection is not possible. The number of input kernel blocks that are all equal must be exactly c−1; in addition, t isolated vertices that are all equal are required to match the c−1+t output elements that are all equal.
All that remains is to enumerate the bijections between these constant-value columns and ensure that all t isolated vertices are mapped into the kernel.

These conditions are not only necessary but also sufficient. The constructed kernel blocks produce distinct outputs; the kernel exactly matches the specified pattern, the omitted outputs are precisely Z, and each U row is mapped to the corresponding V row. As a result, all k+2 members of U are preserved; the sharp example ensures that no additional member is retained. Each actual singular letter has a unique kernel, U, Z, a bijection mapping to V, and a constant value assignment for the columns, so there are no omissions, and different choices of the same letter are not considered as multiple necessary domains. The implementation proceeds by first fixing Z={0,2, … ,2(c−1)} and then rotating all kernel outputs to cover the N different Z; this preserves the relative relationships between all output labels.

The permutation part is processed through a separate complete recursion process. For each input x assigned to an output y, those input / that satisfy the condition x∈T if and only if y∈T' at the already assigned coordinates are retained, and the candidate pairs with the largest output set are identified. If the number of input members that can still be retained is less than k+2, then the entire process is considered invalid; otherwise, the exhaustive search continues for all remaining unused outputs.
On a complete assignment the condition tests preservation of the family size exactly. It prunes only branches with no possible completion and does not require the permutation to be a cycle automorphism.

**Independent reduction of isolated vertex input and output labels.** Furthermore, it is possible to independently rename t auxiliary isolated vertex inputs and t auxiliary isolated vertex outputs. All F members include all these inputs, so the subset signature remains unchanged; the core edge inputs and core outputs also remain unchanged; the non-cycle edge inputs containing isolated vertices are only rearranged, and thus the target edge set of h remains unchanged. Therefore, in the standardized Z coordinates, the core outputs of the isolated vertex inputs can be arranged in order of size, and the labels of the auxiliary isolated vertex outputs can be arranged in the order of the core constant kernel blocks.
Implementing `--canonical-isolates` ensures coverage of all signatures, but it does not imply that every labeled transition array is retained.
This is still merely single-step label reduction, and iterative projection transformations are not allowed.

**Completeness verification.** In C9, the column generator that disables isolated vertex reduction retains exactly the same 84906 transition arrays as the previous complete transition generator did. In C11, first enumerate all 11! core permutations and use the column method to generate exceptional letters, resulting in 2408648 retained arrays and 16478 signatures.
After adopting partial permutation recursion and isolated vertex reduction, all signatures become identical for each individual case. The reduced C11 has 459338 transition representatives, and permutation recursion accesses 103114 nodes; C13 consists of 5805514 representatives, 52078 signatures, and 1367132 permutation recursion nodes. These counts are necessary for proving the properties of the domain / label quotient, and they do not represent an exhaustive enumeration of all automata with any number of states.
