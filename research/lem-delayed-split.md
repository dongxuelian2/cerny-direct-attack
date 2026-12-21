---
id: L-DELAYED-SPLIT
status: proved
statement: "In the fourteen-state one-mark model with unique first entrance and first excess at σ=2 or 3, the actual preimage bases obey the ordered layer restrictions below."
requires: [T-SLACK-COLLAPSE]
---

# Representing a first split at layer two or three

[Route](main-entrances.md) · Uses [T-SLACK-COLLAPSE](thm-slack-collapse.md)

<a id="problem4-slack-one-delayed-split"></a>

The following represents the reduction of the necessary domain in an analytic proof; however, it does not constitute a complete calculation that would rule out the entire class.
From (S1.2), it is possible to consider only one protected state a and the unique external entrance B.
If the additional growth first occurs at σ=2 or 3, the actual preimage bases for the first three layers can be expressed respectively as

$$
\begin{array}{c|cccc}
\sigma& B&C&D&E\\\hline
2&1&2&2&3\\
3&1&2&3&3
\end{array}
$$

The number in the table represents the minimum number of prefix layers required. The protected column and the four external prefix directions are linearly independent;
Each new direction in the second layer is supplied by the letter pre-image of some element in B, and each new direction in the third layer is supplied by the letter pre-image of some new direction in the second layer. In the case of σ=3, it is particularly important not to rely solely on D to supply E.
Both D and E are supplied by C, and different letters are allowed. After that, a new direction is added at each layer.

All of these pre-images in the first three layers remain either pure external P3 clusters or support external single points.
B and C can have a size of at most three; they are respectively the clusters of P1 and P2, while |P2|≤5 ...
They cannot truly be contained within them, because the safe row family covers U, and each of them intersects exactly with each row at one point.

**The row rank of the two small entrances.** For two B,C⊂U sets that are disjoint and have a size of at most three, for any row family in which all nine points intersect B,C in exactly one point each, there are only two possible ranks:
It is usually eleven; the only exception is when B,C is a set of three non-intersecting points, in which case the rank is five.
Proof: Divide U into I=B∩C, X=B\\C, Y=C\\B, and Z=U\\(B∪C).
If I is empty, then for each row, take one point from B,C and seven points from Z.
In the case of |Z|>7, the inner difference vectors within each block form a ten-dimensional affine bundle, with a linear rank of eleven;
For |Z|=7, it must consist of two triple blocks; for Z, the affine dimension is fixed at four, and the linear rank is five.
If I is non-empty and |Z|≥8 is also non-empty, then the row family consists of two cases: “selecting one element from I and eight elements from Z ” and “selecting one element from each of X,Y and seven elements from Z ”. The difference vectors within each non-empty block, together with one of the difference vectors between the two cases, span a ten-dimensional affine space, hence the linear rank is eleven. Since both cases are non-empty and the sum of the coordinates in each row is nine, the result holds.
The actual rank of V9 is at least ten; excluding the exception of rank five, the row rank checks after the first two entrances are thus complete.

When σ=2 is added, the rank of the outer row family becomes ten after adding D; when σ=3 is added, the rank can be either ten or nine after adding D, and it should not be mistakenly required to be ten. After adding the independent conditions of E and P3, the rank of both types of rows becomes nine, which is determined by the lower bound of the actual rank of V8 and the upper bounds of the four independent pre-image directions.
In practice, the first and second row families are defined based on all the entrances of their respective layers: when σ=3 is used, the second layer only accepts B,C; it is not possible to use D in advance to restrict its one-step safe source.

The independence of the actual direction is further determined by the 14x1 matrix
$\mathbf1_Q,\chi_{\{a\}},\chi_B,\chi_C,\chi_D,\chi_E$
The rank-six check is as follows: each F intersects exactly with the same S at a single point, $h_F=|S|\chi_F-\mathbf1_Q$ is orthogonal to χS, while 1Q is not orthogonal to χS.
After adding 1Q, the columns h and χ span the same space. Therefore, the five independent h directions are equivalent to the independence of the aforementioned six zero-one columns; these directions, independently of any boolean row family, precisely span the actual trajectory.

