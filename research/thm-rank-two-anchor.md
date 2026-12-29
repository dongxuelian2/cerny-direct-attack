---
id: T-RANK-TWO-ANCHOR
status: proved
statement: "If a synchronizing DFA has a rank-two letter b, some reset bvb has v over Σ∖{b} of length ≤n−1. Thus rt≤n+1 and a minimal such alphabet has size ≤n. For every n≥3 there exists a strongly connected minimal alphabet with a rank-two letter, size n−1 and reset length n−1."
requires: [D-DELETION-KERNELS]
---

# One rank-two letter among arbitrary transformations

[Map](main-deletion.md) · Uses [D-DELETION-KERNELS](def-deletion-kernels.md)

The [rainbow test](lem-rainbow.md) uses the linear equations for a
transversal. Here the intermediate letters can be any transformations.
The point is to keep multiplicities even if a pair has already merged.

Set $Qb=\{x,y\}$. Use the column $z$ taking values $1,-1$ on the two
kernel classes of $b$. Write $u=\mathbf1_{\{x,y\}}$ as a row. Then
$uM_vz\ne0$ is equivalent to $bvb$ resetting. Such a test succeeds
over the alphabet omitting $b$. Indeed start the pair $\{x,y\}$ along
a full reset. Each occurrence of $b$ either merges the pair or restores
$\{x,y\}$. At the first merger, take the segment since the last
restoration, excluding the merging letter if it is $b$. If a different
letter merges the pair, include it. This supplies the test word $v$.

Let $V_j$ be the span of $uM_w$ for $b$-free words of length at most
$j$. Equality of consecutive spaces would give invariance under all
the allowed letters. Until the first successful test these spaces lie
in $z^\perp$ of dimension $n-1$, starting with dimension one. Thus the
first success occurs at length at most $n-1$, including the possibility
of an immediate success. Every indispensable letter other than $b$
occurs in $v$. This yields the two bounds.

## An unbounded failure of the generator-rank inequality

Put $k=n-2$ and use states $x_0,\ldots,x_k,y$. For $1\le i\le k$,
let $a_i$ move $x_{i-1}$ to $x_i$ and fix everything else. Define

$$
 x_j b=y\quad(0\le j<k),\qquad x_k b=yb=x_0 .
$$

The $a_i$ and $b$ give paths along the chain, back to $x_0$, and to
and from $y$. The word $a_1\cdots a_k b$ resets. Without $b$ the chain
and $\{y\}$ are disjoint closed sets. Without $a_i$ the pairs
$\{y,x_j\}$ for $0\le j<i$ are closed under all remaining letters,
since $b$ sends them to $\{y,x_0\}$. Every letter is indispensable,
so the displayed word is shortest. Here $|\Sigma|=n-1$ while
$\operatorname{rank}(b)=2$.

In fact $G_{a_i}$ is complete bipartite between
$\{x_0,\ldots,x_{i-1}\}$ and $\{y,x_k\}$, with $x_i,\ldots,x_{k-1}$
isolated. The cross edges are preserved, and $b$ merges each side.
For $i\le j<k$, $b$ merges $x_j$ with every $x_h$ for $h<k$.
The word $a_{j+1}\cdots a_k b$ merges $x_j$ with both $y$ and $x_k$.
Thus for $i<k$ mergeability fails transitivity even though the full
automaton is strongly connected.
