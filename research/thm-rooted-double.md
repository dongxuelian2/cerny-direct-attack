---
id: T-ROOTED-DOUBLE
status: proved
statement: "In a synchronizing n-state DFA suppose rooted B permutes m≥2 parts transitively with diameter h, and write K for its sink. Let T be nonempty and B-closed, s=n−|T|. Suppose a B-word through g≥1 collapses one T-fibre and a B-word u of length ℓ leaves at most two points of Ku per part. With a=5n+2g+ℓ one has rt=O(m(s²+n+mg log m)+m²(√h a² log m)^(1/3)). In particular a rooted B with complete multipartite kernel graph and parts of size ≤2 gives rt=O(n^(17/6)(log n)^(1/3))."
requires: [D-DELETION-KERNELS, T-DELETION-FOREST, L-PART-IMPLICATIONS, L-PERMUTATION-RATE, L-PERMUTATION-SWEEP, L-PERMUTATION-EXTENSION]
---

# Rooted multipartite restrictions with two points per part

[Map](main-deletion.md) · Uses [D-DELETION-KERNELS](def-deletion-kernels.md),
[T-DELETION-FOREST](thm-deletion-forest.md),
[L-PART-IMPLICATIONS](lem-part-implications.md),
[L-PERMUTATION-RATE](lem-permutation-rate.md),
[L-PERMUTATION-SWEEP](lem-permutation-sweep.md) and
[L-PERMUTATION-EXTENSION](lem-permutation-extension.md)

No bound on the length of a word attaining the minimum rank
is assumed. The [adjacent exchanges](ex-rooted-sweep.md)
can require quadratic length for that operation, even with
strong connectivity and alphabet minimality. The other letters
of the full automaton have arbitrary ranks.

Let $\pi:Q\to X$ index the $m$ parts. A fibre in a subset means
its intersection with a part. Since $T$ is nonempty and closed
under $B$, it contains $K$. Both meet every part. The given
collapse on $T$ thus works on $K$ too.

## Costs on pairs of labels

On pairs of labels give each $B$-letter cost one. At any pair
also use all steps of the implications lemma through length
$a=5n+2g+\ell$ with price $a$. Let $\mu$ be the shortest cost
to equality and let $D=\max\mu$. These are finite by that lemma.
The array is symmetric, has zero diagonal, and drops by at most
one per $B$-letter. A path whose steps depend on the input pair
need only be followed for that pair.

Any two actual states can first be brought into $K$ within
$2(n-1)$ letters. Once there, follow the label path. After
equality, route the one label to the given collapsing fibre
in at most $h$ letters and use at most $g$ more letters.
To reduce the number of charges, first map $Q$
into $T$ in at most $s(s+1)/2$ steps. Indeed with $j$ distinct
exterior states left, a shortest path from them to $T$ costs
at most $s-j+1$ and reduces their number.

After entering $T$, merge within the parts. Route
one part at a time to the given collapse, at cost at most $h+g$
per **part**. Already collapsed parts stay collapsed and the
labels are permuted. This leaves $m$ states. Now use the
preceding actual pair bound for at most $m-1$ mergers. Thus
$$
 \operatorname{rt}=O(s^2+m(n+g+D)).                         \tag{1}
$$

## The range estimate pays for a simultaneous collapse

A shortest path from cost $D$ visits costs down to zero with
successive gaps at most $a$. Starting at zero, repeatedly take
the first such cost at least $8h$ above the last chosen one.
Their number $k$ satisfies $D\le k(a+8h)$, and $k\le m$ by
the sorted row comparison in the rate lemma. With
$q=\lceil8712m/k\rceil=O(ma/D)$, that lemma gives every
real row $y$ on $X$ a word $v$ over $B$ of length $1$ to $h$
such that
$$
 \|yM_v-y\|^2\ge
 \frac{|v|(\max y-\min y)^2}{64q^2\sqrt h}
