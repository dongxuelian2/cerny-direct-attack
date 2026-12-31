---
id: T-ORBIT-INTEGER
status: proved
statement: "Let a synchronizing n-state DFA, n≥2, have rt≥εn³, ε>0, and let P have n−r≥2 states. Suppose for every X⊆Q∖P of size ≤⌈4/ε⌉ the words through b≥1 permuting P and fixing X pointwise act transitively on P. With B=1+ln n, ε⁵n=O((r+1)b³B⁹) and ε⁵n=O((r+1)(b⁴B⁵/ε+b³B⁷)), with absolute constants. Thus r=o(n/(log n)⁷) suffices for subcubic reset if for each fixed h the condition through |X|≤h holds with b bounded in terms of h."
requires: [D-ACTIONS, T-PAIR-RETURN-COVER, T-DELETION-CLIQUES, L-LOCAL-RATE, L-PERMUTATION-AVERAGES, L-ORBIT-INTEGER]
---

# Transitivity after fixing a bounded number of points

[Map](main-deletion.md) · Uses [D-ACTIONS](def-actions.md),
[T-PAIR-RETURN-COVER](thm-pair-return-cover.md),
[T-DELETION-CLIQUES](thm-deletion-cliques.md),
[L-LOCAL-RATE](lem-local-rate.md),
[L-PERMUTATION-AVERAGES](lem-permutation-averages.md)
and [L-ORBIT-INTEGER](lem-orbit-integer.md)

Fix a set $P$ of size $m=n-r$ and put $O=Q\setminus P$.
Use positive integer $b$, replacing a real cost bound by its
floor. The words under consideration may be singular. The list
acting on $P$ can depend on the prescribed set $X\subseteq O$.

Write
$$
 H=\lceil4/\varepsilon\rceil,\qquad
 F_0=\min\big((b/\varepsilon)^2 B^8,
              (b/\varepsilon)^3 B^4+(b/\varepsilon)^2 B^6\big).
$$
Both conclusions follow from
$$
 \varepsilon n=O\big((r+1)H^2 b F_0 B\big).               \tag{1}
$$
Indeed $\varepsilon\le1/2$ by the elementary pair bound.
If (1) fails, take a sequence with
$(r+1)H^2 b F_0 B=o(\varepsilon n)$.
Then $n\to\infty$, $\varepsilon n\to\infty$, $r=o(\varepsilon n)$,
$H<m$, and $4rH^2\le m$ eventually.

## The same distances for all sets of fixed points

Use full shortest merging lengths $\mu$, zero on the diagonal.
A longest shortest merger has length at least $\varepsilon n^2$
and visits distinct pairs with distinct remaining lengths.
At most $rn$ of the pairs meet $O$. Among the lengths represented
in $P$, greedily keep lengths with gaps at least $64bn$.
Each choice discards at most $64bn$ integer lengths including
itself. The number $K$ retained satisfies
$K=\Omega(\varepsilon n/b)$.

For each $|X|\le H$ restrict the available words to $P$ and
regard each restriction as one generator. The array $\mu/b$ on
$P$ drops by at most one under each generator, since the original
cost is at most $b$. It has $K$ values with gaps at least $64m$.
By the local rate lemma with $p=m/K=O(b/\varepsilon)$, every
centered row has squared displacement per generator at least
$c/(mF_0)$ times its squared norm under some product through $m$
generators, with $c>0$ absolute.

Apply the averages lemma on $P$ alone, with one row of norm
at most $2n$, a second zero row and tolerance $n^{-5}$.
Transitivity leaves just one orbit. Lifting the products costs
at most $b$ per generator. Thus the hypothesis of the integer
lemma holds with the same original length bound
$$
 L=O(bn F_0 B)
$$
for every $X$. That lemma produces a fibre with at least $H+1$
points of $P$ within
$$
 H(rH+1)(L+2bn)=O((r+1)H^2bn F_0 B)=o(\varepsilon n^2).
$$

## The opposing bound

Let $k=\lceil\varepsilon n\rceil$. In the clique summation let
$t_k$ be the greatest minimum pair distance of a $k$-set.
Then
$$
 \varepsilon n^3\le (k-2)\binom n2+(n-k+1)t_k,\qquad
 t_k\ge\varepsilon n^2/2.
$$
Intersect a maximizing set with $P$ to get $C$ of size at
least $\varepsilon n/2$. Let $Y$ be the fibre just obtained.
Every product through $L$ for $X=\varnothing$ takes at most
one point of $C$ into $Y$, since the total cost including the
fibre word is less than $t_k$. Average $[C]$ on $P$. This gives
$$
 \frac{|C|\,|Y\cap P|}{m}\le 1+\sqrt n\,n^{-5},
$$
contradicting $|Y\cap P|\ge H+1$. This proves (1).

## Uniform consequences

If the words fixing **all** of $O$ pointwise through $b$
already give transitivity on $P$, one can take
$\varepsilon=\operatorname{rt}/n^3$ in both bounds. In particular
$$
 \operatorname{rt}
    = O\big(n^{14/5}(r+1)^{1/5} b^{3/5} B^{9/5}\big).
$$
The second bound gives
$$
 \operatorname{rt}
   = O\left(n^3\left[
    \left(\frac{(r+1)b^4 B^5}{n}\right)^{1/6}
    +\left(\frac{(r+1)b^3 B^7}{n}\right)^{1/5}
    \right]\right).
$$
For a fixed lower bound $\varepsilon$ on the cubic ratio it
suffices to prescribe $H$ points. In this case
$(r+1)b^4B^7=\Omega_\varepsilon(n)$. This proves the asserted
subcubic criterion. Neither the chosen set nor its complement
is required to be closed under all the letters. When $r=0$
the [full transitive estimate](thm-local-returns.md) gives a
better exponent by directly iterating ordinary extensions.

The [permutation group criterion](cor-orbit-stabilizers.md)
uses short loops on ordered tuples to verify the hypotheses.
For a large orbit without a stabilizer condition the
[two-entry theorem](thm-orbit-residual.md) works with a smaller
range of $r$.
