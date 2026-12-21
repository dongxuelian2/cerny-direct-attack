---
id: L-EXIT-PREIMAGES
status: proved
statement: "Under the saturated-union hypotheses for s≥2 and c(S)≥h+k+2, every P_h-neighbour in I of an external exit target is absent from the image obtained by taking that exit immediately after a length-k word hitting its source."
requires: [L-SATURATED-UNION]
---

# Exit preimages for an arbitrary safe family

[Route](main-transversals.md) · Uses [L-SATURATED-UNION](lem-saturated-union.md)

<a id="problem4-saturated-exit-preimages"></a>

**Analytic necessary condition.** In a strongly connected synchronizing automaton, let D be a family of sets of equal size s≥2, containing all images S, U=⋃D⊊Q, k=|U|−s≥1 of length ≤k. Denote I=⋂D, B=U\I, G=P_h, h≥1, and assume the existence of c(S)≥h+k+2. Given (SRU), there exists a common outgoing source z such that a word of length k makes T=Sw∈D contain z; select the outgoing letter f and denote it as zf=v∉U.
Let Y=N_G(v)∩I. Then there exist |Y| non-empty sets G and A_y such that no two of them intersect, and they satisfy

$$
 A_y\subseteq B\setminus T,\qquad
 \mathcal F=\{R\in D:z\notin R,\ |R\cap A_y|=1\text{ for all }y\in Y\}
                                                               \tag{SEP}
$$

Some starting row in it can be covered by the above point-by-point closure, including U\{z} and in particular rank(ℱ)≥k.

Proof: Tf contains v and is independent within G; otherwise, a word of length k+1+h would compress S.
Therefore, it omits every y∈Y. Taking A_y=f⁻¹(y)∩U, these pre-images are pairwise disjoint, and due to P₁⊆G, they each form a clique. The actual image R of any length ≤k−1, after passing through f, still belongs to D; thus, exactly one input is sent to y. This also ensures that A_y is non-empty. Tf does not contain y, which means A_y∩T=∅; all common vertices are included in T, and therefore A_y⊆B\T.
In fact, all these pre-images of the k−1 layer belong to ℱ, and they are reachable and exactly equal to U\{z}. Thus, the closure condition can be derived from (SRU). The restriction on pre-images here is necessary; otherwise, the selected groups would be automatically considered as kernel blocks that can be extended into complete letters simultaneously.

If Q\U contains only one point v, then a finite number of checks can be performed on all z, T which contains z, and all the image clusters. If none of these conditions are satisfied (SEP), the entire domain is excluded; note that non-empty clusters can consist of a single point, and it is not necessary for each omitted common point to have a non-trivial preimage that results from some combination.
Furthermore, as long as B can be divided into s−|I| blocks such that one point is selected from each row, it is possible to add a single-point block of I and apply (PTE) to obtain |Y|≤1. This does not require |B|=2k, nor does it require that all block sizes be equal to two; whether such a division is possible can be accurately determined by the coloring of the common occurrence graph.

**Why is it still not possible to directly exchange one point?** The sum of the row ranks and the maximum rank of the disabled faces are not sufficient to ensure the possibility of single-point exchanges within D. Taking a graph with seven vertices and edges

$$
 03,05,06,14,16,25,36.
$$

The largest independent set in each case is exactly
012, 123, 024, 234, 135, 345, 246, 456.
Its independent set size is three, vertex cover number is four, and row rank is five; each point appears once and has no common points with other points. It is ensured that the four rows of z=3 do not form independent sets for 012, 024, 246, or 456, as their rank would otherwise be four. However, if 3 in T=135 is replaced by any other point, the resulting set will no longer be independent: candidate points 0, 2, 4, and 6 are respectively blocked by edges 05, 25, 14, and 16.
These statements can be directly verified: the three clusters {0,3,6}, {1,4}, and {2,5} provide upper bounds for the independent set size and the row rank, both equal to five; whereas 012, 123, 024, 135, and 246 consist of five independent rows.
This graph itself still contains horizontal splits, so it does not refute (PTE); what it refutes is the automatic inference that the commutative property within the largest row family constitutes a rank condition. The diagram does not constitute a counterexample for the automaton.

For `saturated_exit_control.cpp`, use all 2223 row families of at most five non-empty elements, each of equal size. Compare the order in which point closures and all points are added, and also compare the coloring criterion with the way all sets are divided.
2150 of them can be reached point by point, and 647 of them can be divided into row families. In addition, 66281 binary automata with two to four states were thoroughly examined; among them, 21263 are strongly connected; 113382 are saturated reachable and satisfy condition (SRU); 5136 actual short-pair graph exit instances that meet the requirements satisfy condition (SEP); and 4848 instances with cross-sectional divisions satisfy the common neighbor boundary condition. The entire process took 0.033 seconds. Finite control cannot replace a rigorous proof.
`maximum_set_exchange_probe.cpp` The aforementioned negated exchange proposition can also be sought in the stream from graph6; the search should stop upon encountering a counterexample, and prefixes before scanning should not be considered as complete graphs for classification.

## Verification sources

- [saturated_exit_control.cpp](../scripts/problem4/saturated_exit_control.cpp)
- [maximum_set_exchange_probe.cpp](../scripts/problem4/maximum_set_exchange_probe.cpp)
