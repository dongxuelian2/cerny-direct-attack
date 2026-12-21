---
id: L-PRESERVED-RANK
status: proved
statement: "For α(G)=n−m≥2, if some maximum row maps to another under a corank-c map, c≤m and the preserved input rank is ≤c+R(m−c), R(0)=1,R(1)=2,R(t)=2t−1 for t≥2."
requires: [L-SHORT-SPAN]
---

# Preserved row rank and letter corank for maximum independent sets

[Route](main-cover.md) · Uses [L-SHORT-SPAN](lem-short-span.md)

<a id="problem4-preserved-rank-defect-tradeoff"></a>

**Analytic proof.** Let the size of the largest independent set in graph G be s=n−m≥2, and let the rank of transformation f be n−c. Denote d_f as the rank of the space formed by all the input rows that are uncompressively mapped back by f into the family of largest independent sets. If d_f>0, then c≤m, and

$$
 \boxed{d_f\le c+R(m-c),\qquad
 R(0)=1,\ R(1)=2,\ R(t)=2t-1\ (t\ge2).}\tag{PRD}
$$

It is not required that f be a letter, nor that G be a short-pair graph; nor is it required that the automaton be strongly connected or synchronizing.
Here, f must represent an actual transformation; the length in the lower bound target is still calculated based on the original letter.

Proof: Let the set of output states be U=Qf, with size n−c. As long as a maximum independent set s- is maintained, the independence of the induced graph G[U] will still be s, and the vertex cover number will be |U|−s=m−c.
All images of the rows that are preserved lie within the row space of the maximum independent set G[U], and their rank is at most R(m−c).
t≥2 uses the proven upper bound on the rank of the largest independent set; t=1 involves at most two largest independent sets; t=0 only includes U itself. The dimension of the null space of the transformation matrix T_f is c. Therefore, the dimension of the input subspace is at most equal to the dimension of the image space plus c, resulting in (PRD).

If m≥5 and $d_f\ge2m-3$, then (PRD) is forced.

$$
 \boxed{c\le2.}\tag{PRD2}
$$

Indeed, when 3≤c≤m−2, the value on the right side is 2m−c−1≤2m−4; when c=m−1 or m, the value on the right side is always m+1<2m−3. This conclusion does not rely on any restrictions related to h≥6 or the target length ≥14.
When c=2 holds, then d_f=2m−3 must also hold; for example, when the row rank is 2m−5, the row rank of the maximum independent set of G[Qf] is also equal to 2m−5. By classifying the cases where the equality holds for the maximal rank of the vertex cover number m−2≥3, we obtain

$$
 \boxed{G[Qf]=C_{2m-5}\ \text{ plus isolates }.}\tag{PRD3}
$$

Here, the equality holds for the rank of all output rows; the two kernels of the input rows are both located within their respective row spaces.
(PRD3) does not prevent Qf from being closed with respect to other letters; therefore, this induced odd cycle cannot be directly regarded as a smaller synchronizing automaton, and the odd-cycle compression theorem cannot be applied unconditionally in this case.

For example, for a submaximal rank branch with codimension five, it is required that the rank of each letter be at least seven; therefore, the corank of any singular letter can be at most two. When the corank is two, the short-pair graph induced on its image must be C5 together with an isolated vertex.
If the codimension is four and the rank required to be maintained is five, then a corank of three is allowed. (PRD) only provides a value of five; therefore, it is essential not to mistakenly delete this boundary.

**Short-word version.** Let the synchronizing automaton have n≥2m, |S|=n−m, τ(P_h)=m, and c(S)≥h+2m−a. If the positive integers a and ell satisfy m≥a+ell+2, then for each actual word u of length ell, the corank δ(u) satisfies

$$
 \boxed{\delta(u)\le a+\ell-1.}\tag{PRD4}
$$

When equality holds, the induced subgraph of the short-pair graph on its image must be

$$
 \boxed{P_h[Qu]=C_{2m-2\delta(u)-1}\ \text{ plus isolates }.}\tag{PRD5}
$$

Proof: All images of length ≤2m−a−1 are the maximum independent sets of P_h. Images of length ≤2m−a−ell−1 form at least 2m−a−ell dimensions, and adding u to each such image still places it within the same family, hence d_u≥2m−a−ell. If δ≥m−1 and (PRD) only allow d_u≤m+1, this contradicts m≥a+ell+2; otherwise, (PRD) yields 2m−a−ell≤2m−δ−1, that is, (PRD4). When equality holds, the row rank of the image must also reach the maximum value 2(m−δ)−1 of the vertex cover number m−δ. Classification based on m−δ≥3 and cycles with maximum rank leads to (PRD5).

This directly links the short word length with compression delay and actual corank, without the need for exhaustive search of word lengths or n.
`check_rank_descent.py` Furthermore, for graphs consisting of 71 independent vertices with at least two vertices each, between 2 and 4, together with all their 16321 possible transformations, precise rational number row-rank checks are used to verify (PRD); among these, 6368 of the graphs maintain a non-empty domain.
This includes the cases where the vertex cover number is zero or one; it does not constitute a proof in itself.

The letter closure property of the induced subgraph has not yet been established; therefore, it represents a strict structural constraint necessary for further progress, rather than a precise formula for the complete Problem 4.

## Verification sources

- [check_rank_descent.py](../scripts/problem4/check_rank_descent.py)
