---
id: L-CYCLE-PATH
status: proved
statement: "Order maximum odd-cycle rows M_i by rotation by two on N=2k+1 vertices. For k≥2, |M_i△M_j|/2=min(|i−j|,N−|i−j|)."
requires: [L-CYCLE-PRESERVATION]
---

# Classifying equality letters by paths on the line

[Route](main-odd-cycles.md) · Uses [L-CYCLE-PRESERVATION](lem-cycle-preservation.md)

<a id="problem4-odd-cycle-path-classification"></a>

**Theorem stated on paper: For any k≥2.** Continue with N=2k+1. Form F by adjoining the same set J of isolates to every maximum independent k-set of C_N. Label the rows M_0,…,M_(N−1) in order of rotation by two core vertices at a time, with indices modulo N. Then

$$
 |M_i\mathbin\triangle M_j|/2=\min(|i-j|,N-|i-j|).
 \tag{OC-P1}
$$

This represents the ordinary graph distance of row-adjacent cycles: when the kernel vertices are also arranged with a step size of two, the kernel portion forms a cyclic interval of length k, and the symmetric difference between these two intervals directly yields (OC-P1).

**Permutation part.** For any state permutation f, as long as at least two members of F are mapped back into F, the row action it performs on all the members that are preserved will uniquely extend into a dihedral action i↦εi+b (or ε∈{−1,1} ) on the row-adjacent cycles. It is not required that f itself be an isomorphism of the core cycle.
Proof: State permutation preserves the magnitude of the symmetric difference; therefore, it represents a partial isometric mapping between the preserved rows.
First, use two different rows and their images to determine a unique cycle rotation or reflection. For any two different vertices on an odd-cycle, they can be distinguished from other vertices by their distances: if one of the distances is zero, and x≠y is equidistant from zero, then y=−x is the other vertex.
If a≠0 and y=2a−x are equidistant, then 2a=0 must also be equidistant from N. This contradicts the fact that N is an odd number.
Therefore, all other rows that are preserved must also obey the same dihedral transformation, thus proving their uniqueness.
This characterization only**row action**; Even among the core vertices in these rows that have the same member columns, f may still be rearranged.

**A complete description of the singular part in terms of its vertex cover number and kernel.** Let f be singular with all kernel pairs on core cycle edges and suppose it preserves exactly k+2 members of F. Write D for this preserved domain. There exists a core vertex v such that

$$
 \boxed{D=\{M\in F:v\notin M\}\ \cup\ \{R\},\qquad v\in R.}
 \tag{OC-P2}
$$

The k+1 members of v that are avoided are denoted in sequence as M_0, … ,M_k, while the remaining members are numbered according to the row cycle.
Write R=M_(k+t), 1≤t≤k. Denote E_j=M_(j−1)△M_j as ( 1≤j≤k ); each E_j represents a physical cycle edge, and these k edges together form the largest matching in the core that does not include v.
The kernel of f consists precisely of the two-point blocks of some non-empty edge set K along with the remaining single points, and satisfies the following conditions…

$$
 \boxed{\{1,\ldots,t\}\subseteq K
 \quad\hbox{ or }\quad
 \{t,\ldots,k\}\subseteq K.}\tag{OC-P3}
$$

Here, the edge E_j is identified with the label j. Conversely, whenever each (v,t,K) satisfies the aforementioned conditions, such a singular transformation indeed exists, and it is possible to fix all values of J. Therefore, this represents a complete classification of the tight core for all possible cycle lengths in the domain /, rather than being a mere conjecture based on counting from C7 to C13.

**Proof of the maintenance domain.** Let c=|K| have corank r1 and ell=k+2−c have corank r2. Column proofs using equality holds have already been provided to demonstrate this.
After projecting D according to the kernel blocks, there are exactly ell distinct rows; the output consists of ell consecutive maximum independent sets.
The non-constant columns consist of all non-empty proper prefixes and their complements; there is exactly c−1 columns in the kernel that remain constant.
Since both the input list of isolated vertices and the output list of isolated vertices are identical in terms of both quantity and content, they can be cancelled out in this calculation.

