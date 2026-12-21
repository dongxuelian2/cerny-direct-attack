---
id: L-SHORTEST-CUTS
status: proved
statement: "When first restoration time e<c(S) and R is nonempty, the sum over 0≤i<e of ranks of the prefix versus marked suffix incidence matrices of shortest omission witnesses is ≤|Q∖R| over any field."
requires: [T-REFILL]
---

# How freely can shortest words be spliced?

[Route](main-arrivals.md) · Uses [T-REFILL](thm-refill.md)

<a id="problem4-shortest-cuts"></a>

Here are two rank budgets for the entire language of shortest
witnesses. A cut at $i$ permits free splicing if the prefix of
length $i$ of any witness and the suffix after position $i$ of
any other witness concatenate to a witness. At all such cuts one
can split the language into a Cartesian product of block languages,
by splicing successively from left to right.

**Restoration.** Suppose $e=e_1<c(S)$ and $R\ne\varnothing$.
Mark a shortest word by a missing point $r\in R$ at its end.
At $0\le i<e$ let $A_i$ have rows indexed by words $u$ of length
$i$, columns by $(v,r)$ with $|v|=e-i$, and entries
$1-\chi_{Su}D_v e_r$ using the ordinary transformation matrix
and coordinate column. These are exactly the zero-one indicators
of the marked witnesses. Over any field,
$$
           \sum_{i=0}^{e-1}\operatorname{rank} A_i\le k.             \tag{CUT1}
$$
In fact group all row lengths and column types in one matrix.
All blocks above its diagonal vanish, since shorter products
contain $R$ and have full starting cardinality. The total rank
is at most $k$ by the constant coordinates on $R$ and the fixed
weight on $W$ in the homogenized prefix rows. Selecting a maximal
nonsingular minor in each diagonal block proves (CUT1).
Each block has positive rank. Rank one forces all nonzero rows
to have identical support. Thus at most $k-e$ internal cuts can
fail free splicing, even keeping the mark on the suffix.

When $e=k$ the entire marked language is a product of individual
letter sets with the last letter and mark taken together. Moreover
**each single shortest witness gives an integral affine basis**.
Take the $k$ proper prefixes of this word and the matching suffixes
with its mark. The square matrix above on these rows and columns
is lower triangular with diagonal one. Factor it through the
integer coordinates $(1,x_1,\ldots,x_{k-1})$, eliminating the last
coordinate by the weight equation. Both square factors have
determinant $\pm1$. This specifies individual bases in the setting
of the [integral flag theorem](lem-integral-flag.md#problem4-integral-equality-flag).
For a separate protected block the same reasoning applies whenever
avoidance occurs strictly before compression.

**Compression.** Put $L=c(S)$, $B=\binom{m+2}2$. Assign distinct
rational labels $\lambda_x$ to the states and let
$z_x=(1,\lambda_x,\ldots,\lambda_x^{m+1})^t$. For each $0\le i<L$
form a matrix $B_i$ with rows the length-$i$ words $u$, columns
the pairs $xy$ whose first simultaneous appearance from $S$ is
at time $i$, and entries
$$
             \det[\, (z_h)_{h\in Q\setminus Su},z_x,z_y\,]
$$
in a fixed ordering. Write $r_i=\operatorname{rank} B_i$.
For a graph $G$ let $d(G)$ be the dimension spanned by
$z_x\wedge z_y$ over its edges. Then for $0\le h\le L$,
$$
               d(P_h)+\sum_{i=0}^{L-h-1} r_i\le B.                  \tag{CUT2}
$$
This uses the [exterior set-pair method](lem-terminal-wedge.md#direct-attack-terminal-kernel-frankl).
The determinant is nonzero exactly for a pair in $Su$.
In the $B$-dimensional exterior square, all prefix tests through
length $L-h-1$ annihilate the edge span of $P_h$ by concatenation.
The combined test matrix against the first-appearance columns is
again block lower triangular. Taking diagonal minors gives (CUT2).

Each $r_i\ge1$ by following a shortest merged pair.
For any two shortest compression words, take the pair at the cut
on the second trajectory that merges under its suffix. Its first
appearance must be exactly $i$, or there is a shorter compression.
The analogous pair on the first trajectory ensures that its row
in $B_i$ is nonzero. Hence $r_i=1$ permits free splicing.
In particular the number of failed cuts before $L-h$ is at most
$B-d(P_h)-(L-h)$. This accounts for ranks of **all** newly
appearing pairs as well as the terminal short-pair graph.
At $L=B$ the shortest compression language is a product of
individual letter sets. For general $m$ the quadratic budget in
(CUT2) leaves open the possibility of $L\ge3m$.
