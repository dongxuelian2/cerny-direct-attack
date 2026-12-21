---
id: L-EXPANDED-QUOTIENT
status: proved
statement: "In the one-mark model with protected output supplied and no collision between marked and external inputs, reachability after symmetric expansion to r*≥m+1 marks is determined by the external subset and protected occupancy."
requires: [T-REACHABLE-COLLAPSE, L-FULL-AVOIDANCE]
---

# Testing realizability in the protected-count quotient

[Route](main-entrances.md) · Uses [T-REACHABLE-COLLAPSE](thm-reachable-collapse.md), [L-FULL-AVOIDANCE](lem-full-avoidance.md)

<a id="problem4-expanded-reachability-quotient"></a>

**Exact determination based on analytic proof.** Suppose we have a single protected state model U∪{a}, |U|=q, and the initial sets T0∪{a}, |T0|=q−m, m≥1. Assume that each letter does not collide with any external input during the protected input process, and that the protected output has a preimage; these are all constraints imposed by the current flag letter generator.
Each letter either takes the value a or outputs a to some z∈U, and in this case, B=f⁻¹(a)⊆U is non-empty.

Expand the protected block to include r*≥m+1 points in the same manner as with (PSC9), and incorporate all independent protection operations such as input/output rearrangement and pure protection permutation. If the base model is strongly connected and satisfies (TC4), the expanded model will also be strongly connected and synchronized, while still maintaining an exact degree of ac; however, the reachability of the target set T0∪A* still needs to be verified.
This check does not require listing all the letters in the protective permutation.

Take the quotient of the intermediate subsets by protection permutation, and denote the external image T⊆U as (T,h), as well as the number of missing protected states as h.
The starting point is (U,0) and the target is (T0,0). If an intermediate image can ultimately reach the target, its codimension is at most m; therefore, only those that satisfy this condition are retained.

$$
0\le h\le r_*,\qquad h+q-|T|\le m
\tag{RQ1}
$$

In this state, the cardinality of the remaining states cannot be increased any further; deleting them will not result in the loss of any reachable words.

For a base letter f, denote j=1 as f(a)∈U if otherwise j=0. Denote b=1 as T if the external protected image B is hit, otherwise b=0; when j=0, then B=∅. Selecting e indicates whether the currently existing protected input can supply that external exit; the legal choice is exactly

$$
0\le e\le j,\quad e\le r_*-h,\quad j-e\le h.
$$

Independent protection of input rearrangement ensures that every valid choice can be implemented. External transfers and the number of missing protected states change accordingly.

$$
T'=f(T)\cap U\ \cup\ \begin{cases}\{f(a)\},&e=1,\\\varnothing,&e=0,\end{cases}
\qquad h'=h+e-b.
\tag{RQ2}
$$

Ensure that the protected input does not collide with external inputs, thus maintaining the accuracy of the counts at this protected state.
For output rearrangement, the protection identities can be arranged in any order; therefore, two specific subsets belonging to (T,h) will have exactly the same quotient successors. Conversely, each quotient edge is represented by a real rearrangement of letters.
Therefore, (T0,0) is reachable from (U,0) within (RQ1)–(RQ2) if and only if the fully expanded model can reach the target set from the full set of states.

When r*≥m+1 holds, (RQ1) determines h≤m, hence r*−h≥1; the selection of legal exits and all quotient edges no longer depend on r*. As a result, the target reachability is exactly the same throughout the entire interval r*≥m+1.
The maximum number of states in the quotient graph is

$$
\sum_{b=0}^{m}(m-b+1)\binom qb.
\tag{RQ3}
$$

For the current q=13 and m=4, this upper limit is precisely 1578, and it remains stable starting from r*=5.
Therefore, if the search at the last layer yields an actual alphabet that satisfies (TC4), even if the initial set of fourteen states is unreachable, it is still possible to precisely examine the quotient graph within the 1578 state. In combination with (PSC10a), four additional protected states can be used: the relative five-protected state model only removes those permutation cycles on (U,4) that cannot provide occupied exits, leaving the target reachability unchanged. Once the target becomes reachable, a strongly connected synchronizing instance with seventeen states, an initial set of thirteen reachable states, and four protected states is obtained, and this pattern can be extended to each r≥4.
The bottom-layer security properties of these examples yield an ac≥12 that matches the proven upper bound q=13 of twelve.
Therefore, “the alphabet of the last layer that satisfies (TC4) together with the quotient graph that reaches the target word” is sufficient to generate F(17,13,4)=12 and determine the extreme values of the alphabet for all r≥4. If a program actually outputs such an instance, it is still necessary to independently verify its transition and target word; it is not claimed here that such an instance has been found, nor is it asserted that the quotient graph target is reachable from all candidates in the last layer.

`single_protected_expansion_states` Implement this quotient graph. Independently control the exhaustive search over all ten letters that satisfy the given assumption at the two external points, as well as all one hundred ordered binary letter inputs. For r*=1, 2, and 3, construct all the actual protected rearranged letters and perform ordinary subset searches on them respectively.
The sets of reachable quotient states for all 300 domains are equal in each case, covering 288 reachable and 312 unreachable target controls; the situation of small protected blocks in r*=1 has also been checked to ensure that quotient edges cannot be incorrectly activated when the exit supply is insufficient.
