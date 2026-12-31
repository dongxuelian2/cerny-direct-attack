---
id: L-PAIR-OVERLAP
status: proved
statement: "Represent the unordered pairs of a synchronizing DFA bijectively by the edges of a loopless multigraph, with strong routing inside each star at cost ≤L original letters per arc, L≥1. Write d_v for degree with multiplicity and m(e) for the multiplicity between the endpoints of e. If Y consists of edges e=uv with m(e)≤α min(d_u,d_v), α>0, then |{μ(e):e∈Y}|≤2√(cLα)∑_{v incident with Y} d_v. Take c=2 for bipartite graphs and c=3 in general."
requires: [D-DELETION-KERNELS, T-PAIR-INCIDENCE, T-PAIR-RETURN-COVER]
---

# How many distances can have small local overlap?

[Map](main-deletion.md) · Uses [D-DELETION-KERNELS](def-deletion-kernels.md),
[T-PAIR-INCIDENCE](thm-pair-incidence.md) and
[T-PAIR-RETURN-COVER](thm-pair-return-cover.md)

The multiplicity test uses the intersection **at the pair being
counted**. A large intersection with an unrelated part need never
enter the estimate. The proof works for any subset $Y$ passing the test.

## Pruning by a fraction of original degree

Put $S=\sum_{v\text{ incident with }Y}d_v$ and choose $0<\beta\le1$.
Start with the graph containing only edges in $Y$. As long as a vertex
$v$ has current degree less than $\beta d_v$, erase it and its remaining
edges. Each vertex pays once, so at most $\beta S$ edges are erased.
Count their merging lengths individually.

Let $K$ be a surviving connected component and $s_v$ the surviving
degree at $v$. Between any two edges choose a shortest path of
endpoints in its underlying simple graph, with vertex set $P$. By the
shortcut argument each $z\in K$ has at most $c$ neighbours on this path.
The multiplicity of every surviving edge to $z$ is at most $\alpha d_z$.
Consequently

$$
 \sum_{v\in P}d_v
 \le \beta^{-1}\sum_{v\in P}s_v
 \le \frac{c\alpha}{\beta}\sum_{z\in K}d_z .
$$

Routing along this path uses the **original** stars. It costs at most
$L\sum_{v\in P}(d_v-1)$ letters. The number of distinct merging lengths
in the component is at most one plus the diameter, hence at most
$(cL\alpha/\beta)\sum_{z\in K}d_z$. The subtraction at one path
vertex absorbs the extra one. Summing yields

$$
 |\{\mu(e):e\in Y\}|\le (\beta+cL\alpha/\beta)S .
$$

Choose $\beta=\sqrt{cL\alpha}$ if this is at most one. Otherwise the
claimed estimate follows already from $|Y|\le S/2$.

## Two readings

Write $N=\binom n2$, so $S\le 2N$.

1. For partitions $\mathcal A,\mathcal B$ with the prescribed routing,
   take $U=\mathcal A(e)$ and $V=\mathcal B(e)$. At most
   $4N\sqrt{2L\alpha}$ distinct merging lengths can be represented by
   any pair for which $|U\cap V|\le\alpha\min(|U|,|V|)$.
2. In the simple [point stabilizer graph](thm-pair-stabilizers.md)
   take $\alpha=1/s$. At most $4N\sqrt{3L/s}$ distinct merging lengths
   can be represented by pairs $pq$ with both $|C_p(q)|\ge s$ and
   $|C_q(p)|\ge s$.

These bounds apply even if the exceptional pairs outnumber the other
pairs. One can discard their **levels** before selecting simultaneous
witnesses for many tests, as in the
[cubic obstruction](thm-deletion-obstruction.md).
