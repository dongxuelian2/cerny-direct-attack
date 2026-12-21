---
id: T-SEVENTH-LAYER
status: computer-assisted
statement: "For strongly connected synchronizing n≥9, τ(P₇)≥4 forces c(S)≤11 for every (n−4)-set."
requires: [T-FOUR-COVER, L-PEELING]
---

# The layer-seven cover split for a twelve-step candidate

[Route](main-four.md) · Uses [T-FOUR-COVER](thm-four-cover.md), [L-PEELING](lem-peeling.md)

**Later result.** The [exact codimension-four theorem](thm-four-exact.md) gives the final bound. The reduction below has its own hypotheses.

<a id="problem4-twelve-seventh-layer"></a>

**Theorem on Computational Auxiliary Conditions.** When strongly connected synchronization, n≥9, and |S|=n−4 are applied,

$$
 \boxed{\tau(P_7)\ge4\ \Longrightarrow\ c(S)\le11.}\tag{T12a}
$$

Assume for contradiction that c(S)≥12. In fact, all images of length ≤4 are the tight core of P₇, and their union is equal to Q.
The same paper-based reduction as that for (G13a) yields non-isolated support for ≤8, the maximum row rank of the independent set ≥5, the maximum degree ≤4, and 7≤|P₇|≤10; in addition, there is a corank of letter positions ≤2, ensuring that at least one subfamily with rank four is retained, resulting in an isolated vertex count of ≤N−5. Here, only the case of seven layers and its complete set of edge numbers are considered; the results for eight layers are not directly extended to the seven-layer case.

The complete graph domain of `compression_fourteen_cores.cpp --layer 7` is:

| N | labelled graph within the degree bound | qualified label graph | isomorphism class |
|---:|---:|---:|---:|
| 5 | 176 | 1 | 1 |
| 6 | 17221 | 3555 | 17 |
| 7 | 751866 | 140220 | 47 |
| 8 | 19311099 | 540960 | 26 |

A total of 20080362 graphs within the degree bound were examined, resulting in 91 different categories; the size of the largest independent set families ranged from five to nine.
The independent graph generator for fixed-four-point cover, the two sets of complete binary letter generators, and the two sets of algorithms for checking common distances all yield identical results. 152 common distance vectors are all excluded by the true-core exit conditions. n≥9 ensures that these at most eight-point kernels are all true subsets; in this case, the concept of “the entire Q being closed” is not utilized to handle n=8.
A complete run with all controls takes 241.959 seconds. The original eight-state h=2 positive controls still retain 2554 common vectors and 1112 vectors that satisfy the kernel exit condition.

Therefore, the twelve-step candidate for n≥11 must satisfy the following conditions

$$
 \boxed{\tau(P_6)=\tau(P_7)=3,\quad8\le C_3\le9,\quad\tau(P_9)=4.}\tag{T12b}
$$

The first equation is expressed using C₂≤6 and (T12a); the second set of boundaries is defined by (SCT1); finally, C₃≤9 and S are obtained independently within P₉. In particular, it cannot be assumed that C₃=8 holds, nor that the maximum set of each P₇ can be removed from the family of maximum sets by a single letter; the possibility of C₃=9 requires the use of actual binary prefixes.

```sh
python3 run.py script scripts/problem4/compression_fourteen_cores.cpp 4 --layer 7 --actions --control
```

## Verification sources

- [compression_fourteen_cores.cpp](../scripts/problem4/compression_fourteen_cores.cpp)
