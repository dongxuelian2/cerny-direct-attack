---
id: C-CLOSED-FAMILIES
status: computer-assisted
statement: "For defect-five sixteen-step low-cover candidates with q≥16, the later maximum families have at most ten named states and at least seven common isolates. The static expansion has 1,048,490 domains."
requires: [C-TEN-COVER, L-ADJACENT-SUPPORT]
---

# Static expansion of low-cover late families

[Route](main-five.md) · Uses [C-TEN-COVER](calc-ten-cover.md), [L-ADJACENT-SUPPORT](lem-adjacent-support.md)

<a id="problem4-five-closed-later-families"></a>
For now, only the original problem q≥16 is considered; therefore, n≥17 is not taken into account.
From (AMH5), the named states W=V(G)∪(Q\I₀) number at most ten; the common isolated vertex J₀=Q\W has at least seven points. Add z early-layer isolated vertices that are omitted by some maximum set of the later layer to the early-layer kernel G of point N, namely 0≤z≤10−N; denote these named isolated vertices as Z. Each row of the later layer on W must belong to one of the following candidates:

* The independent set of G in graph (N−5)- together with all elements of Z;
* Take the maximum independent set of G combined with Z, and then remove one point from Z.

All J₀ are contained in each row. When the maximum set of some earlier layer plus Z remains independent in the later layer, adding all J₀ would result in an independent set that is too large, hence this combination must be prohibited. The family of later layers must exactly consist of all candidate rows permitted by the relationship of their common occurrence at these two points: the actual later layers, which are not edges, contain all actual pairs that appear together.
Taking these pairs that appear together as non-edges will not increase the size of the largest row family, nor will it remove any existing rows.

Due to |J₀|≥2, a potential row that omits one common isolated vertex still contains another such vertex.
It is independent exactly when the corresponding early maximum set together with Z and all common isolates is independent, already forbidden above. The model with one common isolate cannot additionally forbid singleton rows omitting that representative.
This can introduce incorrect constraints on a very small naming tight core.

The program encodes the co-occurrence data using all the binary pairs in each named line, as well as the diagonal positions that represent their co-occurrence with common isolated vertices. For the row family C and its closure cl(C), all candidate rows whose binary data is contained in the union of the data in C are added. This constitutes a closure operator that is increasing, monotonic, and idempotent. After recursively adding candidate rows i, the closure is immediately computed; if the closure results in the addition of a row with a number smaller than i, this generation path is rejected.
For any target closed family that contains the current closed family C, taking the smallest unselected index within the target family satisfies this condition, thus ensuring that no closed family is overlooked. Both the aforementioned prohibition on large independent sets and |D|≤2M+B serve as upward-closed exclusions that can be used for pruning immediately after closure.

Finally, it is required that all Z points are indeed omitted, that at most one state is omitted for each row, and that the row rank is at least five.
For symmetric deduplication, all automorphisms of G are used; the type of each point in Z is determined by “which earlier-layer maximal sets are affected when this point is omitted”. Sorting these non-empty types eliminates the need for Z labels. Interchanging points of the same type does not alter any row family, so there is no need to traverse all possible permutations of the z! labels. When calculating the weight of a named row b−5>0, the common columns are obtained by dividing the sum of the named columns by b−5; when considering b=5, the rank of a row family cannot exceed five. Therefore, the rank of a named row can be determined directly. When the number of named elements is at most ten, any subexpression of degree k satisfies the boundary conditions defined by ±1 Hadamard and (k+1)^((k+1)/2)/2^k<522<1009; thus, the rank determination modulo 1009 is consistent with the rational rank.

`low_cover_five_domains.cpp` In a single complete execution, it covers 4143 early-layer graphs (including K₅ which are subsequently excluded by (KLE) ), and traverses 12324010 closed families that are not excluded by the monotonicity condition. Among them, 1792321 families satisfy the final condition, resulting in**1048490 isomorphic naming domains**.
The maximum number of rows in the later layer is eleven, and the maximum number of isolated vertices is five. The process takes 5.861 seconds.
The preceding proof excludes all thirty K₅ domains at once. The general entrance and exit conditions below give further restrictions. Exclusion under the full dynamics of a common alphabet is still needed for the other domains at this stage. A closed family alone need not be realizable by an automaton.

The independent small domains control and cover all the early-layer graphs of type 23 with five or six vertices, as well as all the candidate row families of type z≤2. By comparing the ordinary co-occurrence relationships and closure recursion item by item, the same 5009 number of orbits are obtained.
The sorting of new types corresponds one-to-one with the normalization of all the Z arrangements of the old types for these inputs.
For each of the 5009 orbits, two or three actual common isolated vertices are retained. By directly enumerating all possible subsets of vertices, it is confirmed that the largest independent set family obtained is exactly the same as the declared row family. This operation takes 1.227 seconds to complete.
Independent control over the definition of shared candidate rows and the rank function; however, it is not claimed to be a completely independent mathematical reduction.

## Verification sources

- [low_cover_five_domains.cpp](../scripts/problem4/low_cover_five_domains.cpp)
