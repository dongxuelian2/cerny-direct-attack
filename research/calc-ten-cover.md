---
id: C-TEN-COVER
status: computer-assisted
statement: "At defect five with n≥11 and candidate delay ≥16, τ(P₁₀) is four or five. The respective static reductions give 4,224 and 2,213 graph classes."
requires: [T-THREE-UPPER, L-LOW-COVER]
---

# The layer-ten cover split and all low-cover graphs

[Route](main-five.md) · Uses [T-THREE-UPPER](thm-three-upper.md), [L-LOW-COVER](lem-low-cover.md)

**Later result.** See [the exact codimension-five theorem](thm-five-exact.md) for the final bound. The domain below is an intermediate step.

<a id="problem4-five-sixteen-cover-split"></a>

Assume n≥11, |S|=n−5, c(S)≥16, C₃≤9, and S are independently given within P₁₀ to form τ(P₁₀)∈{4,5}. Both branches must be considered; it is not sufficient to merely reduce the exit threshold within the tight core of P₁₁ from the previous section.

If the actual image of τ(P₁₀)=5 with depth ≤5 is the maximum independent set, and its vertex cover number is Q with a row rank of at least six, then
Therefore, its non-isolated support lies between six and ten, with a degree at most five and the number of edges being at least ten. The same complete geng input stream is used to filter out 2213 categories: each N=6, … ,10 corresponds to categories 1, 58, 725, 1118, and 311 respectively, with the maximum number of categories being at most thirteen and the number of edges at most fifteen. The word length of the letters remains five, the length of each row family upon exit is at least six, and the number of crossings is at most N−6; the distance between pairs of points is changed to ten layers. For actual fifth powers, common isolated vertices must still be retained; for the first two powers, the corank can be at most three, and for all five powers, the corank can be at most four. It should be noted that the depth of the safety power here is five, and it must not be mistakenly changed to four just because the target length is reduced from seventeen to sixteen. `5 6 10` implements this condition domain.
The complete binary letter correspondence covers all 2213 classes, with the signatures and core arrows being identical in each case; this process takes 244.238 seconds. The verification of the actual identity powers of all small transition numbers is also successful, taking 131.792 seconds.
Unified `--sat-distances` ran normally, covering number 0–2212, taking 3164.267 seconds:
The entire set of permitted letters for the 5 class has violated the condition for true core exit; for the remaining cases, the joint distance check was completed, and it was found that both the final joint vector and the strongly connected vector were zero. Therefore**τ(P₁₀)=5 Complete exclusion of branches**.
This run shares one-letter generation and row distances with the earlier upper-bound-sixteen run. Pair distances use the provably equivalent SAT encoding. This step did not separately replay the interval pair algorithm over the full domain.
The conclusion is that analytic proof combined with complete finite exclusion holds: if c(S)≥16, then τ(P₁₀)=4.

If τ(P₁₀)=4 and (LCS2) provide a non-isolated support for N≤12, then the maximum degree is at most five. N=12 represents a case where (LCS1) has a positive defect equality hold: each of the four centers is connected to two private leaves, and any additional edges can be added between the centers.
P₁ is contained within P₁₀, hence each letter is injective onto its unique largest independent set; (LCS4) implies c(S)≤10+5=15, which is contradictory. Therefore, this branch must necessarily

$$
 5\le N\le11,\quad \tau(G)=4,\quad\Delta(G)\le5,\quad |E(G)|\ge10,
 \quad\text{ each vertex lies in an independent set of size at least }\alpha(G)-1. \tag{LC5}
$$

This is a paper-based reduction. The complete classification presented below refers to the graph domain (LC5), not the dynamic domain of the automaton.

**Complete generation of fixed cover.** Select any minimum four-point cover C; its complement I is independent.
After removing the isolated vertices, each point I has a non-empty neighborhood in C; it is sufficient to enumerate the fifteen possible multi-sets of non-empty neighborhoods, as well as the six possible edges within C. For each independent set X⊆C, let f(X)=|N_I(X)|−|X| and I be maximal if and only if all these sets f(X)≥0 are included; a center is in a near-maximal set if and only if it is covered by some independent set X belonging to f(X)≤1.
Therefore, for each presentation, it is only necessary to check the sixteen subsets of C, without the need to enumerate all the edges of the original graph.
Sorting by neighborhood type only removes duplicates of tags I, without omitting any isomorphic classes; finally, the existing precise normalization function is used to remove duplicates again. For N≤11, having 64 bit edges is sufficient, and this approach has not been used in the twelve-point graph case.

The complete execution of `scripts/problem4/low_cover_five_cores.cpp` processed multiple sets of 112939 neighborhoods and 7228096 central graphs; 129617 of them met the requirements, resulting in 4224 isomorphic classes.
For each case, directly recalculate the independent set size, near-maximum vertex cover number, and the values in the following table using all subsets of the original vertices:

| N | isomorphism class | The maximum value of the maximum number of sets M | The maximum value of the number of non-extending near-maximal sets B |
|---:|---:|---:|---:|
| 5 | 1 | 5 | 0 |
| 6 | 22 | 5 | 4 |
| 7 | 359 | 5 | 8 |
| 8 | 1578 | 5 | 9 |
| 9 | 1671 | 5 | 9 |
| 10 | 512 | 4 | 8 |
| 11 | 81 | 2 | 6 |
| total amount | 4224 | 5 | 9 |

“Non-extension” refers to an independent set that is smaller than α−1 but does not belong to any maximum set. For the complete small-domain case, by directly enumerating all 33792 labeled graphs with five or six vertices, the same 23 class is obtained, and no fixed cover determination techniques are reused. Generating the complete large-domain case and checking each graph subset takes 0.447 seconds; for the small-domain case, it takes 0.014 seconds. The completeness of the static conditions stems from the aforementioned fixed cover argumentation, rather than the execution time.

For the largest family D of the later layer P₁₁, each largest set R of the earlier layer contains at least one edge P₁₁. Therefore, the row D that is contained in R can contain at most two such edges (with one endpoint of each edge being removed). A non-extending nearly-maximal row must contain all isolated vertices G. Thus, this branch has |D|≤2M+B≤19; the omitted isolated vertices G can number at most 2M. In addition, it can be used in combination with the naming state numbers of (MH5), with a maximum total of eleven.
In the subsequent text (AMH), the number of named cases is further reduced to ten, and all the aforementioned 81 eleven-point cases are explicitly excluded in the analytic proof.
These bounds enable a complete exhaustive enumeration of all families of later layer closures in the following text; their combined effects have been thoroughly ruled out in [global fifteen-step boundary](thm-five-fifteen.md#problem4-five-global-fifteen).

## Verification sources

- [low_cover_five_cores.cpp](../scripts/problem4/low_cover_five_cores.cpp)
