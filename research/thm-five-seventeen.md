---
id: T-FIVE-SEVENTEEN
status: computer-assisted
statement: "In strongly connected synchronizing n≥11 every (n−5)-set compresses within 17."
requires: [L-EIGHTEEN-CORES, L-OUTPUT-HOLES]
---

# Seventeen steps at codimension five

[Route](main-five.md) · Uses [L-EIGHTEEN-CORES](lem-eighteen-cores.md), [L-OUTPUT-HOLES](lem-output-holes.md)

**Later result.** See [the exact codimension-five theorem](thm-five-exact.md) for the final bound. The domain below is an intermediate step.

<a id="problem4-five-global-seventeen"></a>

**Computational auxiliary theorem; all valid parameters, any finite alphabet.** For the strongly connected synchronizing automaton of n≥11, each set (n−5)- satisfies c(S)≤17; there is no requirement that the initial set be reachable.
therefore

$$
 \boxed{F_{\rm bin}(n,n-5,r)\le F(n,n-5,r)\le\min\{n-r,17\}.}\tag{G17}
$$

Assume the contrapositive c(S)≥18. The above analytic reduction and the construction of the complete geng graph ensure that the non-isolated parts of P₁₁ are restricted to all 257 type kernels; there exist no untreated larger state supports or alphabet size branches.
Each actual letter maintains a subfamily of rank six, with a corank at most three, and the number of elements spanning these subfamilies is at most N−5.
The holomorphic power constraint and the capacity of the distance layer are necessary conditions for the proofs in the first two sections. Since the single-step generation domain completely contains the projections of each actual letter on these data, the actual row exit distance and the actual point-to-point distance must constitute a joint vector belonging to the same compatible letter set.

**Complete dynamic checking.** During a unified execution, coverage specification number 0–256 was applied, and the same full-image power filtering and layer capacity pruning techniques were used in all cases. As a result, 40 joint vectors were obtained; after applying the kernel exit filtering, all these values became zero.
At 8 or 9 o'clock, the tight core does not have a joint vector before exiting the filtering process; the non-zero terms at 7 o'clock are as follows:

| specification number | kernel mask | joint vector | After the necessary condition for strongly connectedness... |
|---:|---:|---:|---:|
| 2 | 521588 | 8 | 0 |
| 3 | 908849 | 4 | 0 |
| 8 | 1834257 | 4 | 0 |
| 9 | 1879474 | 2 | 0 |
| 10 | 2059116 | 2 | 0 |
| 11 | 2060108 | 8 | 0 |
| 12 | 2063017 | 8 | 0 |
| 14 | 2081266 | 4 | 0 |

All kernels that possess a joint vector are proper subsets of ( N=7<n ); the existence of arrows between compatible letters that do not form an empty set disjoint from the kernel violates the property of strongly connectedness. Failing to consider enclosing the entire Q as a contradiction is also considered an omission.
The unified execution proceeded smoothly and completed in 26.665 seconds. The previous partitioned executions were merely exploratory in nature; the final conclusion was based on this complete 257 -type execution, which did not require the use of dynamically concatenated prefixes due to interruptions.

**A comparison of the generation of two complete sets of letters.** The main method first enumerates the group kernels and then assigns the kernel blocks in a one-to-one manner to the output.
The independent method assigns an output directly to each original input. It permits collisions exactly within cliques. It accumulates actual partial images row by row without enumerating kernel partitions, pruning only for necessary target containment and attainable preserved row rank.
Both methods cover all the transition numbers 0, … ,N−5 (including the upper limit of four). For each category 257, the same complete signature is obtained, as well as the output arrows for each kernel input. These results are then compared with the time taken, which is 5.948 seconds.
Both share the precise row rank table and the necessary filtering for power of full images; however, they are not referred to as two independent rank algorithms.
In single-step representation, the auxiliary input and output labels are still normalized separately, and no composition is performed except for the full-image gap operation for which there is an analytic proof.

The point-to-point distance is verified using both interval propagation and variable-by-variable assignment methods. The latter method preferentially assigns values to the edges that contain the most letters in the first and last layers of the domain, merely changing the order of the variables without deleting any values.
Kernels with positive joint vectors also yield the same count twice. Furthermore, within all 257 classes, all permissible mappings with a maximum cross-over of two are restored to a specific common state. This process is applied six times directly to each output identity injection, and compared item by item with the finite-gap filtering method; all results match, taking less than 2.835 seconds. The time required for cases with larger cross-over numbers depends on the analytic proof involving full-image gaps and has not been included in this explicit identity control calculation.

Since c(S)≥18 is excluded above, when n≥11 holds, then C₅≤17 also holds. The original avoid-or-compress problem related to n≤10 satisfies q=n−r≤9, and the original bound ac≤q complements (G17); however, it should be noted that the supplementation of this small aspect of n does not constitute the same pure compression theorem. The upper bound mentioned is merely a computational auxiliary conclusion and has not undergone formalization in the form of Lean nor external peer review.

The unified two-part construction still provides a lower bound for min(q,14); q≤14 already has a matching upper bound, q.
Using only the intermediate bounds in this section, q=15 is still within [14,15], and q≥17 is within [14,17].
Subsequently, [complete fifteen-step elimination](thm-five-exact.md#problem4-five-exact-fourteen) has closed all parameters with codimension five.
No instance with a value of seventeen has been constructed, nor has the entire Problem 4 process been completed.
