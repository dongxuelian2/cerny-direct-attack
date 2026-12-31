---
id: T-PART-COVERAGE
status: proved
statement: "In a synchronizing n-state DFA let rooted B permute m≥2 parts transitively. Use K, R, q, L, d and φ as in L-FIBRE-GAPS with K the sink of B. If s=n−R and a B-word through g≥1 collapses one K-fibre, then for every a≥m, rt=O(n²(s+d+1+g log n+φ(2qR(m+L)/a)+min(a^(2/3)(log n)³,a^(3/4)(log n)^(5/4)))). In particular for bounded fibre sizes, q=O(1) and L=O(n), rt=O(n²(s+d+g log n)+n^(14/5)(log n)^(9/5)). No length bound on a minimum word is required."
requires: [D-DELETION-KERNELS, L-FIBRE-GAPS, L-PART-LEVELS]
---

# Covering states while collapsing one fibre

[Map](main-deletion.md) · Uses [D-DELETION-KERNELS](def-deletion-kernels.md),
[L-FIBRE-GAPS](lem-fibre-gaps.md) and
[L-PART-LEVELS](lem-part-levels.md)

For each input label $k$ and each point $y$ of the sink $K$,
list $q$ words of $B$ taking **all** of $K_k$ to $y$.
Average their lengths to get $L$. For each $(k,y)$ count the
points of $K$ missing from the union of the images of $K$
under its list. Average these counts to get $d$.
Only one of the fibres has to admit the inexpensive collapse
of cost $g$. The letters outside $B$ are arbitrary.

Even for fixed parts of size three this covers
[examples](ex-part-layers.md) requiring quadratic length to
reach minimum rank and having no shorter transitive action
on the image or kernel classes of any word. The hypotheses
are separate from [pairwise representative choices](thm-rooted-double.md).

## Counting exceptional pairs

Use the worst full merging length $H(i,j)$ on each pair
of fibres in $K$, including the diagonal. Closure and the
label action give $H(ib,jb)\ge H(i,j)-1$ by moving a
maximizing pair. The fibres lemma bounds the number of
exceptions to an approximation within $a$ on $K$. Pairs
involving an exterior point cost at most $sn$ more, so the
distance levels lemma applies with
$$
 Z\le sn+R\left(d+\phi(2qR(m+L)/a)\right).
$$
The bound on ordered pairs suffices for unordered pairs.
Using $m\le R\le n$ and $s^2\le ns$ in that lemma proves
the first assertion.

## Balancing the costs

If $b=\max_i|K_i|$ then $\phi(x)\le bx$. Put
$P=bqR(m+L)$ and $J=1+\lfloor\log_2 m\rfloor$. The distance
levels proof uses $J$ in place of $\log n$. Choose
$$
 a=\max\{m,(P/J^3)^{3/5}\}.
$$
Since $P\ge m^2$, the maximum is within an absolute constant
factor of its second argument. We obtain
$$
 \operatorname{rt}=
 O\left(n^2\left(s+d+1+gJ+P^{2/5}J^{9/5}\right)\right).    \tag{1}
$$
For $b,q=O(1)$ and $L=O(n)$ this gives the stated exponent.
It gives a uniform subcubic estimate under
$$
 s+d=o(n),\qquad g=o(n/\log n),\qquad
 bq(m+L)=o(n^{3/2}/(\log n)^{9/2}).
$$

For instance suppose $B$ is strongly connected, the part sizes
are bounded, and one part collapses in a bounded number of
letters. If every $B$-word through $3n$ has defect $o(n)$
uniformly, use $q=1$. Route $k$ to the given part, collapse it,
then route the resulting point to $y$. The cost is at most
$m-1+g+n-1\le3n$ for all sufficiently large $n$, and $d=o(n)$.
The same conclusion holds if just the chosen words have this
mean defect. With several words per list their individual
defects can be linear.

## Unbounded fibre sizes

One can use the first estimate directly. Suppose $s+d=o(n)$,
$g=o(n/\log n)$, $q=O(1)$ and $L=O(n)$. For example take
$a=n^{4/3}$. Then it suffices that every set of
$O(n^{2/3})$ labels account for $o(n)$ points of $K$.
More generally if $q(m+L)=o(n^{3/2}/(\log n)^{9/2})$ choose
$a$ of strictly larger order than $q(m+L)$ and strictly
smaller order than $n^{3/2}/(\log n)^{9/2}$. It now suffices
that every collection of $o(n)$ labels account for $o(n)$
points. Neither condition imposes a fixed maximum fibre size.

Thus at cubic delay, bounded sizes and $g=o(n/\log n)$
force a positive fraction of missed points on average for
every bounded number of linear-length words per list whenever
the sink omits $o(n)$ points. The
[finite checks](calc-part-coverage.md) compare both row sums
and count actual missed points.
