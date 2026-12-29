---
id: T-RANK-TWO-SUPPORT
status: proved
statement: "In an inclusion-minimal synchronizing alphabet on n≥3 states, a rank-two word w using at least two distinct letters omits at most n−2 letters. Thus |Σ|≤n+max(0,|supp(w)|−2) for every rank-two word. In particular |Σ|≤n whenever some rank-two word uses at most two letters, with arbitrary ranks for the individual generators."
requires: [D-DELETION-KERNELS, T-RANK-TWO-ANCHOR, T-MINIMAL-ALPHABET, L-RANK-TWO-TREE, L-RANK-TWO-SWITCHES, L-RANK-TWO-COMPONENTS]
---

# A rank-two word supported on two or more letters

[Map](main-deletion.md) · Uses [D-DELETION-KERNELS](def-deletion-kernels.md),
[T-RANK-TWO-ANCHOR](thm-rank-two-anchor.md),
[the sink bound of T-MINIMAL-ALPHABET](thm-minimal-alphabet.md),
[L-RANK-TWO-TREE](lem-rank-two-tree.md),
[L-RANK-TWO-SWITCHES](lem-rank-two-switches.md)
and [L-RANK-TWO-COMPONENTS](lem-rank-two-components.md)

By the anchor theorem at most $k=n-1$ letters are omitted.
Suppose equality holds with $B=\operatorname{supp}(w)$ of
size at least two. Use $E_0,\ldots,E_{k-1}$ for the ordered
tree, $E_k$ for the final same-sign pair, and $a_i$ for the
omitted letter sending $E_{i-1}$ to $E_i$. Every letter other
than $a_{i+1}$ preserves $H_i$, the opposite-sign pairs within
components of the forest through $E_i$.

Choose two letters $b,c\in B$ and their cuts $C,D$ with
indices $d<e<k$, relabelling as needed. Thus $k\ge3$.
Only $a_d,b$ can change membership in $C$, and only $a_e,c$
in $D$. In particular $b,c$ must change their respective cuts.
Call a cut early if its endpoint count is one strictly before
its index and zero thereafter, and late if these counts
are interchanged.

Write $U,V$ for the components before the last tree edge,
with $a_k$ reversing signs on $U$ and preserving signs on $V$.
Let $h$ be the number of initial disjoint edges as in the
components lemma.

## The second cut cannot be late

Suppose $D$ is late. Every point of $D$ has the same sign.
Indeed its first occurrence is a single endpoint of $E_e$.
For $e<i<k$, the letter $a_i$ preserves signs globally, as
follows.

* If $C$ is early it fixes both endpoints of $E_0$, since it
  preserves that edge and its endpoints differ in membership.
* If $C$ is late it fixes the unique point of $C$ among the
  vertices seen through $E_d$. It preserves membership in $C$
  and $H_d$ because $i\ge d+2$.

In either case it has a fixed point and permutes the two signs.
Since it also preserves $D$, its destination on the single
$D$-endpoint has the same sign. This proves the assertion
by following the ordered edges. Now $a_k$ preserves $D$,
so $D\subseteq V$.

We have $E_0\subseteq U$. For $h=1$, the last tree edge
joins a new vertex to an endpoint of $E_0$, and this new
vertex must lie in $D$. It is a singleton in $F_{k-2}$,
so the component containing $E_0$ is $U$. For $h\ge2$, the
first two edges lie in different components of $F_{k-2}$.
The letter $a_1$ preserves these components as an equivalence
since $k\ge3$, and takes $V$ into $V$ because it preserves
$D$. It takes $E_0$ to $E_1$, so $E_0$ cannot lie in $V$.

If $C$ is early then $a_k$ fixes the endpoints of $E_0$
separately, contradicting the sign reversal on $U$. Hence
$C$ is late. The first $C$-point on $E_d$ is fixed by $a_k$
by the unique-point argument above, since $d\le k-2$.
Thus $E_d\subseteq V$. For $d<i<e$ the letter $a_i$ takes
$V$ into itself by preservation of the components and of $D$,
so $E_i\subseteq V$. For $e\le i\le k-2$ the same inclusion
holds as $E_i$ meets $D$. Every vertex of $U$ lies on an edge
through $E_{k-2}$ because $U$ is connected and contains $E_0$.
Thus $C\subseteq V$ too.

