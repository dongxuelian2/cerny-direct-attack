---
id: L-ADJACENT-DEFECT
status: proved
statement: "For the worst pure compression time C_t over all (n−t)-sets, 0≤t≤n−2, one has C_t≤h iff τ(P_h)≥t+1."
requires: [D-SHORT-PAIRS]
---

# Adjacent codimensions and a fourteen-step bound at codimension four

[Route](main-four.md) · Uses [D-SHORT-PAIRS](def-short-pairs.md)

**Later result.** The [exact codimension-four theorem](thm-four-exact.md) gives the final bound. The reduction below has its own hypotheses.

<a id="problem4-compression-spectrum-cover-transfer"></a>

**Principle of paper-based transmission; numerical inferences serving as auxiliary proofs for computational verification.** Fix a synchronizing automaton and define it for 0≤t≤n−2.

$$
C_t=\max_{|R|=n-t}c(R).
$$

The maximum value here covers all subsets of the corresponding size; there is no requirement for reachability, nor are any protected states specified.
The definition of the short-pair graph immediately provides an exact equivalence.

$$
\boxed{C_t\le h\quad\Longleftrightarrow\quad
\alpha(P_h)\le n-t-1\quad\Longleftrightarrow\quad
\tau(P_h)\ge t+1.}\tag{SCT1}
$$

In fact, a certain R is compressible within step h if and only if R contains an edge P_h.
Quantization of all (n−t)- elements yields (SCT1). Therefore, any conditional theorem $\tau(P_h)\ge m\Rightarrow c(S)\le h+g$ that applies to this automaton can be used in the context of h=C_(m−1) to obtain C_m≤C_(m−1)+g, provided that h belongs to the effective layer domain of that conditional theorem.
This step uses a different auxiliary set of size n−m+1. It does not require the original S to be maximum independent.

**The unconditional upper bound for compression in cases where the codimension is four.** For the strongly connected synchronizing automaton of n≥8,

$$
\boxed{C_4\le14.}\tag{SCT2}
$$

Proof: Given [Theorem of Unified Compression for Codimension Three](thm-three-upper.md#problem4-codimension-three-upper-proof) and C₃≤9, it follows that (SCT1) implies τ(P₉)≥4. Substituting h=9 into (TC-3) from the previous section, any set (n−4)- can be compressed within step 9+5=14.
For the former conclusion, reference [A complete analytic proof of the trajectory rank](lem-prefix-growth.md#problem4-paper-dependency-reductions) is available; for the latter conclusion, the complete function check using an eight-core automaton is still employed.
Therefore, (SCT2) is a direct consequence of these established computational auxiliary theorems and cannot be regarded as an independent pure analytic upper bound.

For all legal m=4 parameters of Problem 4, they can be obtained again by originally avoiding or compressing the boundary.

$$
\boxed{F_{\rm bin}(n,n-4,r)\le F(n,n-4,r)
\le\min\{n-r,14\}.}\tag{SCT3}
$$

When n≥8, it is obtained from (SCT2); when n=6,7, n−r≤6 is sufficient, and the original bound is already adequate.
This is one step less than the original binary upper bound of fifteen for all q≥15; in the following section, fourteen more steps are eliminated, resulting in the current upper bound of thirteen steps. The upper bound does not require S to be reachable.

**More detailed adjacent codimension restrictions within the same automaton.** At n≥8, (TC-3) together with its case of h=1 are given.

$$
C_4\le
\begin{cases}
C_3+5,&C_3\ne2,\\
8,&C_3=2.
\end{cases}\tag{SCT4}
$$

In C₃=2, the coverage theorem is applied in h=3. This exception cannot be removed: The precise point-to-point distances for the eight-state automaton in the previous section are given in C₃=2 and C₄=8. Therefore, if there exists an instance of C₄=14, then C₃=9 must also exist.
If some S requires fourteen steps to achieve the desired state, then τ(P₈)=3, τ(P₉)=4, and there exists an (n−3)- that requires exactly nine steps for compression. Specifically, C₃=9 and (SCT1) together determine τ(P₈)≤3.
If τ(P₈)≥4 and (TC-3), then c(S)≤13 will be obtained; on the other hand, τ(P₈)≤2 will allow an independent set in graph (n−2)- to violate the six-step bound of Frankl–Pin with codimension two. τ(P₉)=4 is then independent of τ(P₉)≥4 and S within P₉. Therefore, the remaining fourteen candidate steps require that the same automaton simultaneously satisfy these two adjacent codimension bounds, rather than any arbitrary combination of two independent slow-set models.

The assumption n≥8 for pure compression matters. In the six-state Černý automaton the pair {0,3} costs exactly fifteen letters to compress, with m=4 and n=6. This is consistent with (SCT3) because avoidance may succeed earlier.
`check_short_pair_core_bounds.py` The above exceptions and small-scale spectra are reviewed by checking point-to-point relationships with BFS, ordinary subsets BFS, and direct vertex cover; these controls do not replace the two global dependencies specified in (SCT2).

## Verification sources

- [check_short_pair_core_bounds.py](../scripts/problem4/check_short_pair_core_bounds.py)
