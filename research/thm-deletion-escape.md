---
id: T-DELETION-ESCAPE
status: proved
statement: "In a synchronizing DFA let H be an intersection of kernel graphs of subalphabets with finite mergers bounded by h, and t_k=max_{|S|=k} min_{e⊆S, |e|=2} μ(e), 2≤k≤n. Start F₀ with pairs in k-cliques of H. At p choose words through length L≥1 fixing p. Keep in F_{d+1} pairs staying in F_d under every sequence at either one fixed endpoint, including the empty sequence. Among the point stabilizer strong components on Q∖{p} count only those C with {p,q}∈F_d for every q∈C. Let v count these components over all p, b_s sum their sizes for |C|<s. Then t_k≤h+dL(n−1)+2L(n−2)+min(3Lv,2b_s+18L|F_d|/s) for d≥0 and s>0."
requires: [D-DELETION-KERNELS, T-DELETION-CLIQUES, T-PAIR-STABILIZERS, T-PAIR-INCIDENCE]
---

# Escaping a family of common cliques

[Map](main-deletion.md) · Uses [D-DELETION-KERNELS](def-deletion-kernels.md),
[T-DELETION-CLIQUES](thm-deletion-cliques.md),
[T-PAIR-STABILIZERS](thm-pair-stabilizers.md) and
[T-PAIR-INCIDENCE](thm-pair-incidence.md)

The component count can discard even a large number of singleton
components. The test is directed. Moving one point into a forbidden
pair suffices, with no requirement on the cost of returning.

## Alternating the fixed endpoint

Write $X=\binom Q2$. For each $p$ choose a list of words of length at
most $L$ fixing $p$, possibly empty. Let $R_p(q)$ consist of all states
reachable from $q$ by a sequence from that list. Include $q$ itself
and include $p$ if reached. Define

$$
 F_{d+1}=\{pq\in F_d:
    \{p,z\}\in F_d\ \forall z\in R_p(q),\
    \{q,z\}\in F_d\ \forall z\in R_q(p)\}.
$$

A singleton always fails the membership test. Each reachability test
costs at most $L(n-1)$ letters by taking a simple path. The initial
$F_0$ uses all edges in copies of $K_k$ in $H$, with $H=K_n$ for the
empty intersection. Thus $F_d$ tests every choice of up to $d$ runs,
each fixing one current point for the duration of the run.

Let $J_i$ have edges with merging length at least $i$. For every $d$,

$$
 i>A:=h+dL(n-1)
 \quad\Longrightarrow\quad
 \text{every edge in a }k\text{-clique of }J_i\text{ belongs to }F_d .
 \tag{1}
$$

The case $d=0$ follows from $J_i\subseteq H$ for $i>h$.
For the induction step realize an arbitrary reachable endpoint within
the cost above. This same word maps the entire clique injectively to a
clique at a level decreased by at most that cost. Apply the previous
step. In particular, if a pair from such a clique can be taken outside
$F_d$ in $z$ letters, then $i\le A+z$, also when the word merges it.

## Counting only components inside the test

Use the simple incidence graph on vertices $(p,C)$ from the stabilizer
theorem. Its edges are the unordered pairs. Mark a vertex if **any**
of its incident edges lies outside $F_d$. The remaining $v$ vertices
are called unmarked. Their degrees sum to at most $2|F_d|$. From any
edge incident with a marked vertex we can reach an edge outside $F_d$
within $L(n-2)$ letters, by routing inside its original strong component.

For each $1\le i\le t_k$ select an edge $e_i$ of merging length $i$
in a $k$-clique of $J_i$, by the clique theorem. We count the indices

$$
 i>A+2L(n-2).                                            \tag{2}
$$

Both endpoints of $e_i$ in the incidence graph are unmarked.
First allow some edges to be erased, leaving every surviving unmarked
vertex with at least $1/\lambda$ of its original degree, $\lambda\ge1$.
Keep all marked vertices. Erasing a vertex erases all incident edges.
Each erased edge accounts for at most one selected index.

Take a component $K$ induced by the surviving unmarked vertices,
and count indices in (2) whose edge survives in $K$.

* If $K$ has no remaining edge to a marked vertex, each surviving
  degree there is internal. On a shortest path between endpoints of
  two edges the sum of surviving degrees is at most $3|K|$, by the
  simple incidence argument. The original degrees sum to at most
  $3\lambda|K|$. We can still route within the original stars, including
  through erased edges. Thus the diameter costs at most
  $L(3\lambda|K|-1)$, accounting for at most $3\lambda L|K|$ distinct
  merging lengths.
* Otherwise take a shortest surviving path from an endpoint of $e_i$
  to a marked vertex. Up to but excluding its last unmarked vertex,
  every vertex on the path has all surviving neighbours in $K$.
  By the same shortcut argument each vertex in $K$ has at most three
  neighbours on this path. Routing up to the last unmarked vertex
  therefore costs at most $3\lambda L|K|$. At that vertex route to
  the edge to the marked vertex, then to an edge outside $F_d$, paying
  at most $2L(n-2)$ more. By (1),
  $i\le A+2L(n-2)+3\lambda L|K|$. This accounts for at most
  $3\lambda L|K|$ indices in (2).

Here $h,L,d$ can be taken integral, by rounding the first two down and
using the integer number of runs. The two endpoint costs occur in one
common initial interval, charged once across **all** components.

With no erasures and $\lambda=1$ this proves the $3Lv$ estimate.
For the second estimate erase just the unmarked vertices of degree
less than $s$ initially, costing at most $b_s$ edges. Continue erasing
unmarked vertices retaining less than a third of their original degree.
Each additional edge erased at a vertex costs more than two previously
lost incidences there on average. A lost edge can be charged only at
its second endpoint. As in the stabilizer theorem the total erasure
cost is at most $2b_s$. This gives $\lambda=3$ and at most $2|F_d|/s$
surviving unmarked vertices, proving the other estimate.

## Consequences

For $k=2$, $h=0$ and $H=K_n$, a component where the moving point
can reach the fixed point always disappears by $d=1$. If $u_p$ counts
the components from which $p$ is unreachable at anchor $p$, then

$$
 D=t_2\le 3L(n-1)+3L\sum_p u_p .
$$

Testing both directions at once can discard still more pairs, as
in the [directed block example](ex-deletion-directed.md).

For general $k$, the elementary bound
$\operatorname{rt}\le (k-2)\binom n2+(n-k+1)t_k$ allows us to take
$k=o(n)$ and only test cliques of size $k$. Subcubic reset follows
whenever $h=o(n^2)$, $(d+2)L=o(n)$ and either $Lv=o(n^2)$ or
$b_s=o(n^2)$ for some $s$ with $L=o(s)$. The
[cubic obstruction](thm-deletion-obstruction.md) gives the converse
necessary conditions with explicit constants.
