---
id: C-FOURTH-FLAGS
status: computer-assisted
statement: "In that two-entrance domain, the fourth-step actual preimage test leaves 58 flags in each contracted model, 152 total distance combinations from 12,964 projections."
requires: [C-INITIAL-FLAGS]
---

# Extending actual new directions at layer four

[Route](main-entrances.md) · Uses [C-INITIAL-FLAGS](calc-initial-flags.md)

H4 must have one additional dimension added on top of H3. Since the preimage of B,C belongs to H2 and the preimage of D belongs to H3, an actual four-step preimage F=f⁻¹(E) can be chosen as the new direction.
It is the external P4 group; therefore, |F|≤4 (otherwise τ(P6)≥4 ), and it follows from (PSC7) that F⊄B∪C∪D∪E holds. Let

$$
\mathcal T_4=\{T\in\mathcal T_3:|T\cap F|=1\}.
$$

In fact, V7 shows that its row rank is at least eight, while five independent external entrance columns provide an opposite upper bound, thus confirming that the row rank is indeed eight; moreover, it can be shown in four steps that their union is equal to U.
When enumerating F, fix the tight core and the existing four entrances. Only the unnamed isolated vertices are permuted and reduced according to their labels; no existing state identity is discarded.

For each F that passes the check, add E to the output set of the specified preimage as well.
The preimage of E must be a countable set of T4; if the actual short preimage contains a protected state, it can only be a single protected state.
All external sets that satisfy this condition are exhaustively listed; the four-step image is not mistakenly restricted to the P3 set.
Add the supply flag “the E preimage of a certain letter is exactly F ”, as well as the fifth rank condition for safe sources:
In the corresponding full protection set of T4, the image of each element still has a source row rank of at least seven within that row family, and it covers Q as well, because they together contain all the actual elements of V6.

Furthermore, it is required that the edges of the clusters formed by P3, F, f⁻¹P3, f⁻¹E, and f⁻¹F all satisfy the condition that any three of these points can be covered.
All these edges belong to P6. The first four items belong to P4, and the number of edges must not exceed seven; after adding the last item, they belong to P5, and the number of edges must not exceed eight; in both cases, the degree of each vertex must not exceed four.
The short-pair edge-count theorem gives these bounds in the original synchronizing model. Exact transfer of short pairs carries them to the contracted model.
After separately fixing the non-core outputs in F, these one-step conditions remain unchanged for all permutations of the remaining isomorphic outputs. Therefore, the single-letter projection is still accurate.
This completes the definition of the necessary domain for the fourth layer; it does not automatically ensure the consistency of subsequent layers or mixed words.

```sh
python3 run.py script scripts/problem4/upper_bound/slack_one_initial_flags.cpp --pairs --delay-cut --ranks --arrival --fourth --threads 8
```

The enhanced and complete operation described above covers all 25 tight cores: the three-layer domains still consist of 44 and 42 initial flags, and on top of these, there are 910 fourth-layer selections made based on criteria such as corank, reachability, number of edges, and vertex cover number during the preliminary screening process.
After taking into account the actual supply, common distance, and five sets of safe source conditions, each of the two routes retains 58 four-layer flag combinations, resulting in a total of 152 distance vector combinations. Consequently, the total number of letter projections generated is 12,964.
The domains that are non-empty or have ever had a fourth-layer selection are listed below according to their kernel numbers:

| P3 Kernel | Fourth-layer preliminary screening selection | single protected state survival | survival of dual protected states |
|---|---:|---:|---:|
| 5 | 54 | 4 | 4 |
| 7 | 44 | 0 | 0 |
| 9 | 84 | 4 | 4 |
| 10 | 60 | 8 | 8 |
| 12 | 208 | 12 | 12 |
| 101 | 60 | 2 | 2 |
| 106 | 38 | 14 | 14 |
| 107 | 152 | 6 | 6 |
| 108 | 110 | 4 | 4 |
| 109 | 100 | 4 | 4 |

The remaining fifteen cores no longer had the initial survival flag before entering the fourth layer.
The 58 count here includes the selection at the fourth layer, and it cannot be directly compared with 44 and 42 from the previous layer as if they were the same type of object.
nor does it show that the two routes agree flag by flag. The interrupted weaker fourth-layer run contributes no complete exclusion.

## Verification sources

- [slack_one_initial_flags.cpp](../scripts/problem4/upper_bound/slack_one_initial_flags.cpp)
