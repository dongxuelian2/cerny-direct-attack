---
id: T-RANDOM-RETURNS
status: proved
statement: "For strongly connected synchronizing automata, let A=Qv, |v|=o(n²). If each ordered pair p,q in A admits a law on returns ph=q of length ≤d with sup_{p,q,z∈A} Pr(z∉Ah)=o(1) and d log n=o(n²), then rt=o(n³)."
requires: [T-WEIGHTED-PACKING]
---

# Counting inverse sets under random returns

[Route](main-inverse.md) · Uses [T-WEIGHTED-PACKING](thm-weighted-packing.md)

<a id="returns"></a>

A return on $A\subseteq Q$ is a word $h$ with $Ah\subseteq A$.
For each ordered pair $p,q\in A$ allow a different law on returns with
$ph=q$ and $|h|\le d$, where $d\ge1$. Write $\epsilon$ for a common upper
bound on
$$
\Pr(z\notin Ah)\qquad(p,q,z\in A).
$$
The law for $p,q$ must work simultaneously for all $z$.

**Theorem 3.** Suppose $A=Qv$ and $\ell=|v|$. For $2\le r\le n$ set
$s=n/r$, $K=\lceil 8s\rceil+2$. If $\epsilon\le 1/(1000K^3)$, then
$$
\operatorname{rt}\ \le
O\bigl(ns^2(\ell+n+dK^3\log n)\bigr)+(r-2)\binom n2 .
$$
For $\epsilon=0$ the exponent of $K$ inside the parentheses drops to two.
All constants are absolute. Thus $\ell=o(n^2)$, $d\log n=o(n^2)$ and
$\epsilon=o(1)$ suffice for a subcubic bound, by first taking $r=\lceil
\alpha n\rceil$ at fixed $0<\alpha<1$ and then letting $\alpha$ tend to zero.
When the permutation letters generate a transitive group, take $A=Q$,
$d=n-1$, $\epsilon=0$ and $r=\lceil n^{4/5}(\log n)^{1/5}\rceil$
for large $n$. This gives $O(n^{14/5}(\log n)^{1/5})$ with arbitrary
other letters. With the additional hypothesis that every letter has
rank at least $n-1$, [Zhu](https://arxiv.org/abs/2407.08135) gives
the stronger quadratic bound $2n^2-7n+7$.

## Counting restricted inverse sets

Write $m=|A|$, $U_w=A\cap w^{-1}F$ for a fixed nonempty proper set $F$.
Let $\eta=1/(100K)$, $J=\lceil 400 K^2\log n\rceil$ and $L=Jd$.
For a nonnegative row $x$ of mass $n$ let $y=xv$, supported on $A$, and
$c=x(F)\le8s$. Suppose that
$$
|xw(F)-c|<1/8\quad (|w|\le H),\qquad
H=\begin{cases}
\ell+n+2L&\epsilon=0,\\
\ell+n+(2K+2)L&\epsilon>0.
\end{cases}
$$
In particular $|y(U_w)-c|<1/8$ for $|w|\le H-\ell$.

Consider nested families $\mathcal H_i$ of distinct $j$-sets in $A$,
$1\le j\le K$, indexed by $0\le i\le J$, starting nonempty.
Let $M_i$ denote maximum vertex degree. Some $i<J$ has
$M_{i+1}\le(1+\eta)M_i$, since $1\le M_0\le M_J\le n^K$
and $(1+\eta)^J>n^K$.
Suppose that for each $p$ we can transport the edges at a maximum-degree
vertex $q$ at time $i$ to distinct edges at $p$ at time $i+1$, losing at
most a fraction $\eta$. Then minimum degree at time $i+1$ is at least
$(1-\eta)M_i$. Summing $y_z$ times the degree of $z$ and dividing by
the edge count gives
$$
(1-2\eta) jn/m\ \le
\operatorname{avg}_{U\in\mathcal H_{i+1}}y(U)
\ \le\ (1+3\eta)jn/m. \tag{11}
$$

First take all $j$-subsets of $U_w$ for $|w|\le t+id$, starting from
any occurrence of size at least $j$ by time $t$, where $t+L\le H-\ell$.
For a random return taking $p$ to $q$, an edge at $q$ is covered by
$Ah$ with probability at least $1-j\epsilon$. In that event lift each
vertex to one preimage in $A$, choosing $p$ over $q$. The resulting set
lies in $U_{hw}$, and applying $h$ recovers the original edge. A single
return works for at least the expected number of edges. This proves
the transport assertion. At $j=K$, (11) contradicts the upper bound
$c+1/8$ on every such mass, since $(1-2\eta)K>8s+1/8$.
Consequently $k(t)=\max_{|w|\le t}|U_w|$ is less than $K$ through
$H-\ell-L$. Strong connectivity gives $k(n)\ge1$.

For $\epsilon>0$, choose $t=n+2iL$, $0\le i<K$, with
$k(t)=k(t+2L)=k$. Such an index exists by monotonicity and the bound
$k(n+2KL)<K$.
Apply the preceding subset argument at $j=k$ starting at $t$.
Positive minimum degree gives, for every $z\in A$, a $k$-set
$B_z=U_w$ containing $z$ with $|w|\le t+L$, since every such subset
already has maximum size.
For any of the prescribed laws and fixed $z$, if $Ah$ covers $B_z$
and $z$ has two preimages in $A$, then $|U_{hw}|\ge k+1$,
contrary to $k(t+2L)=k$. Therefore
$$
\Pr(|A\cap h^{-1}\{z\}|\ne1)\le (K+1)\epsilon .
$$
For $\epsilon=0$ this conclusion holds directly since a surjective
return on $A$ is a permutation.

Now fix any positive size $j$ occurring by time $n$.
Use the families of **whole** sets $U_w$ of size $j$ with
$|w|\le n+id$. Each edge at $q$ lifts exactly to a $j$-set at $p$
except with probability at most $j(K+1)\epsilon\le\eta$.
Distinct successful lifts are distinct since their images recover
the original sets. Applying (11) gives
$$
|cm/n-j|\le 1/8+3\eta K<1/4 .
$$
The same bound holds for size zero if it occurs, by the mass test.
Thus $|U_w|$ is constant for $|w|\le n$.

For completeness let $b$ be the indicator column of $F$ and $M_w$
the transition matrix. The spans of $M_w b-b$ through lengths
$0,1,\ldots,n$ lie in the hyperplane orthogonal to the indicator of
$A$. Two successive spans agree. The identity
$M_{aw}b-b=M_a(M_wb-b)+(M_ab-b)$ extends the equality of counts to
all lengths. Resetting and routing the reset state into and outside
$F$ gives both $m$ and zero, a contradiction.

## Conversion to a reset bound

Use the finite consequence of (10).
Its input here is $\gamma=1/(8\sqrt H)$. For every word of rank at
least $r$, at most $r/8$ fibres have $x$-mass greater than $8s$.
All remaining fibres pass the discrepancy test just proved.
The lemma gives a word of rank below $r$ within
$4096ns^2/\gamma^2$ letters. Each remaining drop costs at most
$\binom n2$ by a shortest path of unordered pairs.
