---
id: T-PETAL-EXIT
status: proved
statement: "In a strongly connected synchronizing DFA let D={I∪{x}:x∈X} for disjoint nonempty I,X. If Sw stays in D for all |w|≤R then R≤κ, the largest original letter fibre, and binom(R,2)≤|P₁|."
requires: [D-AVOID-COMPRESS]
---

# Kernel size and exit from singleton petals

[Route](main-transversals.md) · Uses [D-AVOID-COMPRESS](def-avoid-compress.md)

<a id="problem4-sunflower-kernel-exit"></a>

**General parameter analytic proofs and construction of binary matching algorithms.** Suppose the automaton is strongly connected and synchronization holds. Let I and X be non-empty disjoint sets of states, and similarly for D={I∪{x}:x∈X} and S∈D. Denote d_D(S) as the word length of the first word over the original alphabet that leaves state D (compression is also considered a departure), and κ as the maximum size of the kernel fibre of the original letter.
If all images of S with word length ≤R belong to D, then

$$
 \boxed{R\le\kappa,\qquad \binom R2\le |P_1|.}       \tag{SKE}
$$

Therefore, d_D(S)≤κ+1. Furthermore, if P_h is not yet a complete short-pair graph, then

$$
 \boxed{\binom R2\le |P_h|-h+1.}                    \tag{SKE2}
$$

This condition only applies to families that share a common part and have additional single-letter petals; families of arbitrary equal size are not considered as petal families.
It also does not directly give c(S)≤κ+1, because departing from D can still result in the same set size.

**Proof.** R=0 is trivial in this case. For R≥1, let V_j denote the space of realization for all images of S with word length ≤j. The row space of D does not contain any non-zero single-point rows: each vector in this space has identical coordinates in I, and this common value is equal to the sum of the coordinates in X; it is zero outside of I∪X. If V_j=V_(j+1) and V_j are closed with respect to every original letter, then the reset word would transform χ_S into |S| times the number of single-point rows, which contradicts the given conditions.
Therefore, V_0, … ,V_(R−1) increase strictly, and since dim V_(R−1)≥R, there must be at least R different petals x such that their corresponding rows I∪{x} can be reached by words of length ≤R−1. After passing through each letter, these rows still belong to D, and the assignment of letters to these rows is a bijection.

Strong connectivity ensures that a certain original letter a satisfies Ia⊄I. Due to the aforementioned injectivity, |Ia|=|I|;
Moreover, Ia is contained within a row of D; therefore, there must exist u∈I and y∈X such that Ia=(I\{u})∪{y} holds. In order for the image of each of these safe rows to include the entire I, all these different “petals” must satisfy xa=u. Consequently, a kernel fibre of a must contain at least R points, and all pairs of points within it must belong to P₁, thus proving (SKE).

Synchronization guarantee: Before P_h, there are no empty distance layers. If P_j=P_(j−1) holds, the recursive computation of point-pair inverses has already stabilized, and no new pairs that can be merged will appear thereafter. During synchronization, all relevant information must already be available in its complete form.
Therefore, within the aforementioned range, each of the upper layers 2, … ,h contains at least one new edge, resulting in
Prove (SKE2) based on |P₁|≤|P_h|−h+1.

**Each reachable binary equality example for κ≥2.** Take Q={c,x₀, … ,x_κ}, fix c for a, and then iterate over all x_i; let

$$
 cb=x_0,\quad x_i b=c\ (0\le i<\kappa),\quad
 x_\kappa b=x_0.
$$

The maximum size of the kernel is exactly κ (while the size of the other non-empty fibre is two). The automaton is strongly connected, and Qb=S={c,x₀}; in the first κ steps starting from S, a moves only along the petal chain. Any sequence b will send the current set back to S, so it always remains within D. The letter a^κb first transforms S into {x₀}, while also providing the reset word ba^κb for all states. Therefore…

$$
 d_D(S)=c(S)=ac(S,\{c\})=\kappa+1.
$$

This construction holds equality holds for any κ; its parameters n=κ+2, s=2, and r=1 lie within the known range of q=m+1.**none** Solve the open parameter in q≥3m.
