---
id: T-FULL-CYCLE
status: proved
statement: "For n≥2,1≤r<s≤n, requiring an original n-cycle gives F_cyc,bin=F_cyc=min(s−r+1,2(n−s)+1) with reachable images."
requires: [D-AVOID-COMPRESS]
---

# Exact extrema with a full-cycle letter for binary and unrestricted alphabets

[Route](main-problem4.md) · Uses [D-AVOID-COMPRESS](def-avoid-compress.md)

<a id="problem4-full-cycle-exact"></a>

**Analytic proof: This class of restricted automata, including those with non-prime and non-dense parameters, is completely covered.** Let n≥2, 1≤r<s≤n, m=n−s. Denote F_cyc(n,s,r) as the maximum ac in a strongly connected synchronizing automaton over the original finite alphabet that contains a cycle of all states n, where S represents the set of states that can be reached from s-, A⊂S, |A|=r.
Let F_cyc,bin denote the extreme values of the binary automaton in question. Then

$$
 \boxed{F_{\mathrm{cyc,bin}}(n,s,r)=F_{\mathrm{cyc}}(n,s,r)
       =\min\{s-r+1,\ 2m+1\}.}                                 \tag{CY1}
$$

The upper bound holds for any S, without the requirement of reachability. For the lower bound, all parameters must be represented by two original letters; the requirement for gcd(n,m)=1 is no longer applicable. Initially, the construction using three letters within dense intervals will be retained as the basis for proof. Subsequently, two non-cyclic letters will be combined, and n≤2m and m=0 will be determined accordingly. No priority claim regarding independent literature on this conclusion regarding cyclic cases has been made, and it is also uncertain whether this result extends to general automata and F(n,s,r).

**Avoid the upper bound ( m≥1 ).** Let a be a cyclic letter that can assume all states, and let H=Q\S, |H|=m, q=n−r be as well. When U_j=∪_{i=0}^j Ha^i is not equal to Q, it adds at least one new element at each step:
If U_{j+1}=U_j, then U_j a⊆U_j. The property of permutation forces U_j to be invariant with respect to the entire cycle n, which contradicts the fact that it must be a non-empty proper subset. Therefore, |U_j|≥min(n,m+j).
If the images of all a⁰, … ,a^j contain A, then U_j⊆Q\A.
If j=q−m+1=s−r+1 is chosen, the right side can accommodate at most q points, while the left side can accommodate at least q+1 points. Therefore, there exists a avoiding word with a length of at most s−r+1.

**Point-to-rotation Lemma.** If a consists of the cycles n, |Q\S|=m, and n>2m on Q, then for each binary set E⊆Q, there exists 0≤i≤2m such that Ea^{−i}⊆S holds; if E represents pairs of antipodal points of even-numbered cycles, 0≤i≤m can also be chosen.

Proof: Assign coordinates to the states modulo n. The set of undirected rotation trajectories for non-opposite vertex pairs consists of exactly n distinct edges; each point is associated with at most two trajectory edges (the trajectory graph does not need to be connected). Each hole covers at most two edges, so it is impossible for m holes to cover the first 2m+1 distinct edges; these edges indeed exist, as indicated by n≥2m+1. The edges that are not covered by any holes all belong to the set S. The trajectories for opposite vertex pairs form a matching of n/2 edges, and each hole covers at most one edge; n/2>m ensures that there are uncovered edges among the first m+1 edges. The respective subscripts are provided for both cases, completing the proof.

**Compression upper bound.** Synchronization ensures that a certain original letter b is singular (if all original letters are permutations, then any word remains a permutation). Taking it and comparing it with E, the i and Ea^{−i}⊆S given by the rotation lemma allow the actual word over the original alphabet a^i b to be compressed, resulting in c(S)≤2m+1; in the antipodal case, this process even yields ≤m+1.
This coincides with the upper half of (CY1) obtained by avoiding the upper bound.
Here, a and b both refer to original letters; if words of length d and h are used for implementation, only 2md+h is allowed in the same compression argument. Macro letters cannot be considered as a single step in this process.

**Basic boundary construction for dense intervals ( m≥1, n>2m ).** Take Q={0, … ,n−1},

$$
 a:i\mapsto i+1\pmod n,\qquad
 b:m-1\mapsto2m-1\quad\text{ and fixes the remaining states },\qquad
 c=(n-2,\ n-1).
$$

Let q=n−r, S={m, … ,n−1}, A={q, … ,n−1}, and denote L=min(q−m+1,2m+1). The initial holes are {0, … ,m−1}.

Prove that every word with a length less than L is safe. Consider the prefixes before the first successful attempt; the number of holes in these prefixes is m.
As long as there is no cyclic repetition, each time a increments the value of all holes by one; the safe operation b either leaves the set of holes unchanged or replaces hole 2m−1 with m−1. The latter operation ensures that the holes remain in the same congruence class modulo m.
It can be concluded by induction that each hole pattern m occurs exactly once, and the maximum coordinate of any hole does not exceed m−1+#a.
For prefixes with a length less than L,

