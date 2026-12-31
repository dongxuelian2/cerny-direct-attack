---
id: E-PART-CONFLICTS
status: proved
statement: "For h,r≥2 and 3≤k≤2h−1 there is a strongly connected minimal synchronizing DFA on n=2hrk states with 2h+1 singular letters and rt between h(h+1)/2+1 and O(hr(h+r)). Its only proper rooted subalphabet B is strongly connected with complete m-partite kernel graph, m=2hr parts of size k. Its shortest minimum word has length h(h+1)/2+1. For some one-letter suffix the incompatibility graph on large domains of L-PART-CONFLICTS at any budget L≥2n+1 before removals is h disjoint cliques of order r. Every system of coverage lists in L-FIBRE-GAPS has mean loss at least hr(k−1)/2 regardless of lengths and multiplicities. No shorter word than the shortest B-minimum word admits a transitive permutation action on its image or kernel classes."
requires: [D-DELETION-KERNELS, L-FIBRE-GAPS, L-PART-CONFLICTS]
---

# A common layer on half the blocks

[Map](main-deletion.md) · Uses [D-DELETION-KERNELS](def-deletion-kernels.md),
[L-FIBRE-GAPS](lem-fibre-gaps.md)
and [L-PART-CONFLICTS](lem-part-conflicts.md)

The states are $(j,p,z)$ with block $0\le j<2h$,
position $p\in\mathbb Z/r\mathbb Z$ and layer
$z\in\mathbb Z/k\mathbb Z$. A label is $(j,p)$.
Call a block left if $j<h$ and right otherwise.
Write $\eta_0=0$, $\eta_i=i$ for $1\le i<k$ and
$\eta_i=1$ for $k\le i<2h-1$.

* For $0\le i<2h-1$, the letter $b_i$ interchanges blocks
  $i$ and $i+1$ without changing positions.
* The letter $c$ increments positions in block zero and
  fixes all other labels. Give it the value $\eta=1$.

For all these letters $B$, set the layer to the letter's
$\eta$ on **every left output** and increment the previous
layer on every right output. The last letter $a$ acts only
on the label $(0,0)$. It sends its layer zero to $(1,0,0)$
and all its other layers to $(0,0,1)$. Every letter is
singular. Each letter of $B$ has defect $hr(k-1)$.

## The rooted restriction

The exchanges and rotation act transitively on labels.
For a prescribed left output, choose the last letter with
the prescribed layer and first route the input to the
predecessor label. For a right output in block $j$, start
in block $h-1$ with the prescribed position and an appropriate
layer, then use $b_{h-1}\cdots b_{j-1}$ in increasing order.
This proves strong connectivity of $B$. Different labels
never coalesce and every fibre can reach a left output.
Consequently $G(B)$ is complete multipartite with the stated
parts, and one letter already collapses a whole fibre.

Deleting $b_i$ for $i\ge1$ leaves the two sides of that block
cut closed even under $a$. Deleting $c$ preserves positions.
Without $b_0$ the states of block zero with nonzero layer
are closed, as are all other blocks together. Thus every
proper rooted subalphabet of the full DFA must be $B$.

## A quadratic visit cost

In the image of $Q$ under any word track the original blocks
that have never been sent to a left output by a letter of $B$.
For an initial right block its full set of positions and
layers is transported intact up to that event, since $a$
fixes the right side. While still on the right, such blocks
remain distinct. After the first $B$-letter, if no $a$
preceded it, exactly $h$ intact blocks occupy the right side,
even if the boundary exchange was used. For a word whose
first letter is $a$, all $h$ original right blocks remain
intact after that first letter as well.

From time one follow just these $h$ blocks until each first
reaches the left. The sum of the positive distances of their
current indices from $h-1$ starts at
$C=h(h+1)/2$. It decreases by at most one per letter, since
an exchange moves at most one block left by one position.
Thus any word of positive length at most $C$ has an intact
right block. This also holds at time zero. A reset and a
$B$-word collapsing every fibre therefore cost at least $C+1$.

