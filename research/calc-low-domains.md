---
id: C-LOW-DOMAINS
status: computer-assisted
statement: "The eight-vertex support cutoff (LCS6) reduces the three-cover P₈ branch to 73 graph types and 1,988 named common safe domains."
requires: [T-NINE-STAR, L-PERSISTENT-HOLES, L-COMMON-DOMAIN]
---

# Naming the common safe domain on at most eight core vertices

[Route](main-four.md) · Uses [T-NINE-STAR](thm-nine-star.md), [L-PERSISTENT-HOLES](lem-persistent-holes.md), [L-COMMON-DOMAIN](lem-common-domain.md)

**Later result.** The [exact codimension-four theorem](thm-four-exact.md) gives the final bound. The reduction below has its own hypotheses.

<a id="problem4-low-cover-finite-domains"></a>

**The reduction of complete finite graph domains and sets does not necessarily exclude the possibility of automaton theory.** Under (LCS6), the core of P₈ satisfies

$$
 5\le N\le8,\quad8\le|E|\le10,\quad\Delta\le4,\quad
 \alpha=N-3,
$$

Moreover, each core point belongs to an independent set of size at least N−4. The lower bound on the number of edges is derived from the fact that the short-pair graph cannot stop growing prematurely; the upper bound and degree bounds are obtained from the short-pair separation of L=13 and h=8.
For `low_cover_core_domains.cpp`, fix three points for coverage, and then traverse all the graphs in the complement of the coverage set that have no edges;
Every graph with a vertex cover number of three can be re-labeled to belong to this domain. The actual complete result is as follows:

| N | complete bit mask domain of fixed coverage | qualified label graph | isomorphism class |
|---:|---:|---:|---:|
| 5 | 512 | 10 | 3 |
| 6 | 4096 | 487 | 23 |
| 7 | 32768 | 2526 | 36 |
| 8 | 262144 | 1740 | 11 |

There are 73 classes in total; each class contains |ℳ|≤2 and |ℬ|+2|ℳ|≤6 elements. Thus, (LCS7) and (LCS8) together determine 4≤|D|≤6, and the continuous omission of the isolated vertex label set Z satisfies |Z|≤2. Among these seven core elements, two categories can be identified.
|ℬ|+2|ℳ|=3 has been excluded due to rank(D)≥4; the remaining 71 categories still require actual letter checks.
The statement “at most two maximal sets” here is specific to this complete finite graph domain and does not hold for arbitrary graphs in general.

**Apply the compatibility closure operation twice more to the common safe family.** Given the candidate D, ensure that H_D contains exactly those point pairs that never appear in the same D row at all named points. Since each edge of P₉ cannot appear in the D row, P₈⊆P₉⊆H_D. Therefore, D must precisely be the independent set family of H_D with respect to the k points, and H_D cannot still contain the independent set of k+1 points; otherwise, these sets would also be independent within P₉, which contradicts the fact that D is their largest independent set. This condition is necessary; it does not imply that H_D is necessarily equal to P₉ or that it can be represented by letters.

The program first generates the complete set using the wider upper bound |Z|≤2|ℳ|≤4 of (LCS7): each maximum kernel corresponds to at most two deleted rows. Then, rows are selected from ℬ to determine whether different maximum kernels omit the same isolated vertex. Next, the row rank ≥4, the deficiency of at most one element, the closure of H_D, and the size of the maximum set are checked.
If the unnamed J\Z is non-empty, all rows of D contain it; their member columns are identical, so this common feature is sufficient to satisfy the set family conditions for this section. We consider both cases where J\Z is empty and non-empty, with the former requiring an actual n=N+|Z|≥8 as well. This common feature is only used for checking the static member columns and the set family conditions, and cannot be directly used as a state of the composite automaton.

This complete domain generates 15303 candidate names that meet the preliminary conditions, among which 3977 of them pass the closure operation defined by H_D; after merging all the automorphisms of the kernel graph and the permutations induced by the labels of the isolated vertices, 1988 domains are obtained.
In fact, all the surviving domains satisfy |Z|≤2, which is consistent with the previous analytic proof regarding rank. The independent generators directly select all four to six row families at the zero to four isolated vertices named respectively, and then calculate the closures point by point; the resulting orbit sets for these complete domains are identical in each case. When comparing these graphs with the graphs formed by all five or six points, the isomorphism classes are exactly the same. The rank is determined by performing elimination modulo 1009; since the matrices have at most six rows, the Hadamard upper bound ≤6³=216<1009 for any zero-one submatrix ensures that this is a precise rational rank determination.

```sh
python3 run.py script scripts/problem4/low_cover_core_domains.cpp --domains --control
```

This reduces all thirteen-step candidates for n to a family of sets with finite names.**The 1988 domains were not treated as 1988 automata.** The kernel that must retain the actual letters, the distance between pairs of points, the exit distances of these sets, and the single-step input/output of the common isolated vertex are all necessary to perform global exclusion or obtain a true lower bound.

## Verification sources

- [low_cover_core_domains.cpp](../scripts/problem4/low_cover_core_domains.cpp)