$$
 m-1+\#a\le m+L-2\le q-1\le n-2,
$$

Therefore, there is indeed no looping, nor any holes entering A. If the next step is c and the total length remains less than L, then the number of holes preceding it can at most be m+L−3≤q−2≤n−3. As a result, both permutation points are occupied, and c does not change this set at all.

If the suffix b of a word with a total length less than L is compressed for the first time, then both m−1 and 2m−1 have already been occupied prior to this compression. The unique hole in the class m−1 modulo m can only be located at least at position 3m−1; however, previously, for #a≤L−2≤2m−1, all holes were at most at position 3m−2, which is a contradiction.
a and c are permutation-invariant and not compressed, so indeed all these short words are safe.

When L=q−m+1, a^{q−m+1} enables hole m−1 to reach q while avoiding q within A.
When L=2m+1, then q≥3m, hence n≥3m+1; after a^{2m}, the subsequent elements are {2m, … ,3m−1}, which are then connected to b to merge m−1 and 2m−1, resulting in a length of L.
Both branches are reached by words consisting of original letters.

**Strongly connected, synchronization, and reachability.** a Ensure strongly connectedness. a,c Generate all adjacent permutations to obtain Sym(Q); the inverse iteration can be achieved through positive powers. Thus, the permutation conjugate b can be used to perform any single-point transition i→j ( i≠j ), while the remaining states remain unchanged. Applying these actual operations in sequence will result in a reset.
Here, these long words are used solely to prove the structure, and their lengths are not included in the upper bound of the previous short words.

More directly, let r_i=(m−1−i) mod n. The actual word

$$
 e_i=a^{r_i}ba^{n-r_i}
$$

Only send i to i+m mod n, and keep all other states unchanged.
Applying e₀,e₁, … ,e_{m−1} in sequence starting from Q, while deleting the specified hole i each time, the target elements i+m∈{m, … ,2m−1} are retained throughout the process, ultimately resulting in S. This operation does not require the presence of gcd(n,m)=1.
If gcd(n,m)=1, 0,m,2m, … modulo n traverse all possible states;
Applying e₀,e_m, … ,e_{(n−2)m} in sequence means merging all states along this cycle; therefore, c can be removed, resulting in a binary sharp example. m=1 and n=3 are also included in (CY1), and in this case, the only value of r=1 that satisfies the condition is two.
In general, when n<3m+1 holds, it is only necessary to assert the exact form of ac mentioned above, without making any extrapolations regarding c(S)=2m+1.

For this explicit binary construction, the synchronization condition is precisely gcd(n,m)=1. If d=gcd(n,m)>1 and a are both incremented by one with respect to their residue classes modulo d, while b remains unchanged in each residue class, then states with different initial residue classes will still belong to different classes after any actual word is processed, and therefore cannot be merged. This represents only an obstacle for the original binary alphabet {a,b}; the following binary alphabet {a,bc} exhibits the same synchronization property for non-prime parameters as well.

**Combine merging and permutation to form a single original letter.** Still taking a, b, and c as mentioned above, we define the actual transition d=bc as b followed by c. However, in the new automaton, d is an original letter. Since c fixes u=m−1, b only sends u to v=2m−1, and c(v)≠u ... can be obtained point by point.

$$
 d^2=b.                                                        \tag{CY2}
$$

For x≠u, it is sent back to x twice through c without passing through u; for u, the image after two steps is u→c(v)→v. This also covers the boundary n=2m+1 of v=n−2.

The addition of a new letter will not shorten the target L=min(s−r+1,2m+1). By induction using the aforementioned argument, in words with a length less than L, if the next original letter is d, then the b part of this letter already contains #a≤L−2.
If b is compressed, the previous argument using module m has already led to a contradiction; otherwise, the total number of holes after b still does not exceed m−1+#a≤m+L−3≤q−2≤n−3. Therefore, n−2 and n−1, which are subsequently swapped in c, are both occupied and have no effect on the set. By induction, it can be shown that each short word is safe; d cannot be treated as two separate letters for applying the original lower bound. The above checks directly prove the safety based on the new cost per letter.
a^{s−r+1} still gives the shortest word that avoids branching; when compressing branches, a^{2m}d merging the original b and checking, followed by the permutation c, will not restore the cardinality. Therefore, ac=L.

The reaching word for S also survives. Replace b in each earlier e_i by dd. By (CY2) the actual transformation is unchanged. Applying these words for i=0,…,m−1 gives Q→S. The letter a still guarantees strong connectivity.

**Proof of synchronization in the case of non-prime numbers.** Let g=gcd(n,m). Through cyclic conjugation with (CY2), the new alphabet can enable each single-point transition e_i:i→i+m (mod n), while keeping all other points unchanged.
These transfers form a directed cycle within the residue classes of each module g. By merging them in sequence along this cycle, it is possible to assign any specified representative to each residue class without affecting the other classes; thus, it is feasible to perform the retraction operation of “selecting one representative from each class” arbitrarily. When g=1, synchronization is already achieved.