Begin with $b_0$ and for $j=h,\ldots,2h-1$ in turn use
$b_{j-1}b_{j-2}\cdots b_{h-1}$. This realizes $C+1$ and
collapses every fibre. We now have at most one point per
label. Two occupied labels in distinct blocks can be sent
to $(1,0)$ and $(0,0)$ at cost $O(h+r)$ by exchanges and
rotations. Bring the first block to zero, adjust its position,
then move the second block to one, exchange them and adjust
the second position at zero. Apply $b_0$ to set both layers
to zero, then $a$ to merge. All occupied labels still have
at most one point. If all remaining labels lie in one block,
move one to $(0,0)$ with layer zero by routing it to $(1,0)$
and ending with $b_0$. Apply $a$. This moves that point into
a different block and allows the preceding merger. At most
$2hr-1$ such reductions prove synchronization, minimality and
the stated upper bound.

## Incompatible choices and coverage

Use the suffix $u=b_0$. All left domains are singletons,
with layer zero. All right domains have $k$ points. In the
image of $Q$ under any $B$-word, each output block either
has all layers at each position or has one common layer
at all positions. This follows by induction since each
block has a unique input block. In particular, different
layers in one right block cannot be forced simultaneously.

Conversely, to force any layer on a whole right block $j$
end with a letter writing the appropriate layer on the
left, then $b_{h-1},\ldots,b_{j-1}$ and finally $b_0$.
Choose the written layer allowing for all increments.
This uses at most $h+2$ letters and leaves every other
right block full. A prescribed point there can also be
forced by prefixing a word through $n$ that forces a
predecessor. This preserves every earlier forced value.
For $L\ge2n+1$ the only prohibitions in the domains are
therefore unequal layers within a right block. No domain
has size two. The conflict graph on large domains before
removals is $h$ copies of the clique on $r$ vertices.
Its tree-depth is $r$, since a clique must lie on a chain.
Thus for bounded $r$ the [forest theorem](thm-part-conflicts.md)
applies at linear cost even with unbounded $k$. Here one
can also simply choose equal layers per block at any $r$.

For every list collapsing an input fibre onto a prescribed
left point $y$, every listed word is nonempty. Its last
letter prescribes the layer of $y$ on **all** left blocks.
Even the union of the images misses at least $hr(k-1)$
points. Half of the destinations are left, so the mean
loss is at least $hr(k-1)/2$ for all list sizes and lengths.
For fixed $k,r$ it is linear in $n$.

## Transitivity obstruction for all short words

Every nonempty word on the full alphabet leaves a partial
fibre, meaning a label with between one and $k-1$ points.
A last letter of $B$ gives such a fibre if any left output
is occupied. Otherwise it transports all occupied fibres
without changing their sizes. A last $a$ does nothing when
$(0,0)$ is empty. If that label contains a nonzero layer,
it leaves a singleton there. If it contains only layer zero,
the preceding letter must be $b_0$, since no other letter
outputs layer zero there. Thus $(1,0)$ was empty or occupied
only in layer zero, and $a$ leaves a singleton there. This
proves the assertion by induction from the full state set.

Every word $w$ through length $C$ also has a full fibre in
its image. For nonempty $w$, any word permuting that image
takes full fibres to full fibres. While $k$ points stay
distinct, their fibre cannot enter the left under $B$ or be
the label $(0,0)$ under $a$, since $k\ge3$. The union of
full fibres is therefore nonempty, invariant and proper.

Likewise call an input fibre intact for $w$ if its points
are in distinct kernel classes. They must map under $w$
onto a full fibre. Every word permuting the kernel classes
takes an intact fibre to another such fibre by the same
distinctness argument. The union of classes meeting intact
fibres is nonempty and proper, since no such class can
correspond to an output in a partial fibre. For empty $w$
only the identity can permute all states, as all letters
are singular. Thus both [transitive actions](thm-local-returns.md)
fail below $C+1$. The [checks](calc-part-conflicts.md)
verify the finite controls directly.