$$
on the labels. Apply the sweep lemma with the given collapsing
word on $T$. After the initial routing into $T$ it gives a
$B$-word $w$ mapping every part of $Q$ to one point, of length
$$
 L=O\big(s^2+h+m(g+q^2\sqrt h)\log m\big).               \tag{2}
$$
It induces a permutation of the parts. In particular
it has rank $m$ and $G(B)$ is complete multipartite with these
parts. The noncentered range estimate is used in (2).

## Extension

Let $I=Qw$. For a nonempty proper $S\subset X$ there is an
original word $f$ of length at most $n-1$ such that
$$
 |\{x\in I:\pi(xf)\in S\}|\ne |S|.
$$
Test the indicator column of $\pi^{-1}S$ minus the constant
$|S|/m$ against the row of $I$ after a word. A reset gives
a nonzero value. The span of all translates of the column is
generated through length $n-1$, since equality of successive
spans implies invariance.

On $X$ put $z(i)=|\{x\in I:\pi(xf)=i\}|-1$. This centered
integer row has norm at most $m$ and $z\mathbf1_S\ne0$.
For centered rows the rate above is at least
$1/(64m q^2\sqrt h)$ times the squared norm per letter.
The [sign argument](lem-permutation-extension.md#a-small-norm-suffices)
therefore supplies a $B$-word $b$ through
$O(mq^2\sqrt h\log m)$ with $zM_b\mathbf1_S>0$.
The preimage of $\pi^{-1}S$ under $wfb$ consists of strictly
more than $|S|$ whole parts. Indeed $w$ takes the input parts
bijectively to $I$, and $b$ permutes the labels.

Iterate from a single part, and append $w$ to collapse it.
By (2) this costs at most
$$
 \operatorname{rt}
 \le O\!\left(
 m(s^2+n+mg\log m)+\frac{m^4\sqrt h\,a^2\log m}{D^2}
 \right).
$$
Bound the excess over a sufficiently large absolute multiple
of $m(s^2+n+mg\log m)$ also by $O(mD)$ from (1). Multiplying
the two estimates with the latter taken twice and taking the
cube root proves the stated bound.

## Scope of the two hypotheses

If the kernel graph of a rooted $B$ is complete multipartite
with every part of size at most two, use the partition action
of the forest theorem. The label action is transitive since
every label reaches the label of a common target by permutations.
Take $T=Q$ and $u$ empty. If there is a singleton part its
collapse is free. Otherwise some $B$-letter merges a pair, since
a pair in a part is mergeable. This is the entire part.
In both cases $g=1$ suffices. As $h\le m-1$ and $m\le n$,
we get $O(n^{17/6}(\log n)^{1/3})$.

For the same type of kernel graph, if just the fibres in $K$
have size at most two, take $T=K$.
Again $g=1$ suffices. When all these fibres have size two,
some letter merges a pair in $K$, by closure and mergeability
within a part. The additional cost is $O(m(n-|K|)^2)$.
In particular $n-|K|=o(n)$ suffices for subcubic reset.

More generally $s=o(n)$, $g=o(n/\log n)$ and
$\ell=o(n^{5/4}/\sqrt{\log n})$ suffice. For example if just
$r$ fibres in $K$ have more than two points, one can choose
$\ell\le r(g+h)$. Starting from the identity, route each
of those original fibres to the given collapse. Each other
fibre initially has at most two points and their labels never
coalesce. With $g$ bounded and $s=o(n)$, this gives subcubic
reset for $r=o(n^{1/4}/\sqrt{\log n})$, regardless of the sizes
of the $r$ fibres.

The [finite controls](calc-rooted-double.md) lift actual pair
paths and compare pairwise with simultaneous costs.
With [local transports](thm-local-returns.md) the uniform
exponent for doubletons improves to $11/4$ with a factor
$(\log n)^{5/4}$. The last sufficient condition for bounded
$g$ becomes $r=o(n^{1/3}/(\log n)^{5/3})$.
