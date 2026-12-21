---
id: T-DENSE-EXTREMA
status: computer-assisted
statement: "For 1≤r<n−m and m=3,4,5 one has F_bin(n,n−m,r)=F(n,n−m,r)=min(n−r,B_m) with B_3=9, B_4=11, B_5=14."
requires: [T-ZERO-THROUGH-THREE, T-FOUR-EXACT, T-FIVE-EXACT]
---

# Dense-image extrema and the scope of their certificates

[Route](main-problem4.md) · Uses [T-ZERO-THROUGH-THREE](thm-zero-through-three.md), [T-FOUR-EXACT](thm-four-exact.md), [T-FIVE-EXACT](thm-five-exact.md)

<a id="problem4-paper-synthesis"></a>

The [paper](../papers/problem4/main.tex) joins the full binary construction to the short-pair reductions, finite exclusions and the analytic exclusion of the only surviving relaxation at codimensions four and five. Its appendix proves the first two cardinality faces and the cofinal construction, including reaching and reset words and the $M=2g$ boundary. It outlines the full-cycle formula, exit sparsification for the full safe family and the open conjecture. The historical investigations have separate dependencies.

| Part | Scope | Proof |
|---|---|---|
| Matching lower bound | The first faces and the cofinal construction cover $q\le2m+1$. For $q\ge2m+2$ the two-block construction gives $\min(q,3m-1)$. | [Faces](thm-first-faces.md#direct-attack-avoid-compress-sharp-faces), [cofinal family](thm-cofinal.md#problem4-cofinal-proof), [two-block potential](thm-two-block.md#problem4-two-block-proof) |
| Codimension four | In $P_7$ there are 91 four-cover cores, 117 three-cover graph types and 10,142 named domains. Pure compression takes at most eleven steps for $n\ge11$. | [Split](thm-seventh-layer.md#problem4-twelve-seventh-layer), [domains](calc-four-domains.md#problem4-twelve-finite-domains), [exclusion](thm-four-exact.md#problem4-four-exact-eleven) |
| Codimension five | In $P_9$ there are 2,294 five-cover cores. In the four-cover case there are 3,595 domains on eleven points and 3,206,988 dynamic domains on five to ten points. | [Split](calc-nine-cover.md#problem4-five-fifteen-domains), [eleven points](calc-eleven-exclusion.md#problem4-five-fifteen-eleven-excluded), [exact result](thm-five-exact.md#problem4-five-exact-fourteen) |
| Surviving relaxation | Two intersecting three-point row covers on $K_{4,4}$ force all letters to preserve an external pair, contradicting synchronization. | [Intersecting covers](lem-multipartite-overlap.md#problem4-multipartite-overlap-exclusion) |
| Small orders | Use $\operatorname{ac}\le q$. Binary examples match the unrestricted bound. The general case $m\ge6,\ q\ge3m$ remains open. | [Linear conjecture](goal-linear.md#problem4-linear-codimension-conjecture) |

## What the computation establishes

The paper revision checked the final progress, `COMPLETE` parameters and sole `SURVIVOR` line in the existing local transcript `111.txt`. The total was $3\,245\,386-38\,398=3\,206\,988$ domains. The run completed 3,206,988 of 3,206,988, with `cumulative_joint=1` in 22,923.697 seconds, without sampling or restrictions on row count, core ID, domain ID or omission type.

The 72 interval transcripts for cover number five jointly cover exactly $0,\ldots,2293$. The final 26-domain component on eleven vertices and the earlier 1,201-domain matching component both have normal completion summaries. The other components retain the coverage recorded in their respective theorems. The revision neither reran the full enumeration nor recovered every earlier log.

Completion records establish the scope of an execution. The original runs retained no independently checkable per-domain UNSAT traces. The proof depends on the reduction, exhaustive generators, implementation of necessary conditions and solver decisions. Alternate generation orders, direct traversal of small domains and positive controls from actual automata reduce implementation risk. Shared predicates and solvers limit their independence. There is no claim of Lean formalization or independent end-to-end recomputation.

The final large run used the earlier relaxation **before** the external-pair entrance test. Its 3,206,987 negative results together with the analytic exclusion of the surviving domain suffice. The full domain has no recorded rerun with the stronger predicate. The paper and nodes give input domains, necessity arguments, precise counts and [reproduction instructions](../docs/RUNNING.md). Raw logs, inventories and binaries stay outside Git. Reading and compiling the paper require no new computation or certificate package.