Every letter of $B$ preserves the component equivalence and
at least one of the nonempty sets $C,D$ by membership. Hence
every such letter takes $V$ into $V$. This contradicts
$Qw=E_0\subseteq U$.

## An early second cut forces single attachments

Now $D$ is early. The letter $a_k$ fixes the endpoints of
$E_0$ separately, so $E_0\subseteq V$. Suppose $h\ge2$.
Then $E_1\subseteq U$, and $a_k$ must take $E_1$ to $E_0$
or $E_1$, since $H_1$ consists of just the two disjoint edges.
The second option cannot reverse signs since $E_1$ crosses
$D$ and membership is fixed by $a_k$.

The first option requires $d>1$, since for $d=1$ the two
edges have different $C$-counts. For $d>1$, the letter $a_1$
fixes membership in both cuts and preserves $H_d$. Among
the vertices seen through $E_d$ there is a point whose pair
of membership bits occurs exactly once. To verify this,
the initial $d$ edges all cross $D$ and have the same
$C$-count. For $C$ late their two bit pairs are $00,01$.
For $C$ early the bits could in principle be $00,11$ or
$10,01$, but $a_1,\ldots,a_{d-1}$ preserve both bits,
so the same two pairs occur throughout. At $E_d$ the
$C$-count changes by one, while $D$ is still crossed.
Thus at least one new bit pair occurs, and just once.

Consequently $a_1$ fixes that point, so it preserves signs
globally. It takes $E_0$ to $E_1$ preserving both sign and
membership in $D$. Therefore $a_k$ cannot take $E_1$ back
to $E_0$ preserving $D$ while reversing signs. This proves
$h=1$.

Each edge from $E_1$ through $E_{k-1}$ now joins a new point
to an endpoint of $E_0$. Call the latter its old endpoint.
For $2\le i<k$, $a_i$ permutes $E_0$ and takes the old
endpoint of $E_{i-1}$ to that of $E_i$.

## The first cut

If $C$ is late, write $E_0=\{x,y\}$ with $y\in D$ and
$x\notin D$. There are at most three realized membership
tuples. Indeed the endpoint counts of each tuple are constant
within the three index ranges cut out by $d,e$, including
$E_k$, since all other steps preserve both bits. The $p_i$
form a basis, so the independent indicators of realized
tuples span dimension at most three. We already have $00,01$
on $E_0$ and $10$ on $E_e$. Thus $C$ and $D$ are disjoint.
For $d\le i<e$ the old endpoint of $E_i$
must be $y$, since the new vertex belongs to $C$ and the
edge crosses $D$. For $e\le i<k$ the old endpoint is $x$
since the edge misses $D$. All the earlier old endpoints
from $E_1$ to $E_{d-1}$ are also $y$, since $a_2,\ldots,a_d$
fix both endpoints of $E_0$ by the cut $D$. Thus $D=\{y\}$.
The letter $c$ preserves $C$ and $H_d$ and fixes the first
point of $C$. It therefore preserves signs, and fixes $y$
as it preserves $E_0$. Outside $C$ all points other than
$y$ have the sign of $x$, being attached to $y$ or equal to
$x$. No point of $C$ can enter $\{y\}$ under $c$. This makes
$c$ preserve $D$, a contradiction.

Finally suppose both cuts are early. All letters other than
$a_1$ preserve $E_0$ and at least one cut separating its
endpoints. They fix the two endpoints individually. Thus
all the old endpoints are the same vertex $x$ of $E_0$.
Even $a_1$ fixes $x$, since $E_0$ and $E_1$ both cross $D$,
share $x$, and $a_1$ preserves $D$. There is a common fixed
point. The sink bound gives $|\Sigma|\le n-1$, contrary
to $|\Sigma|\ge n+1$.

This excludes equality in the omitted-letter bound for
$|B|\ge2$. The case $|B|=1$ uses the anchor estimate directly.
The [finite controls](calc-rank-two-tree.md) test the edge
orders and cut conditions separately.
