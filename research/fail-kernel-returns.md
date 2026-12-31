---
id: F-KERNEL-RETURNS
status: proved
statement: "For every n≥7 there is a DFA of minimum rank three with a rank n−1 idempotent w such that, on I=Qw, the returns (vw)|_I for |v|≤n−5 have an extra kernel edge. This edge disappears when |v|≤n−4 is allowed. The short and full actions have the same minimum rank, stability on I and maximum cliques there."
requires: [D-DELETION-KERNELS, T-KERNEL-RETURNS]
---

# A kernel edge outside every maximum clique

[Map](main-deletion.md) · Uses [D-DELETION-KERNELS](def-deletion-kernels.md)
and [T-KERNEL-RETURNS](thm-kernel-returns.md)

Put $L=n-6\ge1$. The points are $0,1,2,p,x,q_0,\ldots,q_L$.
Every letter fixes $0,1,2$. Take the unit $w:x\to1$ and three
more letters as follows, with $q_{L+1}=0$.

| input | $a$ | $b$ | $c$ |
|---|---|---|---|
| $p$ | $x$ | $1$ | $1$ |
| $x$ | $1$ | $x$ | $0$ |
| $q_0$ | $q_1$ | $2$ | $2$ |
| $q_j$, $1\le j\le L$ | $2$ | $q_{j+1}$ | $2$ |

The word $wc$ has rank three and the three fixed points give
the lower bound. The word $ab^L c$ merges $p,q_0$ at $0$.
It has length $L+2=n-4$ and can be followed by $w$.

Consider a merger using concatenated returns. The only common
state reachable from $p$ and $q_0$ is $0$. Ignore any initial
copies of $w$. From $p$ a route to $0$ has to start with $a$,
stay at $x$ with copies of $b$ and then apply $c$. For $q_0$ to
reach $0$ at least $L$ such copies must precede $c$. No $w$ may
intervene while the first point is at $x$. Thus the whole segment
$ab^j c$ with $j\ge L$ must occur inside a single prefix $v$.
All prefixes of length at most $n-5$ fail. This gives the claimed
extra edge already with defect one.

For $n\ge7$ the allowance $n-5$ is at least two, so the return
theorem applies. In particular this extra edge belongs to no
maximum clique. The fixed points make the example disconnected.
It tests the unrestricted graph assertion.
