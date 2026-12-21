---
id: C-SEVENTH-FLAGS
status: computer-assisted
statement: "At layers 4≤j≤7 of the two-entrance model, T_j has rank 12−j and one-step source rank ≥11−j. Only cores 9,12,106,107,108 survive at layer seven."
requires: [C-FOURTH-FLAGS]
---

# Recursive domains for layers five to seven

[Route](main-entrances.md) · Uses [C-FOURTH-FLAGS](calc-fourth-flags.md)

Let the new direction of the j -th layer be denoted as F_j ( F3=E, F4=F ). The selected H_j is composed of H_(j−1) and h_(F_j), and each letter maps H_(j−1) into H_j. Therefore, for the next iteration of growth, some actual preimage F_(j+1)=f⁻¹(F_j) can be chosen; this is not an arbitrary assumption regarding the growth of boolean sequences.
The recursive definition states that T_j is the set of nine points in T_(j−1) that intersect precisely with F_j.
The following necessary conditions must be met for 4≤j≤7:

- The row rank of T_j is exactly equal to that of 12−j, and it contains all images of V_(11−j); their union forms U.
- For each letter, the source row rank of the source set belonging to the same row family is at least 11−j, because these source rows contain actually V_(10−j). When j≤6, the union of the source sets must also be Q; when j=7, such a guarantee does not exist.
- F_j forms a group with P_j. When j≤6, the size is at most four; when j=7, it is at most five. It is not possible to use τ(P6)=3 to exclude the five-point groups within P7. The program also takes into account the condition that |P_j|≤j+3 and the maximum degree are both at most four.
- (PSC7) Forces the new direction of j≤6 to include points that are not within the support of the old entrance; this condition is not imposed at the seventh layer.
- When specifying the preimage of F_(j−1), it is necessary to enumerate all the external one-count sets of T_j and the protected single points, and ensure that some member of the common letter pool actually supplies F_j. By the seventh layer, non-single-point short preimages that contain protected points are still excluded by the four-step reach condition and the one-count requirement; therefore, no mixed preimages are overlooked.

The single-letter checks are performed in a cumulative manner based on the number of short-pair layers: P3, f⁻¹P3, and each of F_j and f⁻¹F_j are placed in their respective known P_j or P_(j+1) layers. Three-point cover is only used up to the sixth layer, while the proven edge counts and degree bounds are applied only up to the seventh layer. The output labels for all steps involved in the test are fixed individually; for the remaining identical outputs, the arrangement still maintains the entire target set family, therefore there is no need for iterative anonymous projection.
The pre-image patterns are added one by one, and each prefix is checked using the existing capacity theorem. If the complete pattern can be constructed, then each prefix must also be feasible. Therefore, this preliminary filtering process does not result in any loss of letters.

```sh
python3 run.py script scripts/problem4/upper_bound/slack_one_initial_flags.cpp --pairs --delay-cut --ranks --arrival --depth 7 --threads 8
```

`--depth` Currently, 3 to 11 are supported; `--fourth` is retained as the notation for depth four.
The completion of a specific `--core` cannot be regarded as the completion of the entire tight core, nor can the completion of the seventh layer be considered as the completion of the safe family for the eleventh layer or the completion of the mixed words.

The depth-seven executions for all 25 tight cores have been completed. The layering results are as follows:

| layer j | Preliminary selection in a new direction | single protected state survival | survival of dual protected states | combination of distance vectors for two routes | letter projection |
|---|---:|---:|---:|---:|---:|
| 4 | 910 | 58 | 58 | 152 | 12964 |
| 5 | 1118 | 68 | 68 | 172 | 15204 |
| 6 | 1104 | 38 | 38 | 112 | 15552 |
| 7 | 1240 | 22 | 22 | 44 | 16436 |

All the counts at the fourth layer are consistent with the previously independent depth-four runs.
Each row counts flags including the new direction of that layer. Survivor counts need not decrease monotonically with depth.
In the seventh layer, only the following five kernels remain (each graph also includes an isolated vertex):

| core number | edge of P3 | single protected state seven-layer flag | Double protected state seven-layer flag |
|---|---|---:|---:|
| 9 | 01,02,13,24 | 2 | 2 |
| 12 | 01,02,34,35 | 12 | 12 |
| 106 | 05,14,23 | 2 | 2 |
| 107 | 05,14,23,45 | 4 | 4 |
| 108 | 05,14,23,35,45 | 2 | 2 |

Therefore, the remaining twenty P3 kernels in**The first-layer splitting categories for the two entrances in this section** It was excluded, including the corresponding kernels in the entire J=2 category; this conclusion was not extended to the category of single-entry entrances.
To reduce the redundant and unnecessary scanning of member cells, the program assigns numbers to the actually appearing output cells, with the number of such numbers being at most N.
Its existence, all arrows, and projections continue to be controlled by the aforementioned literal transfer mechanism. Before and after compression, the counts for the core 5 in layers four to seven remain consistent, with the value in layer seven being zero.

## Verification sources

- [slack_one_initial_flags.cpp](../scripts/problem4/upper_bound/slack_one_initial_flags.cpp)
