---
id: T-PROTECTED-COVER
status: proved
statement: "For a synchronizing DFA with ∅≠A⊊S, m=n−|S| and A independent in P_h, h≥0, if the minimum cover avoiding A has size m then ac(S,A)≤h+R*(m−|N(A)|), with R*(0)=1,R*(1)=2,R*(u)=2u−1 for u≥2."
requires: [L-COMPONENT-RANKS]
---

# Effective codimension and exit at a saturated protected cover

[Route](main-transversals.md) · Uses [L-COMPONENT-RANKS](lem-component-ranks.md)

<a id="problem4-protected-cover-saturation"></a>

**Theorem of Paper-based Conditions; Synchronization Alone is Sufficient.** Let the synchronizing automaton n be in state DFA, and let A⊊S⊆Q, s=|S|≥2, m=n−s, h be any non-negative integers, as well as G=P_h. If A contains the edge G, then ac(S,A)≤h already exists.
Given that A is independent of G, the following definition is established

$$
 \tau_A(G)=\min\{|C|:C\text{ covers }G,\ C\cap A=\varnothing\}.
$$

Let N=N_G(A), d=|N|, R=Q\(A∪N) be such sets. Each of these coverings must include all elements of N; thus, it is only necessary to cover G[R] in the remaining cases. Therefore

$$
 \tau_A(G)=d+\tau(G[R]).                                        \tag{PC1}
$$

If τ_A(G)>m, then it is impossible for S to be independent within G; therefore, ac(S,A)≤h.
If τ_A(G)=m, then let μ=m−d≥0 be defined as

$$
 R_*(0)=1,\qquad R_*(1)=2,\qquad R_*(u)=2u-1\quad(u\ge2).
$$

then

$$
 \boxed{\operatorname{ac}(S,A)\le h+R_*(\mu).}                   \tag{PC2}
$$

Proof: All independent s- sets containing A are exactly equal to A∪I, where I ranges over the maximum independent set of G[R].
Their sizes are s−|A|>0, and the remaining vertex cover number is μ. The A coordinates can be determined by dividing the sum of these remaining coordinates by s−|A|; therefore, the characteristic row rank d_A of the entire family over the rational numbers (equivalently, the real numbers) is equal to the row rank of the family of largest independent sets. According to the existing theorem about largest independent sets, d_A≤R_*(μ).
For μ=0, the time family must be unique; for μ=1, two values must be used instead of one.

If ac(S,A)>h+d_A, then for each |w|≤d_A and Sw, A is still contained within them, with a cardinality of s, and they are independent within G; otherwise, adding at most h more letters will allow compression. Therefore, the actual orbital space V_j=span{χ_S M_w:|w|≤j} still belongs to the aforementioned d_A -dimensional space W when j=d_A is considered.
However, each vector x of W satisfies the condition

$$
 \sum_{q\in Q}x_q=sx_a\qquad(a\in A).
$$

Any reset of the last row to s e_z violates this condition: when z∉A, the right-hand side is zero; when z∈A, at least one protected coordinate makes the right-hand side equal to s², which is different from the left-hand side s. If V_j=V_{j+1} is performed before entering W, all original letters will remain within this space, and subsequent resets of the last row must also fall within W, which leads to a contradiction. Therefore, if the dimension increases strictly at each layer starting from one-dimensional V₀, then dim V_{d_A}≥d_A+1 would contradict the dimension of W. This proves the necessity of a more refined ac≤h+d_A, and thus leads to the conclusion of (PC2).
The proof does not require that the orbits span the entire R^n, nor does it require that the structure be strongly connected, semi-dense, or S -reachable.

[Theorem on Binary Letter Exit for the Second Time](thm-quadratic-exit.md#problem4-quadratic-exit-sparsification) is also assigned to ρ_A≤min{|D_A|,R_*(μ)(R_*(μ)+1)/2} within the same row family. The effective codimension here is determined by the protection conditions; it is also possible for τ(G)<m to take on the value of τ_A(G)=m.

**The relationship with the main gap.** It has been stated in [Short-pair isolation of protected states](lem-entry-fibre.md#problem4-entry-fiber-flag--protected-pair-isolation) that in a strongly connected automaton, if ac(S,A)≥L and h≤L−m−1 hold, then all elements of A are isolated vertices with respect to P_h. Since each state can be reached from S in at most m steps, if A has a partner that can be merged in h steps, reaching that partner first and then performing the merge can be completed within m+h<L steps.
Therefore, these earlier layers include d=0, τ_A=τ; (PC2) will not eliminate the original low vertex cover gap in this case.
When d>0 holds, the same direct argument already proves ac≤m+h; to obtain a numerically stronger new parameter bound, R_*(m−d)<m is required. This conditional theorem should not be taken as evidence that all low-coverage branches have been ruled out.

**Independent control.**`check_protected_cover_saturation.py` exhausts all ordered binary automata on two and three states and the four-state class with one fixed full cycle and any other transformation. Of 1,001 automata, 761 synchronize and 240 do not. All synchronizing inputs, including 315 lacking strong connectivity, were tested over all distinct P_h layers including P₀, all nonempty proper protection conditions and all saturated safe starting sets. All 15,338 cover identities, rational row ranks for 203 distinct families and 10,822 ordinary subset BFS checks of ac≤h+d_A passed.
μ=0,1,2 Both must be non-empty; 884 The subfamily check satisfies μ=1 and d_A=2, ensuring that the rank bound of this row cannot be mistakenly written as one. 48 The subfamily check meets τ(P_h)<τ_A(P_h)=m, and 6798 starting points reach the examined h+R_*(μ) bound. This number is precisely controlled by the defined small domain, without expanding the applicability of the analytic proof.

## Verification sources

- [check_protected_cover_saturation.py](../scripts/problem4/check_protected_cover_saturation.py)