Each core single-point sequence appears only k times in the entire set F; therefore, it cannot be constant across all k+2 input rows.
Among the columns of kernel blocks corresponding to a cycle, there is only one element equal to zero in the entire set F: namely, the unique largest independent set that does not contain the two endpoints of that cycle. Therefore, among the c kernel blocks, exactly c−1 of them have a value of one on D, while the remaining one has a value of zero on the unique set R∈D. The element R will necessarily form a separate group within the row groups after projection.
The complement of this non-constant column must also appear; this complement is equal to one only on R and cannot originate from a constant isolated vertex or any other kernel block. Therefore, it must come from a single-point kernel input v. As a result, in D, only R contains v.
Exactly k+1 members out of F avoid v, resulting in (OC-P2).

The unique zero row of each kernel edge contains v: it is either R or lies outside D.
These cycle edges are precisely E_1, … ,E_k, and their zero rows are M_(k+1), … ,M_(2k) respectively.
The only kernel edge with zero rows within D is E_t; therefore, t∈K is also included, and all kernel edges are present in the aforementioned maximum matching.

**Proof of the kernel.** In the row paths M_0, … ,M_k that avoid v, the projections exactly contract the edges in K; the uncontracted edges still correspond to the symmetric difference of two. The semi-symmetric difference distance between two projected rows is equal to the number of uncontracted edges in between. On the other hand, the columns of v are equal to one only on R, so the output of R must be an endpoint of one of the ell consecutive output rows (only the endpoints have vertex columns that appear only once).
Therefore, the paths of the remaining projection rows must be reflected onto the remaining output paths in either the original order or reverse order.

Compare the member columns of R=M_(k+t) and M_i directly: before contraction, their semi-symmetric difference distance was min(k+t−i,k+1−t+i). When contracting the kernel edge j<t, this distance decreases by exactly one on the side of i≥j.
When j>t contracts, the distance decreases by one on the side of i<j; j=t does not change this distance, because R does not contain any endpoint of E_t. Therefore, after projection, the distance increases by one whenever i encounters an uncontracted edge on the left side of t, and decreases by one whenever it encounters an uncontracted edge on the right side of t.
To place R at the endpoint of the output path, this distance must be monotonic; therefore, t cannot have unreduced edges on both sides simultaneously. This precisely corresponds to (OC-P3). If K represents the entire matching, there will only be one remaining point on the path, and it is acceptable in either direction; thus, this boundary case must not be excluded.

**Sufficiency.** For K that satisfies (OC-P3), first contract these edges in the row path, and then connect R to the endpoint that is at a distance of one, resulting in the path ell. The symmetric difference between adjacent projected rows is two, and the distance between endpoints is ell−1; therefore, each change column only changes once along the path, with exactly one entry column and one exit column at each position. Thus, the non-constant columns are precisely all the true prefixes and their complementary columns, while there are c−1 constant columns.
Take any ell consecutive output rows, match the non-constant columns one by one according to a certain pattern, and then arbitrarily biject c−1 identity kernel columns while keeping J fixed. In this way, a valid transformation is obtained. Different kernel blocks will result in different outputs, and the number of kernels is precisely K; this transformation preserves all k+2 members of the set D. The sharp boundary ensures that no additional members are lost, thus completing the proof.

Given (OC-P2), there are only N(k−1) possible domains that preserve singularity: N domains that consist of consecutive k+2 rows, and N(k−2) domains that consist of “consecutive k+1 rows with an additional non-adjacent single point”. The latter case has only one such domain, namely v.
The former has two descriptions; therefore, Nk descriptions of (v,R) cannot be considered as belonging to different domains.
For a given description (v,t) and a permissible number of kernel selections 2^(k−t)+2^(t−1)−1, subtracting one in the end eliminates all duplicates in the matching results. All these formulas include k=2.

**Further consequences regarding the common alphabet.** If the longest exit distance for (OC-D) exists, then the common support set D for all exceptional letters must have the same structure as (OC-P2); in addition, each permuted letter must also ensure that D is mapped onto F.
At this point, the permutation of letters on the physical core cycle can indeed only be an automorphism of the cycle itself, while ensuring that J is preserved.
**Proof.** Compose with the inverse of the unique dihedral row action identified above, fixing each row of D, in particular an interval I of k+1 consecutive rows. The membership columns of the core on I are the 2k distinct nonempty proper prefixes and suffixes together with the zero column of v. Each isolate has the all-ones column. Thus a state permutation fixing these rows fixes the core pointwise and can permute only J. Restoring the dihedral action proves the claim.
