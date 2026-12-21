---
id: T-EIGHTH-LAYER
status: computer-assisted
statement: "For strongly connected synchronizing n≥8, τ(P₈)≥4 implies c(S)≤12 for all (n−4)-sets."
requires: [T-FOUR-THIRTEEN]
---

# A thirteen-step candidate needs a three-cover

[Route](main-four.md) · Uses [T-FOUR-THIRTEEN](thm-four-thirteen.md)

**Later result.** The [exact codimension-four theorem](thm-four-exact.md) gives the final bound. The reduction below has its own hypotheses.

<a id="problem4-thirteen-low-cover-reduction"></a>

**Theorem on Computational Auxiliary Conditions.** Assume that the automaton is strongly connected and synchronized, and n≥8 ⊆ |S|=n−4.
then

$$
\boxed{\tau(P_8)\ge4\quad\Longrightarrow\quad c(S)\le12.}\tag{G13a}
$$

Prove the contrapositive of c(S)≥13. Since S is independent within P₈, the vertex cover number is exactly four. All actual images of length ≤4 are maximal independent sets, and their union is Q. The arguments from the previous section regarding the eight-point support bound, rank being at least five, corank of letters being at most two, and the derivation of the crossing number ≤N−5 all hold true. The short-pair graph separation method yields 8≤|P₈|≤10 and Δ≤4. Therefore, it is sufficient to modify the nine-layer point-pair distance domain from the previous section to an eight-layer one and allow the existence of eight edges; here, it is not assumed that all thirteen candidate steps satisfy the four-point coverage condition.

`compression_fourteen_cores.cpp --layer 8` Thoroughly check the following domains:

| N | labelled graph within the degree bound | labeled graph that satisfies all necessary conditions | isomorphism class | common distance vector | vector without a tight core closed set |
|---:|---:|---:|---:|---:|---:|
| 5 | 56 | 1 | 1 | 0 | 0 |
| 6 | 11056 | 3450 | 15 | 36 | 0 |
| 7 | 640101 | 126000 | 39 | 0 | 0 |
| 8 | 18163523 | 420000 | 19 | 0 | 0 |

There are 18814736 graphs within the degree bound, 549451 graphs with valid labeling, and 74 isomorphism classes; the size of the largest independent set families ranges from five to seven. The generators of independent graphs with fixed four-point cover, the two complete sets of binary letter generators, and the checks for common distances all passed successfully. 36 vectors only appear in the six-point core, and all compatible letter sets have non-empty closed sets in the core, which contradicts the strongly connected property of n≥8. For the eight-point core, there are no common distance vectors before the closed set condition is satisfied, so it is not possible to mistakenly use the entire set Q for closure in case of n=8. The actual eight-state h=2 system under positive control still retains 2554 common vectors and 1112 vectors that satisfy the exit condition through the core.
One complete run with all controls took 179.052 seconds. This proves (G13a) over the full domain, with no alphabet restriction or sampling at a fixed n.

Combining (G13), the codimension-two-six-step boundary, and (SCT1), any thirteen-step candidate must satisfy the following conditions.

$$
\boxed{c(S)=13\ \Longrightarrow\
 \tau(P_6)=\tau(P_7)=\tau(P_8)=3,\quad C_3=9.}\tag{G13b}
$$

Because C₂≤6 determines τ(P₆)≥3, and (G13a) determines τ(P₈)≤3; monotonicity is used to fill in the intermediate layers.
C₃≤9, and τ(P₈)=3 further provides C₃>8. Within the same automaton, there must exist an independent set (n−3)- that requires exactly nine steps of compression. The following section presents nine lower bound values supporting this low vertex cover branch; this branch is not excluded by this table, and it will be further discussed in [Complete verification of the common safe family](thm-four-twelve.md#problem4-four-global-twelve).

```sh
python3 run.py script scripts/problem4/compression_fourteen_cores.cpp 4 --layer 8 --actions --control
```

## Verification sources

- [compression_fourteen_cores.cpp](../scripts/problem4/compression_fourteen_cores.cpp)
