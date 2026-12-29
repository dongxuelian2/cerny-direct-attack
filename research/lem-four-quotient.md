---
id: L-FOUR-QUOTIENT
status: proved
statement: "Under L-FOUR-LABELS the s+1 letters outside C synchronize the quotient on the 2s classes (j,z) in at most 3s+1 steps. Adding any rooted B⊆C also gives strong connectivity there. The words a₁ and a₂⋯a_s a₁ permute the four classes in the image of a₁, inducing noncommuting linear maps on binary differences and together acting transitively on the three nonzero differences."
requires: [D-DELETION-KERNELS, L-ROOTED-CLIQUES, L-RANK-TWO-CHAIN, L-FOUR-LABELS]
---

# Synchronizing the quotient on signed components

[Map](main-deletion.md) · Uses [D-DELETION-KERNELS](def-deletion-kernels.md),
[L-ROOTED-CLIQUES](lem-rooted-cliques.md),
[L-RANK-TWO-CHAIN](lem-rank-two-chain.md)
and [L-FOUR-LABELS](lem-four-labels.md)

Work on the $2s$ classes $(j,z)$. Within the image of $a_1$
the four classes are identified by their two labels $(y,z)$,
since the two components $R,S$ have different $y$-values.
We count distinct original letters throughout.

## Two permutations of the four classes

Represent each sign by a bit with multiplication of signs
corresponding to addition of bits. On these four classes the
letter $a_1$ gives, up to translation,
$$
 (p,q)\longmapsto(p+q,q).
$$
The word $a_2\cdots a_{s-1}$, empty for $s=2$, maps $R$ and
$S$ into different components of the partition just before
the last join. Indeed the very first added edge lies across
$R,S$, and the ordered steps take it to the last joining edge.
Each of these letters respects the original components and
changes both signs only by global factors. The last letter
$a_s$ acts by a global factor on $y$ but reverses $z$ on
precisely one of the two final components. Thus on the four
inputs $a_2\cdots a_s$ changes labels, up to translation, by
$$
 (p,q)\longmapsto(p,p+q).
$$
Following it by $a_1$ gives a permutation returning to the
four classes. On binary differences the two return permutations
therefore generate both displayed linear maps. Indeed the
first is an involution on differences. These maps permute
the three nonzero differences transitively. They fail to
commute, as seen by starting at $(1,0)$ and using both
orders. Thus neither do the two return permutations. This
conclusion uses no assumption about the translation terms.

## A collapse along the projected tree

The letter $a$ acts on components and changes $z$ by a
global factor. It cannot preserve $y$ up to a global
factor. Otherwise both summands of (1) of the four-label lemma
would be preserved by its pullback. This would give
$W(C)M_a\subseteq W(C)$, contrary to the choice of $a$.

On the $s$ initial components project the $s-1$ joining
edges $E_1,\ldots,E_{s-1}$ from the rank-two chain. They
form a tree since each edge joins distinct current components.
Its first edge joins $R$ to $S$. Each later edge is obtained
from the preceding one by a letter that acts by a global
sign on $y$. Thus $y$ gives a proper two-colouring of this
tree. Since $M_a y\ne\pm y$, it fails to colour at least
one edge, say $E_i$, properly. This uses uniqueness of the
two-colouring up to exchange in a connected graph.

The prefix $g=a_2\cdots a_i$, empty if $i=1$, takes $R,S$
to the endpoints of the projected $E_i$. Thus $ga$ sends
them into components with the same $y$-value. It preserves
$z$ up to a fixed factor. The return $ga a_1$ merges every
pair on the four classes with equal second label.

More explicitly put $L=ga a_1$ and $P=a_2\cdots a_s a_1$.
The return $L$ leaves two outputs of difference $(1,1)$,
since the first label just before its final $a_1$ is constant
and the second varies. The return $P$ takes this difference
to $(1,0)$, which $L$ kills. Thus
$$
 a_1 L P L
$$
resets the whole quotient. Its length is $1+2(i+1)+s\le3s+1$.
Only $a,a_1,\ldots,a_s$ were used.

## Reaching all classes

Suppose $B\subseteq C$ is rooted. Any minimum image $J$ of
$B$ lies in its sink, and $[J]\in W(C)$ by rooted nesting.
Thus $[J]M_u$ is a positive multiple of $[I]$, where
$I=Qu$ is the image of the retraction defining the labels.
In particular all four label pairs $(y,z)$ occur in $J$.
From any point one can reach any desired point of $J$ by
$B$, and $a_1$ then reaches any chosen class in its four-class
image. The prefixes $a_2\cdots a_i$ reach both endpoints
of every projected tree edge from $R,S$. Both signs can be
reached at each endpoint by using both signs at the source,
since these prefixes change $z$ only by a global factor.
This proves strong connectivity with $B$ included.

The resulting word on $Q$ may still have several outputs
within one class. The [rooted restriction theorem](thm-rooted-two.md)
accounts for that possibility.