Suppose g>1, then n≠2m+1; hence n≥2m+2 and b have sources and targets that do not belong to {x=n−2,y=n−1}, and each remaining class contains at least three states. Take any two points that belong to different remaining classes. First, apply an appropriate positive power of a such that the remaining class of the first point becomes g−2; the iterative application will maintain the difference in the modulus g between the two remaining classes. Then, use the aforementioned inner-class contraction to move the first point to x and the second point to some z≠y within its remaining class. Since the two points belong to different classes, z≠x holds; such z always exists.
When applying d, first perform the operation x→y, which increments the remainder class by one. The second operation is not affected by the permutation effect of c.
Even if z is the source of b, the image of b remains congruent and is not equal to x or y. Therefore, the residue class of the second point remains unchanged.

If the original differences g, δ∈{1,, …, ,g−1} exist, this step reduces these differences to δ−1. Repeating this process at most g−1 times will ensure that the two points belong to the same residue class, after which they can be merged using inner-class contraction. In this way, every pair of points has a corresponding actual merged word; by repeatedly applying this process to all pairs of points in the current image, the reset words over the original alphabet can be obtained.
The long conjugations and retractions establish synchronization and reachability only. The short-word bounds never charge such a word as one letter.

**Non-dense intervals and the initial set of all states.** If m≥1 and n≤2m, then s≤m and (CY1) have the same right-hand value as s−r+1; using loops alone is sufficient to avoid reaching the upper bound. Take the two classic transitions a:i→i+1 (mod n) and b:n−1→0 (with all other points remaining unchanged), and let S={0, … ,s−1} and A={s−r, … ,s−1} follow suit. In words of length ≤s−r, the actual sequence is always just a cyclic shift of S; since the maximum coordinate is at most 2s−r−1≤n−2, there is no wrapping around, and the sequence does not reach the unique non-fixed input at b. Therefore, b never changes its image, and A still contains all the original elements without any compression.
a^{s−r+1} avoids the least element of A, giving the exact value s−r+1.

The positive power conjugate b of a determines each individual transition i→i+1. By sequentially removing s,s+1, … ,n−1, the last remaining point enters 0, which is still within S, thus yielding the actual target word Q→S; by merging all these transitions along the entire cycle, the synchronizing word is obtained. In the case of m=0 and S=Q, synchronization ensures the existence of a singular original letter that allows for compression in a single step, resulting in the same binary example achieving a value of one. At this point, (CY1) covers all valid n,s,r cases.

At m≥3, during 2m+1<3m−1, it follows that an automaton with original full-state cyclic letters cannot achieve the two existing lower bounds for general problems in the large q region. This provides a structural exclusion for all codimensions, while simultaneously preserving the difference between the bound conditions for ternary and binary automata.

**Independent control.** check_full_cycle_extrema.py Verify that all valid r combinations of m=1, … ,5, 2m+1≤n≤min(4m+2,24) include: 300 three-letter parameters and 204 pairwise coprime two-letter parameters; moreover, any ordinary subset of these parameters BFS must be equal to (CY1).
The conjugates of 40 three-letter automata and 28 binary automata, as well as S reachable states, point-to-point distances, and actual reset words were all independently verified; in addition, there were 12 non-coprime binary automata with asynchronous negative controls.
The three-letter and binary BFS access 2512 and 1735 safe subsets respectively, with each category containing 30 n=3m+1 boundary parameters. The examples of avoidance, equality, and compression for three-letter cases are 220, 25, and 55 respectively, while for binary cases they are 150, 18, and 36 respectively; these checks do not replace the analytic proof provided in (CY1).
Additionally, conduct a thorough inspection of the binary domains consisting of three- and four-state letter sequences for fixed cyclic patterns: For all |S|≥2 non-empty proper protected subsets of the 221 synchronizing automata, a total of 10252 examples were found to satisfy the upper bound condition (it is not required that these subsets be S reachable).
For the individual one-to-one isometries of n=4,6,8, all the dense sets together amount to 117 examples, which also satisfy c(S)≤m+1;
This represents the independent boundary control for short rotational orbits in the proof of the upper bound.

The new binary constructions were independently verified in 2≤n≤36: for dense intervals, all available parameters from 1≤m≤8 were taken; for non-dense intervals and m=0, all parameters within the range of n were selected. In total, there are 540 automata and 6195 groups of (n,m,r), including 3780 dense groups, 1785 non-dense groups, and 630 groups within m=0.
All ordinary subsets BFS are constructed using actual binary transition tables; 65852 safe subsets are visited, and it is verified that ac are all equal to (CY1). The actual arrival words of all initial states S and their synchronization are checked against the independent reverse point pairs BFS. Among the 216 dense automata, there exist 74 non-coprime examples.
For all non-coprime instances of n≤18, the aforementioned modular class routing words are constructed point by point; all 2080 actual merged words are generated through direct operations. In no case is the new binary synchronization property used in place of the original ternary synchronization property.
These numbers represent a clearly defined and limited range of control; the equations for general parameters are derived from the aforementioned analytic proof.

## Verification sources

- [check_full_cycle_extrema.py](../scripts/problem4/check_full_cycle_extrema.py)
