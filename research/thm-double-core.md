---
id: T-DOUBLE-CORE
status: proved
statement: "In a strongly connected synchronizing DFA with P₇=(K₅−ab)⊔J, |J|≥2 isolates, every (n−4)-set compresses within 11."
requires: [T-MISSING-EDGE, T-ISOLATE-DELETION, L-DOUBLE-ENTRY, L-DOUBLE-ANCHORS]
---

# Eleven letters for the core obtained by deleting an edge of K₅

[Route](main-short-pairs.md) · Uses [T-MISSING-EDGE](thm-missing-edge.md), [T-ISOLATE-DELETION](thm-isolate-deletion.md), [L-DOUBLE-ENTRY](lem-double-entry.md), [L-DOUBLE-ANCHORS](lem-double-anchors.md)

<a id="problem4-doubleton-complete-core"></a>

**The whole kernel analytic proof.** If a strongly connected synchronizing automaton satisfies

$$
 P_7=(K_5-ab)\sqcup J,\qquad |J|\ge2,
$$

Then, for each set (n−4), the set S also holds this property.

$$
                 \boxed{c(S)\le11.}                  \tag{DT-core}
$$

S need not be reachable. Suppose c(S)≥12. Let F be the full family of P₈-independent (n−4)-sets. Then R₃⊆F and |F|≥4. The unique maximum independent set of G is M=J∪{a,b}, with c(M)=8. Thus F contains at most two one-point deletions of M. Indeed, fix an edge of P₈[M]. Each safe deletion must remove an endpoint of that edge.

If there is no row Y, then all rows of F contain J; in this case, (DTE) should be excluded.
If two different isolated vertices delete the rows Y_z and Y_q, then P₈[M] can only be adjacent to zq.
Each of the remaining X rows contains z and q, and the other Y rows also contain these two elements. Therefore, |F|≤2 leads to a contradiction.
Therefore, there exists exactly one Y_z, and at most one more kernel row can be deleted. After swapping a and b, it is denoted as X_a.
The explicit classification of independent sets and the fact that |F|≥4 precisely determines the three possible shapes of (DTE-remainder).
The first shape is excluded by (DTR-one), while the latter two shapes are excluded by the weaker criteria (DTR-core-entry) and (DTA-bound), thus proving the validity of (DT-core). This complete classification does not utilize the 117 tight core or the enumeration based on the naming domain.

**Its position in the original finite cover.** The core of the five-point specification mask=1022 is essentially K₅ with one side removed. Currently, `later_domains` can be independently used to reconstruct the complete naming domain P₉, which consists of a total of 11 elements:
Six domains with zero omission of isolated vertex labels, and one domain with one omission of label. When performing target global reduction on n≥11, the actual result |J|=n−5≥6 always satisfies the condition (DT-core) for |J|≥2.
The use of a common representative in the static domain does not limit the actual number of isolated vertices to one.
Therefore, all eleven domains of this tight core can directly apply the analytic proof of the integral kernel theorem, thus adding a new complete core.
Together with the previous sixteen-core 210 domain, it is now clear that the scope of this analytic proof covers
**Seventeen complete kernels and 221 named domains** For other computations in the regions with codimension four or five, the dependencies remain unchanged.

**Actual prefix and cross-letter control.**`check_doubleton_anchors.cpp` For one to three isolated vertices and the two row families of four and five rows, directly traverse all 35294830 label mappings.
The original single-entry control only retains the G kernel, the one-step G safety conditions for all F rows, as well as the single-core entry criteria. It does not pre-filter for corank deficiency in letters, budget constraints on the initial and final layers, or the distance between pairs of vertices.
The 8588 local mappings are then matched one by one with all 972 strictly nested prefix candidates to verify the closed conclusions in the case of missing anchor points, as well as the corresponding results in the case where anchor points are present, namely (DTA-kernel).
In the prefix candidates, 960 times, the selection was based on the evidence at the b entrance. The images obtained after passing through the word over the original alphabet gf were directly compared.
In the 15192 th comparison, the protected B and X_a are merged, while for the other 97392 comparisons, the row families {B,X_a} remain unchanged.
In 95664, there were no witness kernel conflicts at all; the old maximum set M also continued to pass after its assertion was maintained.
In each of three explicit negative controls two one-step maps pass the prefix test, but the original word gf merges the G-nonedge zb in two steps. Cross-letter constraints therefore remove false positives from the one-step relaxation.
The program retains 84 prefix boundaries where I is empty; enclosing these with the empty set would lead to a contradiction in terms of strongly connectedness.
The new Jf⊆M control retains 9708 mappings within the same complete mapping domain, among which 1120 dual-entrances are not pre-excluded, and the corank of 480 of them is exactly two. The 1200 -time dual-entrance prefix witnesses (with 180 occurrences of a corank of two) both provide two anchor points and satisfy the folding requirement; in the 316488 -time gf comparisons, 39688 times of protected row merging are performed, while in the remaining 276800 instances, two-row blocks are maintained. The explicit dual-entrance counter-control mechanism for these seven states demonstrates that two-step protection is still essential.
It is not claimed that the local mapping and prefix candidates implement the specified short-pair layer.

`--coverage` It is also possible to use the original domain generator or directly select 148 rows to verify the 11 domains; this method only identifies historical calculations that have been replaced. (DT-core) The validity of either of the above methods |J|≥2 is independent of whether these smaller domains are used for control or provide a finite upper bound.

```sh
python3 run.py script scripts/problem4/check_doubleton_anchors.cpp
python3 run.py script scripts/problem4/check_doubleton_anchors.cpp --coverage
```

## Verification sources

- [check_doubleton_anchors.cpp](../scripts/problem4/check_doubleton_anchors.cpp)
