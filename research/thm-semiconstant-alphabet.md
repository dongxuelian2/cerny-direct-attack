---
id: T-SEMICONSTANT-ALPHABET
status: proved
statement: "Every inclusion-minimal synchronizing alphabet on n≥2 states consisting of permutations and semiconstants A→y has at most n letters. At equality under strong connectivity, if k is the number of permutation orbits, every orbit has size ≥2 and there are n−k permutation letters and k semiconstants, except possibly for n=4 and k=1. For n≠4 the permutations are the individual edge transpositions of a tree on each orbit."
requires: [D-DELETION-KERNELS, L-SEMICONSTANT-SPLIT, L-SEMICONSTANT-GRAPH, L-DELETION-SINK]
---

# The sharp alphabet bound for permutations and semiconstants

[Map](main-deletion.md) · Uses [D-DELETION-KERNELS](def-deletion-kernels.md),
[L-SEMICONSTANT-SPLIT](lem-semiconstant-split.md),
[L-SEMICONSTANT-GRAPH](lem-semiconstant-graph.md) and
[L-DELETION-SINK](lem-deletion-sink.md)

We count original letters. A semiconstant $A\to y$ contributes
one letter, even if we use several of its arcs $x\to y$ for $x\in A$.
The [sink reduction](lem-deletion-sink.md) reduces the upper bound to
strong connectivity since restrictions to closed subsets stay in the
class. A one-state sink in that reduction leaves at most $n-1$ letters.
Assume henceforth that the state digraph is strongly connected.

## Two counts for the permutation letters

Let $O_1,\ldots,O_k$ be the orbits of the permutation letters,
of sizes $m_1,\ldots,m_k$. Choose an inclusion-minimal subset $P$
of those letters with the same orbits and let $H$ be its group.
Write $p=|P|$. Starting with the trivial group, one can always
choose a letter of $P$ joining two current orbits until all desired
orbits have formed. Minimality gives $p\le n-k$. If $p=n-k$, each
letter is a single transposition. Indeed one can start with any
of them and it must decrease the orbit count by just one. Their
edges form a tree on each orbit. These transpositions generate
independent symmetric groups there, by conjugating along paths.

For a selection of semiconstants use the graph $\Gamma$ of the
graph lemma with group $H$. The **orbit digraph** has an arc
$i\to j$ if some selected move goes from $O_i$ to $O_j$. With all
semiconstants this digraph is strongly connected since the original
automaton is. If a selection still has this property, every terminal
component of $\Gamma$ meets every orbit. Indeed each arc of the
orbit digraph can be followed from any point of its source orbit
by taking a suitable conjugate. The union of terminal components
is $H$-invariant, so it is all of $Q$. The components give an
$H$-invariant partition into $r$ blocks on which $H$ acts transitively.

For such a partition, $r$ divides every $m_i$ by transitivity on
$O_i$ and on blocks. First select at most $r-1$ letters of $P$ for
transitivity on blocks. Every resulting orbit inside $O_i$ meets
each block and hence has size at least $r$. Finishing the construction
of all the original orbits therefore gives

$$
 p\le r-1+\sum_i(m_i/r-1)
   = n-k-(r-1)(n/r-1).                                  \tag{1}
$$

## Completing a strongly connected orbit digraph

Suppose the current selection with $P$ has $r>1$ components as
above. Some remaining letter fails to permute the blocks, since
otherwise a reset would act by a permutation on them. If it is
a semiconstant, it has a move between two blocks. If it is a
permutation, it sends two points of one block into different
blocks. In this case adding it to the permutation group also puts
the translated paths between those points into $\Gamma$.

In either case the new graph still has a strongly connected orbit
digraph and every component is terminal. Thus some old blocks have
joined. The new partition is a coarsening invariant under $H$,
so every new block contains equally many old ones. Hence the number
of blocks decreases by a factor at least two. At most
$\lfloor\log_2 r\rfloor$ further letters suffice to synchronize by
the graph lemma. Every synchronizing selection must use all letters.

