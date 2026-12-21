---
id: T-REACHABLE-COLLAPSE
status: proved
statement: "For reachable S and m≥1 in slack collapse a strongly connected synchronizing model with reachable initial set and min(r,m+J) marks preserves m,q and ac with an unrestricted alphabet."
requires: [T-SYNC-COLLAPSE]
---

# Preserving initial reachability with m + J protected states

[Route](main-protection.md) · Uses [T-SYNC-COLLAPSE](thm-sync-collapse.md)

<a id="problem4-reachable-slack-collapse"></a>

**Analytic proof.** Further assume m≥1 and that the original S is reachable. Take $r_* = \min(r,m+J)$. There exists an automaton that is strongly connected, synchronizing, and S* -reachable, satisfying

$$
\boxed{n_*=q+r_*,\quad |S_*|=d+r_*,\quad |A_*|=r_*,\quad
\operatorname{ac}(S_*,A_*)=\operatorname{ac}(S,A).}\tag{PSC10}
$$

It still does not maintain binary property. When r*=r is chosen, the original model is retained; otherwise, when r*=m+J>J is chosen, all independent protection rearrangement versions and pure protection permutations in (PSC9) are used. As a result, synchronization, strongly connectedness, and exactness ac are guaranteed. What remains to be proved is that S* is reachable.

Take the original arrival word v and set Qv=S. For each prefix, write the current image as R=P∪T, where P=R∩A and T=R∩U are defined accordingly, and let $a=|A\setminus P|$ be determined in this way. The size of all prefix images is at least |S|=n−m, hence 0≤a≤m holds. By induction, construct a new image R* such that its external part has the same name as T, and exactly a new protected states are missing. The initial values of Q and Q* satisfy this condition.

For the next original letter f, let $j=|f(A)\setminus A|\le J$ be such that exactly e of the original protected inputs with external exits belong to P. Reorder the protected inputs of the new letters so that these e designated outputs are supplied by the currently available new protected inputs, while the remaining j−e designated outputs are supplied by the currently missing new protected inputs.
This is feasible because

$$
e\le j\le J\le r_*-a,\qquad j-e\le a.
$$

Therefore, the external images on both sides are exactly the same. Let b represent the number of external entrance groups that are hit by the current external set T; it is equal to the number of different protected outputs supplied by the external input. Since the protected inputs do not collide with the external inputs, after applying f, the original number of protected images becomes r−a−e+b, and the new number of protected images becomes r*−a−e+b. The number of protected states missing on both sides remains the same, which is a+e−b.
An independent rearrangement of the outputs allows for arbitrary placement of these protected identities without affecting the inductive conditions in the subsequent steps.

When the word v terminates, its original image is S⊇A, hence a=0; the new image is exactly $A_*\cup(S\setminus A)=S_*$.
This provides an arrival word lift of the same length as v, thereby proving (PSC10).
Here, the corank of all prefixes of the arriving word is at most m; this step must not be mistakenly applied to any intermediate subset.

The same construction also allows**enlarge** Protection blocks: Any specified r*≥m+J can be used; there is no requirement for r*≤r. The proof regarding word-by-word security and the avoidance of using the full state set does not depend on r*, and this approach results in a smaller complexity compared to r. When performing word-level optimization, only r*−a≥J is used; for ensuring synchronization, only r*>J is required.
Therefore, it is not only possible to contract the set to at most m+k+1, but also to unify all the original r elements into the same $M=m+k+1$.

Combining J≤k+1, we obtain a finite protection size reduction approach for problems involving original extremals:

$$
\boxed{r_*\le m+k+1.}
$$

For fixed m,q,L ( m≥1, L≥m+3, k=q−L≥0 ), there exists a strict threshold equivalence:

$$
\boxed{\exists r\ge1:\ F(q+r,q-m+r,r)\ge L
\iff F(q+M,q-m+M,M)\ge L,\quad M=m+k+1.}\tag{PSC11}
$$

For forward use, the above unified protection size construction is applied; for reverse use, r=M is directly taken.
In this comparison, synchronization and reachability are maintained, so it is possible to directly use the extreme values F of any alphabet from the original problem.
It cannot be concluded from this that the output represents a binary model, nor can it be asserted in reverse that the extreme values of each r are identical.
In the remaining domains where q=13 and L=12 are present and J=1 has been obtained from (S1.2), any candidate for r can be reduced to a candidate for the original problem representing r*≤5; however, a smaller model of r''≤2 may ensure synchronization but still potentially result in the loss of initial set reachability.
Using the stronger uniform value five of J=1, it is also possible to equate the question of whether any r on this boundary satisfies the twelve-step criterion with the question of whether a single original parameter point F(18,14,5) equals twelve. This is still a reduction, not an exclusion of that point.
The following neutral steps further reduce the unified protection size from five to four.
