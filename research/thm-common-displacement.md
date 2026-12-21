---
id: T-COMMON-DISPLACEMENT
status: proved
statement: "In a strongly connected synchronizing DFA with ∅≠I⊊S, g=|S|−|I|, maximum letter fibre κ, if some letter sends exactly g distinct outputs of I outside I, then ac(S,I)≤min(n−|I|,g(κ−1)+2)."
requires: [T-PETAL-EXIT]
---

# Simultaneous displacement of larger petals and equality cases

[Route](main-transversals.md) · Uses [T-PETAL-EXIT](thm-petal-exit.md)

<a id="problem4-full-common-displacement"></a>
Let ∅≠I⊊S, g=|S|−|I|≥1, and κ in the strongly connected synchronizing automaton represent the maximum sizes of the kernel fibre containing the original letter. If there exists an original letter f that satisfies |If\I|=g, then

$$
 \boxed{\operatorname{ac}(S,I)\le
 \min(n-|I|,\ g(\kappa-1)+2).}                    \tag{FCD}
$$

When f compresses I, it also compresses S in one step, making the conclusion trivial; otherwise, this condition is referred to as complete common removal, because all g non-protected positions in the safe image are occupied by If\I. The f in this condition must be an original letter; a longer word cannot be considered as being compressed in one step. This assumption is automatically satisfied in the case of g=1 due to strongly connectedness (or if the compression in one step already fails), but it does not hold automatically in the case of g>1.

More precisely, assume that all S images of length ≤R are safe, as is R≥1. For the g points of Y=I\If, denote them as k_y=|f⁻¹(y)|; then

$$
 R-1\le\sum_{y\in Y}(k_y-1),\qquad
 \Phi_g(R-1)\le\sum_{y\in Y}\binom{k_y}{2}\le |P_1|, \tag{FCD1}
$$

When d=gu+v and 0≤v<g are present, then Φ_g(d)=g u(u+1)/2+v(u+1) follows. Therefore, if P_h is not yet complete, and Φ_g(R−1)≤|P_h|−h+1 is also available, g=1 can be used to restore the merged boundary of (SKE).

Proof: The safe family consists of the set of points formed by the union of I and g. The row space of this family satisfies the condition that “for every pair of I coordinates, the sum of their external coordinates is equal to g times this common value”. Therefore, this family does not contain any reset-word rows with duplicate elements. If we continue to use the strict orbit growth mechanism, the actual images with a length of ≤R−1 will form a space whose rank is at least R. Each such image, when extended by f, remains within the safe family, and since If has already occupied all external positions, the g external inputs must be selected respectively from the g disjoint fibre sets f⁻¹(y) and y∈Y. No other external states can be used. Moreover, none of these fibre sets intersect with I, due to the property of y∉If.

The row rank of the cross-section family is at most 1+∑(k_y−1), which leads to the first equation and R≤1+g(κ−1). The pairs of points within these fibres can be combined in a single step; when the sum of g non-negative integers k_y−1 is at least R−1, convexity ensures that the total number of combined pairs is minimized when they are as evenly distributed as possible, which is exactly Φ_g(R−1). This yields the second equation, and further considering the special case of a single step with (KPB), and by taking R=ac(S,I)−1 and combining it with the existing upper bound of n−|I|, we obtain (FCD). In fact, the growth of the required trajectories only requires synchronization; strongly connectedness ensures that, within the standard problem scope and for g=1, there will always be letters that do not belong to any common sub-set.

**The binary matching constructions for each g≥1 and κ≥2.** take

$$
 I=\{p_0,\ldots,p_{g-1}\},\quad
 U=\{x_0,\ldots,x_{g\kappa-1},z\},\quad
 S=I\cup\{x_0,\ldots,x_{g-1}\}.
$$

a is fixed, I is arranged in the listed order and then cyclically processed along with U; another original letter f is defined as p_i f=x_i, x_j f=p_(j mod g), zf=x₀. As a result, Qf=S satisfies the condition of strongly connected automaton.
|If\I|=g. A non-trivial fibre consists of g color classes of size κ and {p₀,z}, along with the maximum size of the kernel.
It is exactly κ. Let R=g(κ−1)+1=|U|−g be... Within the first R steps after S starts moving, each short segment of a moves only a consecutive number of g U points; before z enters for the first time, these points contain each color exactly once, and then f returns to S. The appearance of z for the first time requires R a, so the word of total length ≤R is safe; when a^R f merges z and p₀, the size of the image is reduced to 2g−1. Therefore

$$
 \operatorname{ac}(S,I)=c(S)=R+1=g(\kappa-1)+2.
$$

The synchronization property still needs to be proven separately. For the actual word e=f², fix I, send each x_j to x_(j mod g), and send z to p₀. For any u∈U, use the conjugate word e_u of a to make u the only point U that is sent to I, and its image is p₀; the remaining points U still enter U, and I is fixed point by point. For any current image containing the point U, select one of the u and apply e_u, which will reduce the number of points U by at least one. At most |U| operations are required to send Q to I. Then, by connecting f, send I to {x₀, … ,x_(g−1)}, and repeating the same process, the only possible resulting point I is p₀, and finally {p₀} is obtained. Each e_u is an actual word of a^t f² a^(|U|−t) (the zeroth power can be omitted), and no new letters are added. This provides an executable finite reset construction.

This family ensures that the kernel size of (FCD) is optimal for all combinations of g and κ; moreover, the number of possible states remains constant and is equal to n=g(κ+1)+1, |S|=2g, and |I|=g.**none** It is thus claimed that every fixed value of n, s, and r satisfies this condition; moreover, the complete common removal condition has not been removed from the open parameters of the original F.

