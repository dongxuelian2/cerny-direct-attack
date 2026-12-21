---
id: T-SIX-CUTOFF
status: computer-assisted
statement: "For defect six, the arbitrary-alphabet linear bound reduces to pure compression within 17 on reachable 15-sets at n=21. Under the arbitrary-set convention the corresponding test is on 11-sets at n=17."
requires: [L-ARRIVAL-SUPPORT, L-RESERVOIR-EXCHANGE, L-PURE-TRANSFER, T-SIX-INTERVAL]
---

# Charging first appearances against different short-pair layers

[Route](main-arrivals.md) · Uses [L-ARRIVAL-SUPPORT](lem-arrival-support.md), [L-RESERVOIR-EXCHANGE](lem-reservoir-exchange.md), [L-PURE-TRANSFER](lem-pure-transfer.md), [T-SIX-INTERVAL](thm-six-interval.md)

<a id="problem4-arrival-hajnal"></a>

One can reduce the state count in (FA2) by using a different
independence number at each first appearance. Suppose $c(S)\ge L$
and each point is reachable from $S$, with $L\ge m+2$. For
$1\le i\le m$ let $d_i=m-\tau(P_{L-1-i})$. These numbers are
nonnegative since $S$ is independent and nondecreasing since the
graphs shrink. The set $W$ in (FA4) satisfies
$$
             |W|\le 2m+\sum_{i=1}^m \min(i-1,d_i).           \tag{FA7}
$$

Indeed, just before adding $D$ at time $t$, let $I$ be the
intersection of the selected sets including $S$, and $U$ their
union. Put $g=|D\setminus U|$, $i=|U\setminus S|+g$.
All previous sets and $D$ are independent in $P_{L-1-t}$ by
concatenation. The set
$$
                    (I\setminus D)\ \cup\ (D\cap U)
$$
is independent there too. Each cross pair belongs to an earlier
selected set. Its size is $|I\setminus D|+s-g\le s+d_t$,
a one-step form of the Hajnal intersection-union argument.
Thus the number of **new** charges is at most $g+d_t$ and
also at most $i$. Since $t\le |U\setminus S|+1$ by the intervening
nonempty distance layers, the extra cost over $g$ is at most
$\min(i-g,d_{i-g+1})$. Charge this to index $i-g+1$. These indices
are distinct, $\sum g=m$, and (FA7) follows.

**Defect six.** For $n\ge16$ and $L\ge18$, the
[defect-five compression theorem](thm-five-exact.md#problem4-five-exact-fourteen)
gives $\tau(P_{14})\ge6$ and the
[defect-four theorem](thm-four-exact.md#problem4-four-exact-eleven)
gives $\tau(P_{11})\ge5$. Thus $(d_1,\ldots,d_6)$ is bounded
componentwise by $(0,0,0,1,1,1)$, so $|W|\le15$.
These numerical consequences inherit both computer-assisted bounds.
Consequently
$$
\begin{aligned}
 C(n,6)&=C(21,6) &&(n\ge21),\\
 C^\circ(n,6)&=C^\circ(17,6) &&(n\ge17).
\end{aligned}                                                 \tag{FA8}
$$
Both maxima have lower bound 17 by the two-block **compression**
potential ($t=5$, $p=n-11\ge6$). For any larger value transfer
the witness in either direction using (FA7) and the bypass
construction. Six reservoir points suffice for reachability. Without
that condition two suffice, by the pair simulation. The portable
threshold here is 18, even when the target machine has 17 states.
The $n-r$ bound applies to avoidance or compression jointly.

In particular (LC) at defect six is equivalent to
$C(21,6)\le17$. Its arbitrary-initial-set version is equivalent
to $C^\circ(17,6)\le17$. Necessity uses the protection path from
the respective small machine for any compression delay at least
18, with $|R|\ge2$ as just proved. Sufficiency follows from
enlargement to larger $q$ and (FA8). A failure in the reachable
case already yields $F(38,32,1)\ge18$ by adding 17 new states.
In the arbitrary-set case it yields $F^\circ(34,28,1)\ge18$.
The [bound of 24](thm-six-interval.md#problem4-six-upper-twenty-four) for pure
compression on these sizes gives saturation for $q\ge43$ and
$q\ge39$, respectively. If the pure maximum is 17, use the
existing matching binary examples directly.

More generally, suppose the pure bounds $c(X)\le3j-1$ hold at
defects $j=m-\lceil i/3\rceil$ for $1\le i\le m$ for all subsets
at the sizes under consideration. Then for $L\ge3m$,
$3j-1\le L-1-i$ gives $d_i\le\lfloor(i-1)/3\rfloor$.
Thus the support bound becomes
$2m+\sum_{i=1}^m\lfloor(i-1)/3\rfloor$ under precisely this
smaller-defect hypothesis. This is a transfer across global bounds.
It permits the [unbounded jumps](fail-three-step.md#problem4-linear-conjecture-induction-obstruction)
between successive defects on one machine.
