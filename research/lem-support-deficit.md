---
id: L-SUPPORT-DEFICIT
status: proved
statement: "With d≥1 and N nonisolated vertices in the low-cover lemma, at most 2^⌊(t(d+2)−N)/d⌋ maximum independent sets occur."
requires: [L-LOW-COVER]
---

# Maximum sets controlled by the deficit from equality in the support bound

[Route](main-short-pairs.md) · Uses [L-LOW-COVER](lem-low-cover.md)

<a id="problem4-support-deficit-maximum-family"></a>
Under the assumption of (LCS1), with the additional requirement of d≥1, let δ=t(d+2)−N and M represent the total number of all maximum independent sets. Then

$$
 \boxed{M\le 2^{\lfloor\delta/d\rfloor}.}\tag{LCS-M}
$$

Fix the maximum set I and its complement cover C; each maximum set corresponds to an independent tight exchange X⊆C, satisfying |N_I(X)|=|X|. Let U be the union of all these X, and u=|U|.
The fact that the submodularity of the neighborhood and the intersection set remain independent is established in |N_I(U)|−|U|≤0.
Select one of the aforementioned nearly maximum exchanges X_c for each point in C\U, using at most t−u of them.
For each addition of X_c, the function |N_I(·)|−|·| increases by at most d: since the intersection is an independent set, its function value is non-negative. After covering the entire C, N−2t≤(t−u)d is obtained, which is equivalent to ud≤δ. The maximum set is uniquely determined by the tight exchange X⊆U; therefore, M≤2^u≤2^floor(δ/d) follows. d=0 does not utilize this division domain.

It is also possible to maintain a stronger form of neighborhood stability: for any X⊆C (it is not required that X be independent),

$$
 |N_I(X)|\ge(d+1)|X|-\delta.                       \tag{LCS-H}
$$

Starting from X, at most t−|X| near-maximum permutation sets are added only for the points of C\X.
Each time the intersection is still contained within the added independent set, therefore the neighborhood difference function increases by at most d.
Thus, N−2t≤|N_I(X)|−|X|+(t−|X|)d can be rearranged to obtain (LCS-H).
If X itself is a near-maximum permutation, then for |N_I(X)|−|X|≤d, it follows that
|X|≤1+floor(δ/d). Therefore, when t=4, d=1, N=11, for any value of α−1 of any size
An independent set contains at most two points from the fixed complement cover C; in the case of N=10, at most three points.

(LCS-H) There is also an explanation regarding capacity allocation. For each c∈C, copy it d+1 times and connect it to its I neighbors; then add δ virtual right points that are adjacent to all the copied points. Any subset of copied points involves a central set of X, and the size of its neighborhood is at least |N_I(X)|+δ≥(d+1)|X|, thus satisfying the condition Hall.
There are (d+1)t points on each side (only non-isolated vertices in I are considered), and a perfect matching exists. After removing the virtual points, each non-isolated vertex in I is assigned to an adjacent center, and each center receives at most d+1 points; the total capacity deficit is exactly δ. This is an application of the standard Hall theorem, and the matching principle itself is not claimed as a new result.
The complete subgraph control verifies each maximum set I, each X⊆C against (LCS-H), including non-independent sets X.

This conclusion quantifies the phenomenon of the unique largest independent set in cases where the equality holds. For example, when t=4 and d=1 are given, N=12, 11, and 10 respectively ensure the existence of M≤1, 2, and 4. It does not claim to be optimal with respect to the exponential order when δ is large. The complete six-point graph provides simultaneous verification of both ud≤δ and the upper bound on the size of the largest independent set.

**Applications to short-pair graphs of arbitrary codimension.** The automaton is strongly connected: |S|=n−m≥2, c(S)≥L.
If 1≤h≤L−m−1, then let t=τ(P_h).

$$
\boxed{N(P_h)\le t(m-t+2)\le
 \left\lfloor\frac{(m+2)^2}{4}\right\rfloor.}\tag{LCS2}
$$

Each Sw of length ≤m must have size n−m and be independent within P_h; otherwise, the compressed length will be at most m+h≤L−1. Strong connectivity ensures that these images can be combined into a single set Q: the shortest path from S to any vertex can only pass through m vertices of Q\S before reaching its destination. Therefore, α(P_h)=n−t≥n−m, each vertex belongs to an independent set of size α−(m−t). Substituting d=m−t yields the first bound, and maximizing the quadratic integer expression gives the second bound. This represents a necessary structural constraint for all m; it should not be interpreted as an upper bound on the total compressed length, as the number of isolated vertices can still be unbounded.

In particular, in (G13b), the number of non-isolated supports for P₈ is at most nine. Any safe set (n−4)- contained in this graph will omit at most one isolated vertex: let the set of isolated vertices be J, the kernel independence number be N−3, and the number of kernel vertices contained in the safe set be at least N−4; in this case, it can only be equal to N−4 or N−3. The former set contains all J; the latter set omits exactly one vertex from J. This omitted vertex represents an actual state and cannot be arbitrarily renamed during consecutive operations.

**When equality holds at nine o'clock, only two categories remain.** If N(P₈)=9, then (LCS1) equality holds with t=3 and d=1.
The core consists of three centers, each with two private leaves, and only edges between centers are allowed. P₈ has at least eight edges, six of which are leaf edges; therefore, the central graph can only be a path of three points or a triangle.
This is the classification of all graphs with nine equality holds, not an exclusion of automata with a core size of less than nine.

Let the center be c₁,c₂,c₃, the private leaf pairs be B₁,B₂,B₃, and the isolated vertex be J. Then R=B₁∪B₂∪B₃∪J and R are the only independent sets in graph (n−3)-; given (G13b), it necessarily follows that c(R)=9 exists.
All safe states (n−4)- are exactly

$$
 R\setminus\{z\}\ (z\in R),\qquad
 X_i=(R\setminus B_i)\cup\{c_i\}\ (i=1,2,3).\tag{LCS3}
$$

Therefore, all nine rows of the core five points include J, and there are also |J| rows that omit an isolated vertex.
Although this precise family of sets contains any desired number of isolated vertex variants, it is still possible to perform further dynamic reduction on it.
