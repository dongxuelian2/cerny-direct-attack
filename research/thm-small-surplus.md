---
id: T-SMALL-SURPLUS
status: proved
statement: "For D all maximum independent s-sets of a graph, with the saturated-union hypotheses, k∈{1,2,3}, a=n−|U|≥1 and c(S)≥h+k+a+1, strong connectivity and synchronization give ≤dist(z,v)≤a common P_h-neighbours in I for each v outside U from exit z."
requires: [L-SATURATED-UNION, L-COMMON-NEIGHBOURS]
---

# External distance for a full maximum family with support surplus at most three

[Route](main-transversals.md) · Uses [L-SATURATED-UNION](lem-saturated-union.md), [L-COMMON-NEIGHBOURS](lem-common-neighbours.md)

<a id="problem4-small-surplus-maximum-family-exit"></a>

**The general parameter analytic proof includes the exception of five cycles that are not intersecting.** Let D be a certain graph H.
**maximum independent set** The size of each row is s≥2, and U⊊Q intersects I. Let k=|U|−s∈{1,2,3}, a=|Q\U|≥1, and m=k+a be defined. In a strongly connected synchronizing automaton, the image of any element S∈D with a length of ≤k lies entirely within D. Therefore, for the unique exit z, and for each external point v and ρ(v)=dist(z,v), as long as the integer h≥1 satisfies certain conditions and c(S)≥h+m+1 is appropriate, it follows that

$$
 \boxed{|N_{P_h}(v)\cap I|\le\rho(v)\le a,
 \qquad\sum_{v\notin U}|N_{P_h}(v)\cap I|
       \le\frac{a(a+1)}2.}                        \tag{SME}
$$

There are no restrictions on the numbers of a, n, the number of common states, or the number of letters. In this case, the term “complete maximum family” cannot be omitted, and none of the maximum families have been mistakenly identified as matching cross-family.

**Complete classification of structures.** Write B=U\I, g=s−|I|. The inequality given by the intersection of Hajnal ...
|B|≤2k, while |B|=k+g, therefore 1≤g≤k≤3. If g=1, then D forms a non-isolated block.
The complete family of intersections consisting of these three blocks together with the common single-point block. If g=3, then k=3 and |B|=6; the half-density matching theorem provides three matching edges. All rows in D are intersections of these three blocks together with the common single-point block.

We only need to discuss g=2; in this case, |B|≤5 ... Construct graph K by using the two-point variation parts of D as edges.
If there are no triangles in K, then H[B] must have an independent set of three elements, which violates the maximality property. If K is partitioned into two subsets, any such partition will result in two blocks, and all rows in D form the intersection sets of these two blocks.
In all these cases, the theorem on truly supported intersecting families and (PED) can be applied; together, these single-point blocks necessarily contain at least I.
If K is not binary, and there are no triangles and at most five points that force K  **exactly C₅** The shortest odd cycle can only be of length five; any additional edge would result in the formation of a triangle. In this case, k=3 and D both contain exactly five elements.

**There is also a safe substitution in the case of the five-cycle exception.** (SRU) Ensure that all actual images of depth ≤2 avoid the newly added point z, and their union is U\{z}. The gradual increase in the dimension of the image row space guarantees that its rank is at least three. Among the five cycles, there are exactly three rows that avoid z; therefore, all three of these rows appear in these actual images.
thereupon**Each original letter f** All three of these rows are reflected back into D. For any edge in the five cycles that contains z, z can be replaced by another neighbor of the other end point, resulting in an edge that avoids z. Therefore, each X∈D can be modified in at most one way to obtain X'∈D, and this property holds true for all original letters X'f∈D.

Let ε(T)=min_(X∈D)|T\X|, where |T|=s. If f does not compress T, then selecting the aforementioned X' does not increase the set difference when applying the function, resulting in ε(Tf)≤ε(T)+1. This is identical to (PED1), but the basis for the safe substitution here is the three actual safe rows in the five cycles, rather than a non-existent cross-cutting partition.
First, reach the D row containing z using a word of length k, and then follow the shortest path from z to v.
The uniqueness of the exit ensures that, except for z, all other points on this path lie within Q\U, and the length of the path is ρ(v)≤a. The resulting image will omit at most ρ(v) points from I; if there are more common short neighbors, then at most h+k+ρ(v)≤h+m compressed words can be obtained, which is a contradiction. The continuous and non-empty layers of external distances provide the distance and triangle bounds, thus completing the proof.

**The entire branch of the binary with codimension five that contains isolated vertices.** If the largest family of the fifteen-step candidate P₁₁ happens to omit exactly two points, then for k=3, since it is known to be safe in three steps, regardless of whether the changed parts have matching partitions or not, the common P₉ neighbors of these two external points must satisfy certain conditions after being sorted.

$$
 \boxed{d_1\le1,\qquad d_2\le2.}                 \tag{SME5}
$$

This approach is more comprehensive than simply using (PED) in half-density branches, as it also prevents the omission of associations between the same common neighbor at two external points. (SME) imposes a constraint on the sum of the number of neighbors. Additionally, it eliminates the situation described by (a,|B|,p)=(2,5,4) for the eleven named points, without the need to assume any additional shape for the neighborhood equality in this context.

**Non-intersecting branches can indeed be implemented.** For any a≥1, let p=a+5, the states be 0, … ,p, and assume that the letter α cycles through 0, … ,p−1 while p remains fixed; furthermore, let
β(0)=β(2)=p, β(p)=0, β(1)=1, β(j)=j+1 (3≤j≤p−2), β(p−1)=2.
Take I={p}, D={I∪{j,j+1 mod 5}:0≤j<5}, S=I∪{0,1}.
Excluding the common element p, the lengths of the images being at most 0, 1, and 2 amount to {01}, {01,12}, and {01,12,23} respectively. In the third step, 34 and 04 are added, so the results of the first three steps all fall within the range of D.
It is reachable, and 2, 3, 4 are added in sequence; the only exit is 4, while there are a external points, namely 5, … ,p−1. This five-cycle row family cannot be divided into two disjoint subsets. It constitutes the largest complete family of graph H: simply take the complement graph of graph 0, … ,4 that allows the existence of five cycles, ensure that p has no edges connected to these points, and group the external points together so that they connect all the internal points.

This automaton is strongly connected: α covers the entire cycle except p, as well as β(0)=p and β(p)=0.
Qβ^p=S; let w=α^(p−1)β², then Sw={0,p}, {0,p}w={p}, hence β^p w² is an actual reset word. All of the above are analytic proofs constructed for arbitrary a. For a=1, … ,18, each word is separately verified for the three properties of safety, reachable image, and reset word. Furthermore, using independent vertices, c(S)=a+5 within the finite field is obtained through recursive construction. It should be noted that this final result is not claimed to be an exact compression formula for all a, nor is this construction regarded as a lower bound for the fifteen-step process of avoid-or-compress.

After adding (SME5) to the complete static domain, the conditions related to neighbors and fibre are combined to rule it out.**39281 ones** remain**3209700 ones** This represents the process of merging and counting: (SME5) is followed by (SEN), and an additional 14261 elements are rejected; many of these would also be rejected by the original fibre inspection. Therefore, compared to the initial total of 37176, the actual number of additional elements excluded amounts to 2105, and these cannot be simply added together to obtain 51437. The complete execution covered all 4658 types of early-layer graphs and concluded successfully, taking a total of 12.307 seconds. The remaining static domains were not referred to as automata or lower bounds.
