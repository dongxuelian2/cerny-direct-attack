---
id: F-SAFE-RANK
status: refuted
statement: "For m≥2,n≥4m−1 in the standard Černý DFA, all (n−m)-sets retaining size and point 2m−1 through 2m−2 have collective rational rank n−2m+1 and are reachable."
requires: [L-CERNY-CYCLE]
---

# Rank of full safe families in Černý automata

[Route](main-cover.md) · Uses [L-CERNY-CYCLE](lem-cerny-cycle.md)

<a id="problem4-real-safe-family-rank-barrier"></a>

**A full-parameter analytic proof of a counterexample, which represents a relaxation of a certain proof approach.** (LC-R) Only static graphs are used.
At the same time, when the actual short-pair layer, all short words composed of the same set of original letters, strongly connected synchronization, and accessibility from each initial set are taken into account, the row rank of the entire safe initial set family can still increase indefinitely with n while m remains fixed.
This is not a counterexample to the general upper bound of Problem 4.

Take m≥2 and n≥4m−1 arbitrarily. Select them from the standard Černý automaton.

$$
 Q=\{0,\ldots,n-1\},\qquad
 a:i\mapsto i+1\pmod n,\qquad
 b:n-1\mapsto0\quad\text{ and fixes the remaining states }.
$$

Let h=2m−2, p=2m−1, s=n−m, and let D_h be the set T of all s- that satisfy the following condition:
For each actual word |w|≤h, it always holds that |Tw|=s and p∈Tw are true. Therefore

$$
 \boxed{\operatorname{rank}_{\mathbb Q}
       \{\chi_T:T\in D_h\}=n-2m+1.}                             \tag{RC1}
$$

In the case of strongly connected synchronizing automata, each T∈D_h is an actual image of some Qv.

**Protection conditions for short-pair graphs and all words.** For 1≤j≤n−1,

$$
 E(P_j)=\{\{n-1-i,\ n-i\bmod n\}:0\le i<j\}.
$$

That is, P_j is the path n−j,n−j+1, … ,n−1,0, and the rest are isolated vertices.
During j=1, only the verification of b is performed. The retraction of a gradually adds an edge at the left end.
Pulling back b does not add any edges: Currently, the only edge that contains 0 is {n−1,0}; all edges that contain n−1 have not been pulled back because this point has no original letter corresponding to b, and the rest of the edges remain unchanged. Immediate collision verification confirms that the original kernel is still preserved, thus completing the inductive proof.
Therefore, P_h consists of the point path of 2m−1 together with the isolated vertex τ(P_h)=m−1.

Read any number of original letters not exceeding h in reverse order from p, and the resulting state will always fall within the range {1, … ,p}.
For b, the inverse image is unique and invariant; for a, the inverse image is reduced by one. Therefore

$$
 w^{-1}(p)=\{p-|w|_a\},\qquad |w|\le h.
$$

Let B={1, … ,2m−1}. Each a^k indicates that B⊆T is necessary, and the above expression also shows that it is sufficient.
Not compressing to h is regulary equivalent to T being independent within P_h. Thus

$$
 D_h=\{T:|T|=n-m,\ B\subseteq T,\ T\text{ in }P_h\text{ is independent }\}.
$$

Since n≥4m−1 and B consist entirely of isolated vertices, and at least one of these isolated vertices is not contained in B.

**exact rank.** Denote the order of the path as c₀, … ,c_{2m−2}. Let E represent the m even-indexed points, and J denote all isolated vertices. I=E∪J is the unique largest independent set, with a size of s+1.
For each u∈I\B giving T_u=I\{u}∈D_h, the differences between their rows form all the zero-sum directions on I\B.
For each odd subscript o=c_{2j+1}, let its adjacent even points be u=c_{2j} and v=c_{2j+2}. Then R_o=(I\{u,v})∪{o}∈D_h, and moreover

$$
 \chi_{R_o}-\chi_{T_u}=e_o-e_v.
$$

These additional difference vectors connect each remaining path point to the same zero-sum space.
Therefore, all these row differences together form a zero-sum space of dimension n−|B|−1 on Q\B.
The quality of each row with respect to Q\B is s−|B|=n−3m+1>0; when an additional independent direction is added, the row rank is at least n−|B|. In the reverse case, the B coordinates are equal to each other, and Σ_{q∉B}x_q=(s−|B|)x_b remains constant (with b∈B fixed); there are a total of |B| independent homogeneous equations, so the row rank is at most n−|B|=n−2m+1, which proves (RC1).

**true reachability.** For each i, the word over the original alphabet e_i=a^{n−1−i}ba^{i+1} only sends i to i+1 mod n, leaving all other states unchanged. To reach any non-empty T from Q, apply the corresponding e_i to each consecutive cyclic hole segment of Q\T in forward order, until the remaining state is reached.
Each time, the target remains within the current image, and exactly one hole required for deletion is removed; thus, Qv=T indeed exists.
Taking the single point T yields synchronization, while a ensures strongly connectedness.

The quantifier of (RC1) traverses many initial sets. It does not claim that a particular fixed S will have the same corank as the actual trajectory before the first successful execution. Therefore, merely ensuring realizability, safety of all short words, and reachability is not sufficient to reduce the row rank of this entire family of automata to O(m). Further proof requires either using the same trajectory with S or incorporating additional structures from later layers. In this case, the next layer τ(P_{2m−1}) has already reached m, so this counterexample does not invalidate the approach based on the largest independent set in later layers.