It is also possible to strengthen the upper bound on the merging length based on the actual supply relationship. For a single point F, the upper bound is set to ρ(F)=0.
When it is not a single point and F=f⁻¹(G), then ρ(F)≤ρ(G)+1.
If there are multiple allowed supply directions from the upper layer, taking the maximum value of ρ and adding one still results in a valid and unified bound.
By placing these edge groups into the corresponding Pρ, necessary restrictions on common distance, the number of short edges, and vertex cover number are obtained.
This bound is sometimes strictly smaller than the number of layers in the preimage of F, especially when the supply direction is a single point.

To select the above domain, use `--split-layer 2` or `--split-layer 3`.
All preimages involved in supporting the target row family explicitly fix their output identities, including D and E of σ=3.
As a result, the permutations output in the remaining member cells satisfy all test conditions.
Neither of the above two types of early splitting domains covers the case where σ≥4 is not included within the eleven-layer safe range, nor does it cover situations where there is no additional increase within this range.

The two early splitting domains have now completed the in-depth calculation of all 25 kernels for each of them. Their values have not gone to zero.

| First split σ | initial specification selection | The three layers pass the preliminary screening based on independence and other criteria. | three-layer survival flag | three-layer distance vector | eight-layer survival flag | nine-layer survival flag | nine-layer distance vector |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2 | 10235 | 2148 | 142 | 1617 | 244 | 384 | 384 |
| 3 | 10472 | 2155 | 197 | 1887 | 244 | 384 | 384 |

