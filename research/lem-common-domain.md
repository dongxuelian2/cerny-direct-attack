---
id: L-COMMON-DOMAIN
status: proved
statement: "For k≥2 and h≥1 the independent k-sets in P_{h+1} are exactly those independent in P_h whose image under every letter remains a P_h-independent k-set."
requires: [D-AVOID-COMPRESS]
---

# Common safety as independence in the next short-pair layer

[Route](main-four.md) · Uses [D-AVOID-COMPRESS](def-avoid-compress.md)

**Later result.** The [exact codimension-four theorem](thm-four-exact.md) gives the final bound. The reduction below has its own hypotheses.

<a id="problem4-low-cover-common-domain"></a>

**Analytic proof of identity.** For h≥1, let ℱ_h be the independent set of all k points in P_h; for k≥2, let D_h={T∈ℱ_h: apply to each letter a, Ta∈ℱ_h}. Then

$$
 \boxed{D_h=\mathcal F_{h+1}.}\tag{LCS8}
$$

If T is independent within P_(h+1), it does not contain the kernel of P₁; therefore, each Ta still possesses points belonging to k.
If Ta contains a P_h -edge, its image can be merged in h+1 steps, which is contradictory. Conversely, if T is not independent within P_(h+1), taking a merge word of length ≤h+1 would result in either taking the first letter or directly merging the two points within T, or making its image contain a P_h -edge—all of which would violate the definition of D_h.

Among the thirteen candidate steps, h=8 and k=n−4 are selected. From C₃=9, (SCT1), and τ(P₉)≥4;
S is independent within P₉ and also satisfies τ(P₉)≤4. Therefore, D=D₈ precisely consists of all the maximal independent set families of P₉. The actual images of all depths ≤3 can be found within D; hence rank(D)≥4, and its union contains at least n−1 distinct states. The latter fact follows from the three-step reachable union starting from the n−4 initial states:
As long as Q has not been covered yet, strongly connectedness requires that at each step, at least one new state must be added.

**Further restrictions on the omission of isolated vertices.** If the tight core of the maximum independent set ℳ of P₈ contains at most two elements, then the total number of isolated vertices that D can omit is also at most two. Moreover, for each I∈ℳ, there exists at most one z∈J such that I∪(J\{z})∈D is satisfied.

Proof: If the same R=I∪J has two such deleted rows R\{z} and R\{z'}, then the edge of P₉[R] can only be zz'. The increase in the vertex cover number from three to four means that R itself is no longer independent; therefore, zz' must be an edge. Each member of D must omit at least one element from z,z'; since it can omit at most one isolated vertex, all members must take the form of I'∪(J\{z}) or I'∪(J\{z'}), where I'∈ℳ ... These rows are formed by the first type of row for each I' and e_z−e_z', and their rank is at most
|ℳ|+1≤3 is contradictory to rank(D)≥4. This rank argument does not confuse different labels for isolated vertices.
