---
id: L-ODD-IMAGE
status: proved
statement: "For strongly connected synchronizing τ(P_h)=m, if a length-p word of corank c≥1 induces on its image a spanning C_{2(m−c)−1} plus isolates with cycle length ≥3 in P_h, every (n−m)-set of size ≥2 compresses within h+m+2p+c+2."
requires: [L-CYCLE-PRESERVATION, L-TRAJECTORY-RANK]
---

# A spanning odd cycle in a short-word image

[Route](main-cover.md) · Uses [L-CYCLE-PRESERVATION](lem-cycle-preservation.md), [L-TRAJECTORY-RANK](lem-trajectory-rank.md)

<a id="problem4-odd-image-obstruction"></a>

**Direct analytic proof of the compression bound.** Suppose the automaton is strongly connected and synchronizing, with |S|=s=n−m≥2 and τ(P_h)=m. Let the length of the actual word f be p≥1, its corank be c≥1, and let P_h[Qf] contain the subgraph C_(2(m−c)−1) along with an isolated vertex (the cycle length of which is at least three). Then

$$
 \boxed{c(S)\le h+m+2p+c+2.}\tag{OI0}
$$

This conclusion does not impose any additional requirements on n≥2m, nor does it restrict the rank of other letters; it allows the original induced graph to add edges on this generated subgraph. Here, only the inclusion relationship between independent sets is considered.
If n≥2m is also present, then the requirement of strongly connectedness can be removed: The row separation technique discussed in the previous section also ensures the required increase in the track rank.

Proof: Rank transitivity implies that |v|≤c+1 satisfies the condition for u=fvf to satisfy Qu⊊Qf. Let b=|u|≤2p+c+1 and δ=δ(u)>c be defined. Assume the opposite, that is, c(S)≥h+m+b+2 holds… Then all images of S with length ≤m+b+1 would lie within the family of maximum independent sets of P_h.
The input image of length ≤m+1 spans at least m+2 dimensions ( n≥m+2 ), and this property is retained even after adding u.

The independent set of the generated subgraph is exactly s; therefore, each set of output s- that is preserved contains all its isolated vertices, and the largest independent set within these cycles is taken. The δ−c points that are omitted from Qu are all located on the cycles.
Taking t=m−c−1, at most t+2−(δ−c)=m+1−δ cycles have such maximum rows that can avoid them.
If the rank of the output row is at most this value, and the rank of the input row is at most this value plus δ, that is, at most m+1, there is a contradiction.
Thus c(S)≤h+m+b+1 is obtained, and subsequently (OI0) is derived. This approach only utilizes actual words and their nested images, and does not require Qf to be closed with respect to the original alphabet.

Under the assumption c(S)≥h+2m−a of near-extremum property for (SDE), (OI0) provides sufficient conditions for exclusion.

$$
 \boxed{m\ge a+2p+c+3.}\tag{OI}
$$

In other words, under this condition, P_h[Qf] cannot contain the aforementioned structure consisting of odd cycles and isolated vertices.

Combining (PRD5), we obtain the shortened-word version that excludes cases of saturated corank:

$$
 \boxed{m\ge2a+3p+2\quad\Longrightarrow\quad
          \delta(f)\le a+p-2\quad(|f|=p).}\tag{SDE-W}
$$

First, (PRD4) is used to obtain δ(f)≤a+p−1; if equality holds and this value is substituted into c=a+p−1, it will exactly fall into the case where an induced odd cycle is not allowed in (OI). Then p=1 is used to restore (SDE).
In particular, when a=2 or m≥8, the output graph induced by an automaton with corank one cannot contain even a single odd-cycle or isolated vertex; this requirement is stricter than merely considering letters that reach the upper limit of corank.
