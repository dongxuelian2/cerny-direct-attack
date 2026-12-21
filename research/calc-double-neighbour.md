---
id: C-DOUBLE-NEIGHBOUR
status: computer-assisted
statement: "Among the 1,048,490 static domains, the entry test excludes 1,111. For the 468,030 domains omitting exactly one state v the surviving candidates have ≤1 P₁₀-neighbour of v in the common intersection."
requires: [C-CLOSED-FAMILIES, L-EXIT-PREIMAGES, L-ENTRY-DEGREE]
---

# Excluding the double common neighbour at sixteen steps

[Route](main-five.md) · Uses [C-CLOSED-FAMILIES](calc-closed-families.md), [L-EXIT-PREIMAGES](lem-exit-preimages.md), [L-ENTRY-DEGREE](lem-entry-degree.md)

<a id="problem4-five-double-neighbor-exclusion"></a>
This represents a reduction based on analytic proof, combined with the exclusion of all complete finite fields, yet it still does not cover all sixteen possible candidate exclusions. For all 1048490 fields mentioned above, (ENT) exclusions result in 1111 fields being excluded; among 468030 fields, exactly one state v is missed, which makes (SRU) and (SEP) applicable in this case.
The complete result is as follows:

| Number of common neighbors in the earlier layer of v p | true support domain | (SEP) Exclude |
|---:|---:|---:|
| 0 | 255113 | 2438 |
| 1 | 176199 | 8136 |
| 2 | 36718 | 35971 |

A total of 4502 cases were excluded by using the pointwise reachable closure method alone; after adding the pre-image clusters, an additional 46545 cases were excluded.
Recheck and exclude 34203 p=2 domains based on the cross-cutting separation criterion; these have already been included in the aforementioned exclusions.
The combination of the entrance conditions and these exit conditions collectively excludes this possibility.**field 47655** The overlapping counts were not added together.
During the complete static execution, all 4143 earlier-layer graphs were still traversed, taking a total of 10.014 seconds.

Only p=2 remains**747 domains** For its variable part B, all have seven elements and a row rank of six.
The largest complement graph H_D[B], defined by the property that its elements “never appear together” (not necessarily called the actual graph P₁₁[B] ), can assume the following four shapes: C₅ does not intersect with the edge uv (domain 2 ); v is adjacent to a point on another cycle (domain 55 ); it connects two non-adjacent cycle vertices (domain 207 ); or it connects three cycle vertices that together form only one cycle edge (domain 483 ). This classification is a complete result for finite domains; however, these four cases have not been generalized into a general theorem for codimension.

`five_double_neighbor_actions.cpp` Regenerate these 747 domains from the source code and number them in the determined order: 0, … ,746. For each domain, list all the necessary projections of the individual letters: there are dozens of names, and κ≤10−τ(G)=6 common isolated vertices are used to enter the naming process; the kernel blocks consist of G groups, with a corank of at most four.
For the last item, since the vertex cover number required for each kernel cluster is at least equal to its corank, τ(G)=4.
Each row of D behaves like an nearly maximal independent set of G; therefore, at most one isolated vertex of G is omitted.
Assigning outputs block by block and choosing the target of each row before matching kernel columns give exactly the same signatures and unions of state arrows. These complete generation orders share the kernel partitions and candidate target definitions. They are two enumerations of the same reduction. Here H−h=1,**none** The two-step square safety condition was incorrectly applied.

For the actual candidate, the exit distance of at least one row in the D row family is five or more, while the actual short-pair distance layers are 1, … ,10.
The common Bellman equation, the descending rank of safe rows, and the true naming kernel exit condition are all necessary requirements.
A complete run ended successfully, with vertex cover achieved.**747/747 domain** All letter comparisons have passed.
**zero-common-distance vector** In total, 29442 instances of row-distance pool closure pruning were triggered, taking 502.470 seconds.
For point-to-point distances, the CaDiCaL equivalent encoding is used; there is no separate notation for global interval propagation independent verification or the Lean formalization. For anonymous input and output, only a single-step signature is applied, without any illegal free composition.
Subsequently, (JEN) joint entrance filtering was enabled, and the same 747 domains along with the two letter sets were re-run to generate comparison results. Once again, the common zero vector and the 29442 times of row distance pruning were obtained, with the entire process taking 610.124 seconds.
This search runs in parallel with other searches, eliminating the need to compare the performance of filters twice and incur additional time delays.

The newly added twelve states Černý are controlled by G=P₈, the later layer P₉, with a codimension five; there are ten named points, two actually common isolated vertices, and six maximum rows in the later layer. The two possible orderings of the 133579 mappings result in the same 4117 signatures. Both the original letter and the arrows of the automaton are retained, and the entire process takes 0.219 seconds. The existing ten-state control scheme still retains all six common distance vectors.

Therefore, in any strongly connected synchronizing automaton consisting of n≥17 and c(S)≥16, if the maximum row family of P₁₁ omits a certain point v, then

$$
 \boxed{|N_{P_{10}}(v)\cap\bigcap D|\le1.}        \tag{DN5}
$$

As a result:**The remaining candidates for the ten naming points all have partial density matching variations.**.
If a=0, then |B|=10 and the independent number is five; if a=1, then (DN5) and |B|≤8 are forced to
For |B|=8 and p=1, the independent set size is four. Therefore, both categories possess perfect matching cross-cut partitions; in the latter category
The entire Saturation Safe Layer Theorem (SGT) also applies in this case. All candidates that do not involve such matching changes require at most nine naming points. This conclusion does not rule out the possibility of matching scenarios themselves.

After completely excluding the aforementioned entrance, exit, and the 747 domain, what remains is**1000088 static necessary domains**.
These domains have already been thoroughly and non-overlappingly checked dynamically according to the size of their earlier-layer tight cores, and all of them have been ruled out; see [global fifteen-step boundary](thm-five-fifteen.md#problem4-five-global-fifteen). The separate exclusion of single-point petal structures is an additional structural conclusion and does not overlap with the results of the dynamic checks. The complete issue in Problem 4 remains unresolved.

## Verification sources

- [five_double_neighbor_actions.cpp](../scripts/problem4/five_double_neighbor_actions.cpp)