## One permutation orbit

For $k=1$ start with $P$ and any one semiconstant. Its nonloop
arc gives $n/r\ge2$. By (1) the size is at most

$$
 n-(r-1)(n/r-1)+\lfloor\log_2 r\rfloor\le n .
$$

At equality either $r=1$ and $p=n-1$, or $r=2$ and $n=4$,
using $\log_2 r<r-1$ for $r>2$.

## Several orbits and a complete set of arcs

Suppose $k\ge2$. A singleton orbit gives the stronger bound $n-1$.
Select $P$ and the labels of a directed tree toward that orbit in
the orbit digraph. The tree costs at most $k-1$ letters and lifts
to paths from every point to the singleton. The graph lemma applies
even if the resulting state digraph has lost strong connectivity.

Now suppose some move $x\to y$ between distinct orbits has the
property that its $H$-translates cover the entire ordered product
of those orbits. Take a simple directed cycle containing the move
at the orbit level. Choose one move per arc of the cycle, using the
specified move, and a forest feeding all other orbits into it.
These cost at most $k$ letters. In the lifted cycle all states on
the cycle orbits can reach each other. Each arc has a representative
from every source and into every target, and the specified arc
allows any source to go to any target. One can follow the cycle
forward to that arc and choose the rest of a route backwards from
the desired endpoint. All remaining states can enter the cycle.
This proves $|\Sigma|\le p+k\le n$, with equality requiring
$p=n-k$ and exactly $k$ singular letters.

## Several orbits without such a move

Order the orbits along a directed spanning tree outward from one
orbit. Make the first orbit transitive using at most $m_1-1$
letters of $P$. When reaching each next orbit $O_i$, the already
chosen group acts nontrivially on it. Indeed, it is transitive
on the parent orbit. If it fixed $O_i$ pointwise, it would send
a chosen tree move to every source in the parent orbit with its
target fixed. Translating by $H$ then gives every target as well,
contrary to the case assumption. So making $O_i$ transitive uses
at most $m_i-2$ new letters. This gives

$$
 p\le n-2k+1.                                            \tag{2}
$$

Choose moves on two directed spanning trees of the orbit digraph,
one inward and one outward at the same root. They give strong
connectivity there with at most $2k-2$ semiconstants. For $r=1$
components upstairs, (2) gives $|\Sigma|\le n-1$. For $r\ge2$,
apply (1) and the completion procedure to obtain

$$
 \begin{aligned}
 |\Sigma|&\le n+k-2-(r-1)(n/r-1)+\lfloor\log_2 r\rfloor\\
         &\le n+k-2-(r-1)(k-1)+\lfloor\log_2 r\rfloor
          \le n .
 \end{aligned}
$$

The last comparison uses $(r-1)(k-1)-(k-2)\ge r-1$.

## The possible equality in the last case

Equality forces $r=2$, $n=2k$ and $p=1$. All orbits have two
points and the one chosen permutation interchanges them in every
orbit. An additional permutation must flip a nonempty proper subset
of these orbits. Some orbit arc crosses that cut, so with these two
permutations its translates cover the entire product. The cycle
argument gives $|\Sigma|\le k+2$. Thus equality requires $k=2$,
$n=4$ and precisely two permutation and two singular letters.
The two permutations together then generate the independent flips.

If the simultaneous flip is the only permutation, label the two
points in every orbit by bits. Every orbit arc, including a loop,
has a bit change attached to the chosen move. Its translates allow
both sources and have the same change. The full $\Gamma$ is strongly
connected. A path from a point to its mate gives a closed walk of
odd bit change, so some simple directed cycle has odd change by
splitting the walk at repeated vertices. That cycle lifts to a
single directed cycle on both points of all its orbits. With a
forest into it we use at most $k$ singular letters. Hence
$|\Sigma|\le k+1<2k$.

This proves the bound and the asserted restrictions on equality.
The [classification](thm-semiconstant-equality.md) determines the
singular letters and gives examples attaining $n$ for every $n\ge3$.
