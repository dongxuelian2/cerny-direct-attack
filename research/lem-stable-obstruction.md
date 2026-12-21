---
id: L-STABLE-OBSTRUCTION
status: proved
statement: "Along a strongly connected synchronizing sequence with sets |S|≥εn and c(S)≥Tn² for fixed ε,T>0, a subsequence has a stable image A=Qv with |v|=o(n²), |A|/n→1−a, 0<a≤1−ε and sublinear additional rank loss on every subquadratic window."
requires: [T-SMALL-CORANK, D-RESET-PROFILE]
---

# Necessary structure for quadratic compression times

[Route](main-subcubic.md) · Uses [T-SMALL-CORANK](thm-small-corank.md), [D-RESET-PROFILE](def-reset-profile.md)

The argument also gives an unconditional restriction. Suppose some
$S_n$ of size at least $\varepsilon n$ satisfies $c(S_n)\ge Tn^2$
for fixed $\varepsilon,T>0$. Pass to a subsequence on which
$D(\lfloor n^2/j\rfloor)/n$ has a limit $a_j$ for every positive
integer $j$, and put $a=\lim_{j\to\infty}a_j$. Then $0<a\le1-\varepsilon$.
The upper bound follows from injectivity on $S_n$ for $1/j<T$.
If $a=0$, monotonicity gives the hypothesis of the theorem, a contradiction.

Choose any sequence of words $v$ of length $o(n^2)$ and corank
$(a+o(1))n$. Such a sequence exists by letting $j$ tend to infinity
sufficiently slowly and attaining $D(\lfloor n^2/j\rfloor)$.
For every $k=o(n^2)$,
$$
0\le b(k)\le D(2l+k)-(n-m)=o(n)
$$
by comparison with each fixed $j$. The sets $S_nv$ have the original
size and remain independent in $G_{\lfloor Tn^2/2\rfloor}$. Thus, after
further subsequence extraction, the claim forces $f$ to vanish on a
positive interval. For some fixed $0<\tau<T/2$ we obtain
$$
\Delta(E_{\lfloor\tau n^2\rfloor}[Qv])=o(n),\qquad
|E_{\lfloor\tau n^2\rfloor}|\ge\lfloor\tau n^2\rfloor .
$$
In particular, every fibre of every word of length at most $\tau n^2$
meets $Qv$ in $o(n)$ states, uniformly, since its intersection is a clique.
More generally if $p\in (Qv)u$ and $|u|\le\tau n^2/2$, at most $o(n)$
states of $Qv$ map under $u$ into the closed neighborhood of $p$ in
$E_{\lfloor\tau n^2/2\rfloor}$. Each such state merges within $\tau n^2$
letters with a fixed preimage of $p$ in $Qv$.
