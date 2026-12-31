---
id: E-ORBIT-INTEGER
status: proved
statement: "For m>2k≥4 there is a strongly connected minimal synchronizing all-singular alphabet on m+2k states with a set P of size m such that for every X⊆Q∖P of size <k one letter fixes X pointwise and cycles P, but for some k-set no nonempty word does both. Separately, on m+2 states for even m≥32, a transitive cyclic action on P can give an exact average on P while replacing the P row by ones raises one test from ≤2 for all cyclic translates to 3."
requires: [D-ACTIONS, D-DELETION-KERNELS]
---

# How many outside points have to stay fixed?

[Map](main-deletion.md) · Uses [D-ACTIONS](def-actions.md)
and [D-DELETION-KERNELS](def-deletion-kernels.md)

## A minimal alphabet with no permutation letters

Write $P=\mathbb Z/m$ and add $k$ pairs $O_j$ for $1\le j\le k$.
The letter $a_j$ advances $P$ by one, sends both points of $O_j$
to $j\in P$ and fixes all the other outside points. The letter
$f$ sends $2j-1,2j$ bijectively to $O_j$ for each $j$ and fixes
all remaining points. Each letter is singular. The cycles on
$P$, entrances by $f$ and exits by $a_j$ give strong connectivity.

Let $v=a_1\cdots a_k$. Then $Qv=P$, and each outside point
ends at $k$. The word $fv a_1^{m-k}$ acts on $P$ by sending
$1,\ldots,2k$ to zero and fixing the remaining points.
Use powers of $a_1$ before and after to obtain each rotated
version of this fold on $P$. Starting on $P$ with the full set,
apply the folds with targets $m-1,m-2,\ldots,1$ in order.
At each step the target's cyclic successor is removed and
nothing outside the target is added. The first fold removes
zero, then each step leaves the current set inside the interval
from $1$ to the new target, since the target is in that interval.
This gives synchronization. Without $f$ the action on $P$
is by permutations. Without $a_j$ the two points in $O_j$
are fixed by every remaining letter. This proves minimality.

Every set of fewer than $k$ outside points misses some pair
$O_j$, so $a_j$ supplies transitivity while fixing the set.
Choose one point from every pair. No nonempty word fixing all
the chosen points can permute $P$. Such a word would permute
the union of $P$ and the chosen points, so its first letter
would have to act injectively there. Each $a_j$ identifies a
chosen point with a point of $P$, and $f$ does so as well.

This example separates the hypotheses on prescribed points.
The short word $v$ also gives a direct application of the
[return theorem](thm-local-returns.md).

## A correlated action with two outside points

Let $P=\mathbb Z/m$ with $m\ge32$ even. Let $a$ act by a step
on $P$ and interchange the two remaining points $u,v$.
Put $H=2$. Start with one unit on each point of $P$. Use a map
$f$ taking $0,1$ to $u$ and each pair $2i,2i+1$ with $i\ge1$
to $2i$. Fix $u,v$. The output row has two units at $u$, two
at each nonzero even point and zero elsewhere. Its outside
part is $\beta=2[u]$.

Test the set $Y=\{1,u\}$ at cap two. This can be a singleton
preimage, using the unit $h$ taking $u$ to $1$. For every
even power of $a$ the translated row gives two on $Y$ from
$u$ alone. For odd powers it gives at most two from $P$ alone.
The uniform average over powers therefore respects the cap.
Replacing the entries on $P$ by ones while retaining $\beta$
gives **three** on $Y$.

Here $4rH^2=32\le m$. The stabilizer of $u$ has the parity
classes on $P$ as its two orbits. Thus transitivity on $P$
alone fails the single-test implication used to pass to the
next integer row in the [extension lemma](lem-orbit-integer.md).
This calculation concerns that local implication only. It
makes no assertion of a large reset time or of feasibility
against every other test.