The two runs took 3177.263 and 6310.103 seconds respectively. In the initial screening of the nine layers, there were 22484 choices in each case, and the total number of letter projections was 36544 and 36552 respectively; the same survival count does not imply that the two domains are identical in every detail.
These nine-layer results only cover the necessary domains up to the specified depth and do not prove the existence of the twelve-step candidate.
The remaining eleven layers have completely ruled out these two types of splitting; see [Complete Coverage and the Remaining Core](thm-thirteen-strip.md#problem4-q13-remaining-three-cores) for details.

The three-layer comparison between the independent early splitting algorithm and the general-purpose hierarchical enumerator has been fully completed for kernel 106:
During σ=2, 6 flags, 12 distance vectors, and 696 letter projections are retained;
During σ=3, 7 flags, 14 distance vectors, and 736 letter projections are retained, with a total time consumption of 1880.345 seconds. This verification process ensures consistency without expanding the range of excluded elements in the entire domain.


## The domains that require unification for splits beyond the fourth layer and those without splits at all

For the j -th layer that has not yet split, select j actual external image directions; after splitting, select j+1 directions.
Let the quantity be denoted as t_j. Add a counting constraint in these directions, and maintain the independent condition of P3 starting from the third layer.
The obtained external nine-point row family T_j satisfies the conditions.

$$
12-j\le\operatorname{rank}\mathcal T_j\le13-t_j.
$$

The left side comes from V_(11−j), while the right side comes from t_j independent external zeroing columns.
Therefore, before the split, it is necessary to retain both possibilities of ranks 12−j and 13−j; after the split, the rank is exactly 12−j.
At the splitting layer, simultaneously select two new directions supplied by the pre-images of letters from the upper layer. It is only required that these new directions provide support; moreover, when j≤6, the old support must be strictly expanded. It is not necessary that both new directions expand the support independently.
For each additional direction, the independence is checked using the aforementioned fourteen coordinates and the rank of zero-one.
If it has not split by the seventh layer, then t7=7=d−2 and (PSC7) are still applicable at that layer; therefore, the new single direction at the seventh layer must also expand the existing support. However, this requirement does not apply to the seventh layer that has already split.

If the rank of T_j before splitting is relatively small, its entire one-counting closure may still contain an additional direction that does not actually belong to H_j. Therefore, for each image X preceding a specified letter, further requirements are imposed

$$
\chi_X\in\operatorname{span}\bigl(\mathbf1_Q,\chi_{\{a\}},
 \{\chi_F:F\text{ is a chosen direction through layer j }\}\bigr).
$$

Since all candidate X intersect the safe row in exactly one point, this is precisely equivalent to hX∈H_j.
It can be verified that adding χX does not change the rank of the matrix. Layers that are in full-rank saturation automatically satisfy this condition.
This is a necessary condition to restrict the effect of actual letters, and it cannot be circumvented by simply declaring the entire Boolean closure as H_j. The rank of a single-letter safe source is still at least 11−j; it is not required that a certain unsplit Boolean family be exactly equal to the actual trajectory.

The program from `--split-layer 4` to `11` specifies the first layer to be split; `--split-layer 0` indicates that no splitting will occur within the eleven-layer safe range; `--all-late-splits` (or `--split-layer 12` ) allows the use of the same prefix for the first three layers, while for layers four to eleven, the option “split this layer” or “continue not to split” can be chosen sequentially to cover the entire remaining domain.
Here, 12 is a program option that selects all cases of late splitting, and it does not indicate the presence of the twelfth-layer safety feature.
When the truncation depth is less than eleven, `TERMINAL_SPLIT layer=0` indicates merely that the truncation plane has not yet caused any splitting.
All these calculations still fall within the scope of necessary condition checks; unfinished runs and the survival of the last layer do not provide any new upper bounds for extreme values.

During that night, the execution of the first three complete layers of the splitting domain covered all 25 kernels: 1686 of them were selected based on ordered criteria of row rank, vertex cover number, and independent set properties; after kernel automorphism reduction, the number of remaining kernels was 726.
After checking the common letter pool, 105 initial flags and 1563 combinations of distance vectors remained, resulting in a total of 28210 letter projections generated in 324.584 seconds. Only the value of the tight core 8 was reset to zero at this stage.
These are common prefixes for all subsequent late splitting moments; therefore, the results obtained at the third layer cannot be used to completely rule out other possibilities.

```sh
python3 run.py script scripts/problem4/upper_bound/slack_one_initial_flags.cpp --pairs --delay-cut --ranks --arrival --all-late-splits --depth 3 --threads 8
```

Changing the depth to eleven is necessary to extend all safe layers; currently, no new upper bound has been obtained as a result.

## At most k+1 unnamed states are allowed at the safe outermost layer.

This holds true for general margin contraction, and is not limited to the first-layer splitting discussed in this section.
In H_(L−1), select the basis $h_j=s'\chi_{F_j}-\mathbf1$ given by the actual preimage. Each F_j intersects the initial S' at exactly one point.
If $\sum_j a_j\chi_{F_j}=0$ is paired with χS' to obtain $\sum_j a_j=0$, and then substituted back, $\sum_j a_jh_j=0$ is obtained. Thus, all a_j=0 can be derived in this way.
Therefore, the columns of zeros and ones of these pre-images are also linearly independent, which supports at least dim H_(L−1) states.
As stated in (PSC6),

$$
\boxed{\left|Q'\setminus\bigcup_jF_j\right|\le
n'-(r'+L-1)=k+1.}
$$

For the current k=1, there can be at most two unnamed states at the end of the complete safe flag.
When the first layer has already split dim H11=n'−1, at most one remains.
Therefore, it is possible to fully complete all the remaining labels at the last layer, and then check the power-sum mixed words, without mistakenly identifying the single letters at intermediate layers as complete transitions.
Late actual preimages may include a protected point and previously unseen exterior points. The early description as a purely exterior core clique or an isolated singleton stops applying after the first three layers. The linear independence argument above allows these mixed preimages.
This gives a general structural guarantee for complete terminal recovery. The first-layer split classes have already disappeared by layer nine, so they require no reconstruction of terminal letters. Delayed growth from a unique first entrance requires separate treatment.

## Verification sources

- [slack_one_initial_flags.cpp](../scripts/problem4/upper_bound/slack_one_initial_flags.cpp)
