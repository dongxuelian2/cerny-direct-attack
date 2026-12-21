---
id: L-SAFE-SOURCE
status: proved
statement: "For the two-entrance initial flags with ac≥12 and m=4,q=13, the one-step safe source ranks at layers 1,2,3 are at least 10,9,8 for each actual letter."
requires: [L-INITIAL-FLAGS]
---

# One-step safe source rank of a letter

[Route](main-entrances.md) · Uses [L-INITIAL-FLAGS](lem-initial-flags.md)

Definition $\mathcal F_i=\{A'\cup T:T\in\mathcal T_i\}$ ( i=1,2,3 ).
For each actual letter f, the row ranks of the following three source families are at least 10, 9, and 8 in sequence:

$$
\{\chi_R:R\in\mathcal F_i,\ Rf\in\mathcal F_i\}.
$$

The reason is that in practice, all images in V9, V8, and V7 respectively belong to these source families. Taking one more step forward, it is still possible to attach suffixes of length one, two, or three respectively, resulting in values within the safe range of layer eleven.
The first two families need not be P3-independent. For the third, both source and image must be. Deleting duplicate protected coordinates preserves source row rank because the exterior coordinates of every row sum to nine and the protected coordinates are constantly one.

Let $\mathcal F_{N-3}$ denote the set of all (N−3)- that are independent of P3.
Select an (N−3)- independent set P6 from τ(P6)=3, such that the rank of the first two layers of its orbit is at least three:
If the trajectory lies within the linear span of two sets, then strongly connectedness forces their union to be Q.
If the rank of the letter set is at least N−2, it is prohibited to map both sets into the same (N−3)- set. Therefore, any permutation of the letters that preserves their non-empty intersection still violates the condition of strongly connectedness.
This argument is the same as that in (PC4), and it does not require the synchronizing automaton of the contraction model to be synchronized. Therefore, for each f, it also

$$
\operatorname{rank}\{\chi_R:R\in\mathcal F_{N-3},\ Rf\in\mathcal F_{N-3}\}\ge3.
$$

In the aforementioned single-letter projection, the non-core outputs in E are separately fixed.
Any permutation of the remaining congruence outputs preserves A', B, C, D, E, and P3, thereby maintaining these four target set families. Whether the image of a source set belongs to a target family is independent of the remaining permutations.
Therefore, it is possible to select a complete set to compute the ranks of the four groups of safe sources, and to either accept or reject the entire set of results accordingly.
This completion is only applicable to the condition mentioned above and cannot be used for letter powers or compound words.

There is also an arrival condition independent of the rank: the union of the sets corresponding to the first three safe source families must be Q.
They contain all images of the actual V9, V8, V7, and since they are strongly connected and have a codimension four, it is possible to reach each state from the initial set in at most four steps. The auxiliary (N−3)- set family only uses tracks of depth two, and therefore this coverage requirement cannot be imposed for the same reason. The program only checks the first three families of `--arrival`.
