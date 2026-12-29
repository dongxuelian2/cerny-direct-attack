---
id: T-PAIR-INCIDENCE
status: proved
statement: "Let X=binom(Q,2) in a synchronizing DFA. Suppose each part of two partitions A,B of X is strongly connected by arcs with both endpoints in that part, realized by words of length ≤L (L≥1). Put m(A,B)=∑_{U∈A}max_{V∈B}|U∩V|. Then the largest merging distance D is ≤2L(m(A,B)+m(B,A)), hence rt≤2L(n−1)(m(A,B)+m(B,A)). For any simple graph with edges bijecting to X and the same routing within every star, D≤3L times its vertex count."
requires: [D-DELETION-KERNELS, T-PAIR-RETURN-COVER]
---

# Two partitions of the pair digraph

[Map](main-deletion.md) · Uses [D-DELETION-KERNELS](def-deletion-kernels.md)
and [T-PAIR-RETURN-COVER](thm-pair-return-cover.md)

For each part $U$ the transitions on it can be chosen separately.
Their endpoints lie in $U$. For a transition represented by a word,
intermediate pairs during that word may lie elsewhere. A directed
path within the part requires at most $|U|-1$ transitions between
any specified endpoints. We charge $L$ per transition.

## An incidence graph with multiplicities

Take the disjoint union of the two partitions as the vertex set of a
bipartite multigraph. Each $e\in X$ supplies an edge between its two
parts. A vertex $v$ has degree $s_v$ equal to the size of its part,
counting multiplicities. Put $m_v$ equal to the largest multiplicity
to any one neighbour. Set $M_K=\sum_{v\in K}m_v$ in a connected
component $K$ of this multigraph.

Consider two edges of $K$. In the underlying simple graph take a
shortest path from an endpoint of the first to an endpoint of the
second, allowing a path of one vertex. Let $P$ be its vertex set.
Each vertex $z$ in $K$ has at most two distinct neighbours on $P$.
The indices of any two of them differ by at most two, by the shortcut
through $z$, and have the same parity, by bipartiteness. It follows that

$$
 \sum_{v\in P}s_v
 =\sum_{z\in K}\sum_{v\in P}\operatorname{mult}(z,v)
 \le 2 M_K .                                             \tag{1}
$$

Choose one edge at each step of the path. From the first given edge
to the last, each consecutive pair of edges now shares a vertex $v$
of the path. Route within its part for at most $L(s_v-1)$ letters.
This works in either direction, using directed paths throughout. The
diameter of the pairs represented by $K$ is at most $L(2M_K-1)$.
They form a partition of $X$ as $K$ varies, so the distance cover gives

$$
 D\le\sum_K\bigl(1+L(2M_K-1)\bigr)
 \le 2L\sum_v m_v .
$$

That sum is $m(\mathcal A,\mathcal B)+m(\mathcal B,\mathcal A)$.

For a simple incidence graph without bipartiteness the same proof
gives at most **three** neighbours on the path and hence $3L$ times
the number of vertices. More generally this last argument applies
whenever the pairs biject to the edges of a simple graph and each
vertex's incident edges form a mutually routable part with the
specified transition cost. Isolated vertices may be discarded.

## Deletion semigroups and a quantitative exception

For $B\subseteq\Sigma$ let $\mathcal C(B)$ be the strongly connected
components of the directed graph on $X$ using only $B$-arcs with
distinct outputs. These are the mutual-reachability classes of the
action of $S(B)$ on pairs before a collision. They partition **all**
of $X$, including the pairs mergeable under $B$. A path between points
in the same component can stay inside it, so $L=1$ works for any two
such partitions, including $\mathcal C(B_a),\mathcal C(B_b)$.

If $\operatorname{rt}\ge\varepsilon n^3$, every choice of the two
partitions in the theorem has

$$
 \max(m(\mathcal A,\mathcal B),m(\mathcal B,\mathcal A))
 \ \ge\ \frac{\varepsilon n^3}{4L(n-1)} .
$$

Equivalently, in some direction, choosing just one partner per part
captures at least this many pairs in the intersections. Conversely,
if there are $o(n^2/L)$ parts in total and all intersections have
bounded size, then $\operatorname{rt}=o(n^3)$. The weighted estimate
also allows some large intersections.

The [point stabilizer bound](thm-pair-stabilizers.md) uses a single
simple incidence graph with a different subalphabet for each state.
The [local overlap lemma](lem-pair-overlap.md) tests the intersection
containing each given pair and bounds the number of levels where the
test can fail.
