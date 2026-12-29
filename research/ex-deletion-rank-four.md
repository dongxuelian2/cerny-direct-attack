---
id: E-DELETION-RANK-FOUR
status: proved
statement: "For each n≥5 there is a strongly connected inclusion-minimal synchronizing alphabet of n maps of ranks three and four with reset threshold 2n−1. Its deletion graphs form a strict inclusion chain, two of clique number two and n−2 of clique number three."
requires: [D-DELETION-KERNELS]
---

# A chain of n deletion graphs with bounded generator ranks

[Map](main-deletion.md) · Uses [D-DELETION-KERNELS](def-deletion-kernels.md)

Put $L=n-2$ and take states $p,q,x_0,\ldots,x_{L-1}$. Use letters
$a,b,c_1,\ldots,c_L$ as follows.

* $a$ interchanges $p,q$ and sends all $x_j$ to $x_0$.
* $b$ fixes $p$, sends $q$ to $x_0$ and sends all $x_j$ to $q$.
* $c_i$ fixes $p,q$, takes $x_{i-1}$ to $x_i$ with the convention
  $x_L=q$, and takes every other $x_j$ to $x_0$.

The ranks of $a,b,c_L$ are three. Each other rank is four. The
arcs include a cycle from $q$ through the chain and back to $q$,
and the link in both directions between $p$ and $q$.

## All the deletion graphs

Write $C=c_1\cdots c_L$. The word $aCbaC$ resets to $q$. Omitting
one letter gives precisely these edge sets, with $uv$ denoting
the unordered pair.

$$
 \begin{aligned}
 E(G_b)&=\{pq\},\\
 E(G_a)&=E(G_b)\cup\{px_j:0\le j<L\},\\
 E(G_{c_i})&=E(G_a)\cup\{qx_j:0\le j<i\}.
 \end{aligned}
$$

Without $b$ the pair $pq$ is preserved and $a$ merges every two
chain states. For $qx_j$ use $c_{j+1}\cdots c_L$, and for $px_j$
use $aC$. Without $a$ the state $p$ and its complement are closed,
and $bC$ merges the complement.

Without $c_i$ the three sets $\{p\},\{q\},\{x_0,\ldots,x_{i-1}\}$
are permuted as parts on their closed union, in the sense that
each part maps into its designated part. This proves the edges on
that union. For $j\ge i$, a pair $px_j$ either stays of this form
or enters the cross pairs on the union. It cannot merge.
The other pairs $qx_j$ for $j\ge i$ merge by the same suffix of $C$,
and $a$ again merges all pairs of chain states.

Thus every letter is necessary. The minimum deletion ranks are
$2,2,3,\ldots,3$, witnessed respectively by $aC,bC,a$ and the
cliques in the table. The graphs strictly increase from $G_b$ to
$G_a$ and then from $G_{c_1}$ through $G_{c_L}$. Only $G_a$ and
$G_{c_L}$ are complete multipartite.

## Exact length

Start with $\{p,q,x_0\}$. Before its first drop the triple has
the form $\{p,q,x_j\}$. It can drop only to $\{p,q\}$ by $c_L$.
Reaching $x_j$ for $j>0$ in such a triple requires the preceding
$j$ consecutive letters $c_1,\ldots,c_j$. The first drop therefore
costs at least $L$, with equality only for $C$.

From $\{p,q\}$ all pairs before a merger are of types $pq,px_j,qx_j$.
A merger requires $c_L$ on $qx_{L-1}$, hence a final consecutive
$C$ starting at $qx_0$. This last pair takes at least two letters
to reach from $pq$, uniquely $ba$ at that length. Thus the only
possible reset of the triple in $2L+2$ steps is $CbaC$.
But $QC$ also contains $x_0$, since $x_1$ goes to $x_0$ under $c_1$
and stays there. The suffix $baC$ takes this extra point to $p$
while taking $pq$ to $q$. Consequently $aCbaC$ is shortest on $Q$.

This attains the same alphabet size as the
[transposition example](thm-minimal-alphabet.md) with all defects
at least $n-4$. The [finite controls](calc-minimal-alphabets.md)
test each deletion graph and the exact threshold.
