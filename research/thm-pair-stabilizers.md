---
id: T-PAIR-STABILIZERS
status: proved
statement: "In a synchronizing n-state DFA choose at each p words of length at most L (L≥1) fixing p. On Q∖{p} draw q→qw when qw≠p. Let c_p count strong components and C_p(q) be q's component. The largest merging distance D is ≤3L∑_p c_p and rt≤(n−1)D. For s>0 let b_s count ordered pairs (p,q) with |C_p(q)|<s. Then D≤2b_s+9Ln(n−1)/s. If rt≥εn³ with ε>0, for every L even using all such words, b_(18L/ε)≥εn²/4."
requires: [D-DELETION-KERNELS, T-PAIR-INCIDENCE, T-PAIR-RETURN-COVER]
---

# Moving one point while fixing the other

[Map](main-deletion.md) · Uses [D-DELETION-KERNELS](def-deletion-kernels.md),
[T-PAIR-INCIDENCE](thm-pair-incidence.md) and
[T-PAIR-RETURN-COVER](thm-pair-return-cover.md)

The words at $p$ may come from any of the deletion semigroups, or
from the full point stabilizer. The costs are in the original alphabet.
The choice $L=1$ uses just the letters fixing $p$. Keep isolated
vertices as singleton strong components.

## An incidence graph on point stabilizers

For each $p$ and each strong component $C$ of its displayed digraph
make a vertex $(p,C)$. Associate the unordered pair $\{p,q\}$ to the
edge between $(p,C_p(q))$ and $(q,C_q(p))$, using $C_p(q)$ for the
component containing $q$. This graph is simple. The two endpoint labels
recover $\{p,q\}$ and each pair is used once. Its edges incident with
$(p,C)$ correspond to exactly the pairs $\{p,x\}$ with $x\in C$.
They can be routed within this part by the chosen words, at most
$L$ letters per step. The simple-graph case of the incidence theorem
bounds $D$ by $3L\sum_p c_p$. Apply the distance cover for reset time.

In particular the number of strong components, **without weighting
by their sizes**, controls a global cost. The two coordinates can use
different words. Neither the other states' images nor the ranks of
these words enter the estimate.

## Paying once for exceptional pairs

Fix $s>0$. Remove vertices of original degree less than $s$ together
with their incident edges. The initial number $b$ of removed edges
is at most $b_s$. Next, as long as a vertex has less than a third of
its original degree left, remove it and its remaining edges.
If this step removes $j$ new edges, the vertex has already lost more
than $2j$ incident edges. Each lost edge can be counted this way at
most once, at its second endpoint to be removed. If $J$ is the total
number of new edges removed, $2J\le b+J$, hence $b+J\le2b_s$.

At each surviving vertex the original degree is at most three times
its current degree. In a surviving connected component $K$ the
shortest-path argument of the incidence theorem now costs at most
$L(9|K|-1)$ between any two of its edges, where $|K|$ counts vertices.
Indeed the sum of current degrees along the path is at most $3|K|$
and we may route using the original strong components, even through
deleted pairs. The total number of surviving vertices is at most
$n(n-1)/s$. Pay one for each deleted pair in the distance cover to get

$$
 D\le 2b_s+9Ln(n-1)/s.
$$

## Consequences at cubic scale

If $\operatorname{rt}\ge\varepsilon n^3$, then for every integer $L\ge1$,

$$
 \sum_p c_p\ge\frac{\varepsilon n^3}{3L(n-1)},\qquad
 b_{18L/\varepsilon}\ge\varepsilon n^2/4 .
$$

The second estimate follows by substitution and $D\ge\varepsilon n^2$.
It retains a constant fraction of ordered pairs as $L$ grows. These
pairs may depend on $L$. In the other direction, $b_s=o(n^2)$ and
$L=o(s)$ suffice for subcubic reset. With $L=1$, mean component count
$o(n)$ already suffices by the first bound. A
[minimal family of singular letters](ex-deletion-blocks.md) illustrates
this case. The [escape estimate](thm-deletion-escape.md) discards
components using directed paths. The
[local overlap lemma](lem-pair-overlap.md) and
[distance layers](thm-pair-return-cover.md) allow a common set of
pairs at every radius.