**The local rank argument cannot be omitted; it must be completely removed.** Take I={p₀,p₁}, g=2, and also x₀,x₁,z,y₁, … ,y_N. Let f send p₀ to z, fix p₁,z and all y_i, and send all x₀,x₁ to p₀. The maximum size of the kernel is two, but only one I point is moved. All 2N source rows I∪{x_j,y_i} are in a safe state; their row rank is N+1 (one benchmark row, N−1 difference vectors of y, and one difference vector of x are independent), which can be greater than 1+g(κ−1)=3. This example only demonstrates that the unconditional generalization of this local rank procedure is not valid; it does not constitute a counterexample for the exit property of strongly connected synchronizing automata.

For all 53 construction parameters with g=1,…,8, κ=2,…,8 and n≤63, `check_full_common_displacement.cpp` checks 39,282 actual conjugate maps state by state. It expands all 12,656 safe images through step R and verifies strong connectivity, Qf=S, the actual reset and a compressing word of the claimed length. The general result follows from the proof. The computation tests the construction.

**In general, the later layer petals with codimension greater than zero are excluded.** Let m=n−s≥2, s≥2, h≥2m, and τ(P_h)≤m−1. If the family of independent sets D for all s points in P_(h+1) is a single-point petal family, then

$$
 \boxed{c(S)\le h+m\quad(S\in D).}                  \tag{SKE3}
$$

Prove the contrapositive of c(S)≥h+m+1. Any S with length ≤m−1 belongs to D; due to strongly connectedness, it is reachable, and the length increases by at least one unit at each step until Q is reached, hence a=|Q\(I∪X)|≤1. Meanwhile, any S with length ≤m is independent within P_h, and their union forms Q. If there exists a vertex in P_h whose degree exceeds that in m, it cannot belong to any independent set of s, which is a contradiction. Therefore, Δ(P_h)≤m holds.

Denote G=P_h. If a=0, then each point in |X|=m+1 and I is isolated in G. The vertex cover number is at most m−1, which excludes the complete graph on X; therefore, |E(G)|≤binom(m+1,2)−1.
If a=1, denote the missing point as v; in this case, the edges of |X|=m and G can only be internal edges of X or associated edges of v (including the edge from v to I ). According to the degree bound,
|E(G)|≤binom(m,2)+m=binom(m+1,2). The equality holds if both G[X]=K_m and d_G(v)=m are satisfied.
If v is adjacent to a point in I, and this edge does not intersect with point K_m, then the vertex cover number is at least m; if it is not adjacent to I, then v is adjacent to all points in X, resulting in K_(m+1) and a vertex cover number of m. Both scenarios are contradictory; therefore, it still remains

$$
 |P_h|\le\binom{m+1}{2}-1.
$$

Substituting R=m−1 for (SKE2), we obtain binom(m−1,2)≤binom(m+1,2)−h, which is equivalent to h≤2m−1 and is therefore contradictory to h≥2m.
This step allows the common parts to contain non-isolated vertices; these vertices are not removed or treated as common isolated vertices.

**Applications in codimension five.** For the sixteen-step candidate, τ(P₁₀)=4 is already available. Choose m=5, h=10, and (SKE3), and exclude P₁₁ from the largest family.**the entire single-point petal branch** Since this family contains at least five independent rows, it cannot have only one member; therefore, each remaining candidate meets the requirement.

$$
 \boxed{\left|\bigcap D\right|\le s-2.}             \tag{NS5}
$$

This also excludes all six named point domains: they have s−1 isolated vertices in common, and only one named point is selected from each row.
This analytic proof alone ensures that at least seven naming points must remain among the remaining candidates; the non-petal domain will be completely excluded through subsequent calculations.

`check_sunflower_exit.cpp` For each independent subset BFS, all 66281 binary alphabets with two to four states were checked. Among them, 18894 of them were strongly connected and synchronizing. A total of 1420860 instances, including all non-empty I, X sets and the starting points, passed all 4345044 short-pair graph inequality checks. In 1104 instances, the equality hold of the kernel size bound was satisfied. In addition, the construction, reachable images, strongly connected properties, reset functions and exact exit lengths of κ=2, … ,30 were also verified. It can be generally proven that the original proof and construction do not depend on these limited checks.

`five_low_support_actions.cpp` Regenerate the domains from all the earlier-layer graphs and their closure families; among the 1000088 remaining domains previously obtained, the single-point petal domains in total**121 ones** All of them satisfy the aforementioned fourteen boundaries.
Six of these fields are exactly of size 79 ( 60 fields with five rows and 19 fields with six rows), while the remaining 42 fields share a common non-isolated vertex.
A comprehensive joint dynamic verification was conducted for the six-point domain: 79/79 The signatures of the two single-letter generation sequences and the state arrows were completely identical; CaDiCaL The distance check between point pairs yielded a zero-common-distance vector, taking 252.869 seconds. This calculation served as an additional validation of the analytic proof but was not used as evidence to prove (SKE3).
The program can also perform checks on common letters and distances while strictly adhering to the specified upper limit; any domain that exceeds this limit is not considered excluded. Subsequent operations covering the entire domain also include the remaining 42 petal domains.

## Verification sources

- [check_full_common_displacement.cpp](../scripts/problem4/check_full_common_displacement.cpp)
- [check_sunflower_exit.cpp](../scripts/problem4/check_sunflower_exit.cpp)
- [five_low_support_actions.cpp](../scripts/problem4/five_low_support_actions.cpp)
