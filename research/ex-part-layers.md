---
id: E-PART-LAYERS
status: proved
statement: "For m≥4 and k≥3 there is a strongly connected minimal synchronizing DFA on km states with m letters all of defect k−1 and reset threshold binom(m,2)+3m−4. Its only proper rooted subalphabet B is strongly connected with complete m-partite kernel graph, parts of size k, shortest minimum word of length binom(m,2)+1, and one fibre collapsible in one letter. Each input fibre can be collapsed onto any given point in ≤2m+k letters of defect ≤4(k−1) for the product. For every word of length below binom(m,2) neither its image nor its kernel classes admit a transitive action by words inducing permutations there."
requires: [D-DELETION-KERNELS]
---

# Adjacent exchanges with rotating layers

[Map](main-deletion.md) · Uses [D-DELETION-KERNELS](def-deletion-kernels.md)

Use states $(j,r)$ with label $0\le j<m$ and layer
$r\in\mathbb Z/k\mathbb Z$. For $0\le i<m-1$ let $b_i$
exchange labels $i,i+1$, fixing all other labels. Before
this exchange it sets the layer at label 0 to zero and
increments the layer at all other labels. The extra letter
$a$ sends every $(0,r)$ with $r\ne0$ to $(1,0)$ and fixes
the other states. All letters have defect $k-1$.

## The deletion and its paths

Put $B=\{b_0,\ldots,b_{m-2}\}$. To collapse the fibre of
label $j$ onto an arbitrary $(p,r)$ first use
$b_{j-1}\cdots b_0$ for $j>0$, empty for $j=0$, to reach
label 0. Then $b_0$ sends that whole fibre to $(1,0)$.
The letter $b_2$ fixes label 1 and increments its layer.
Use at most $k-1$ copies to prepare the layer, allowing for
the increments on the path from 1 to $p$. This last path
uses $b_0$ for $p=0$ and $b_1\cdots b_{p-1}$ otherwise.
This proves strong connectivity and the length bound.
The product uses $b_0$ at most three times. Only there can
the identity of the original fibre at label 0 change. Hence
at most four fibres lose points, giving the defect bound.

Different labels stay different under $B$ and every pair
in a label is mergeable. Thus $G(B)$ is complete multipartite.
Deleting $b_i$ for $i\ge1$ leaves the labels on the two sides
of that cut closed, even with $a$. Deleting $b_0$ leaves
$(0,0)$ fixed and all positive labels closed together.
These deletions lack a common reachable point. Consequently
$B$ is the only proper rooted subalphabet and synchronization
of the full alphabet will prove minimality.

## The cost of visiting label zero

Until an initial fibre first reaches label 0, all $k$ of
its states stay distinct on a single label. Their layer
map is a rotation. Such unvisited fibres stay on distinct
labels. A visit includes time zero. To visit all fibres
requires at least
$$
 C=\sum_{j=1}^{m-1} j=\binom m2
$$
letters, since an exchange moves at most one unvisited
fibre one place to the left and $a$ fixes all of them.
Both a reset and a word of $B$ collapsing every part need
all visits. In the latter case the last fibre still has
all layers on first arrival, so at least $C+1$ letters are
needed. Concatenate the paths $b_{j-1}\cdots b_0$ for
$j=1,\ldots,m-1$ and finish by $b_0$. This meets the bound
and proves the minimum rank of $B$ is $m$.

## Exact reset length

The word $b_0 b_0 a$ takes the two whole fibres at labels
0 and 1 to $(1,0)$. Use it first on these labels. For
$j=2,\ldots,m-1$ use $b_0$ to bring that singleton to 0,
use $b_{j-1}\cdots b_1$ to bring the next fibre to 1,
then repeat $b_0 b_0 a$. The total is
$$
 3(m-1)+(m-2)+\binom{m-1}{2}=C+3m-4 .                    \tag{1}
$$

For the lower bound charge only the left moves of unvisited
fibres **from labels at least two**. At least
$\sum_{j=2}^{m-1}(j-1)=\binom{m-1}2$ steps are charged this
way. All occurrences of $b_0$ and $a$ are still uncharged.

Track the number of occupied labels. Only $a$ can decrease
it, by at most one. A decrease requires that label 0 be
nonempty with no point in layer zero and label 1 be occupied.
Immediately before this $a$ there must be a $b_0$. Every
other letter leaves label 0 empty or containing $(0,0)$,
and initially it contains that point. Immediately before
this $b_0$ the following hold.

* Label 0 is occupied, since it supplies label 1.
* Label 1 is occupied and contains no unvisited fibre. A
  full fibre there would give every layer at 0 after $b_0$.

Split the word just after each decrease. In the initial
segment label 1 starts with an unvisited fibre. It needs
a change before the final $b_0 a$. A step giving label 1
its required nonempty contents cannot be a charged step.
Indeed a charged step affecting label 1 brings an unvisited
fibre from label 2. Thus this segment uses at least three
uncharged steps.

Each subsequent segment ending in a decrease starts with
label 0 empty. Before the final $b_0 a$, a prior $b_0$
must refill 0. The first such refill leaves label 1 empty.
It then takes at least one further uncharged step to give
label 1 the required contents by the same argument. Thus
each such segment uses at least four uncharged steps.
Even if the number of occupied labels sometimes increases,
at least $m-1$ decreases are necessary. Adding
$3+4(m-2)$ to the charged count gives (1).

## Two obstructions to a short transitive action

Let $w$ have length less than $C$. Its image contains
a full fibre by the visit argument. If $w$ is empty, the
only permutation word on $Q$ is the identity since every
letter is singular. Assume $w$ is nonempty.

The image of every nonempty word contains a **partial** fibre,
with strictly between zero and $k$ points. To see this,
a final $b_i$ with occupied input label 0 leaves a singleton
in its output label. With empty input label 0 it transports
any existing partial fibre intact. A final $a$ with empty
input label 0 changes nothing. If $(0,0)$ is present, $a$
leaves a singleton at 0. In the remaining case label 0 is
nonempty without $(0,0)$, so the preceding letter was $b_0$
and label 1 is empty or contains just $(1,0)$. The final $a$
then leaves a singleton at 1. This proves the assertion by
induction, including the first letter.

A word permuting the image must carry its full fibres into
full fibres. Indeed all $k$ points of a full fibre must stay
distinct at every step. At label 0 each letter would identify
at least two, using $k\ge3$ for $a$. Everywhere else they
stay together on a full fibre. Thus the nonempty proper union
of full fibres is invariant.

For the kernel of $w$ call an original fibre intact if its
$k$ points belong to $k$ different classes. There is such a
fibre by the visit argument. Every word inducing a permutation
on classes takes an intact fibre to another intact fibre, by
the same injectivity test. The classes meeting intact fibres
form an invariant set. It is proper because an intact fibre
maps under $w$ onto a full fibre, so none of these classes
can correspond to a point in a partial output fibre.

This rules out both transitivity hypotheses of
[the short return estimate](thm-local-returns.md) below $C$.
The [coverage estimate](thm-part-coverage.md) applies with
$q=1$, $g=1$, $d\le4(k-1)$ and $L\le2m+k$. For fixed $k$
it gives a subcubic conclusion independently of the direct
reset calculation. The [controls](calc-part-coverage.md)
include both word lengths and the two invariant sets.
