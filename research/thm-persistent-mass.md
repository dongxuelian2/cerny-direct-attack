---
id: T-PERSISTENT-MASS
status: proved
statement: "In a strongly connected synchronizing sequence let P=v⁻¹{p}, |v|=O(n). If a nonnegative row satisfies max_q(xw)_q≤C and (xw)(P)≥δ for every |w|≤τn² with fixed C,δ,τ>0, then every extracted profile satisfies the single-jump conclusion and limsup rt/n³≤mc²/2."
requires: [T-SINGLE-JUMP, P-FIBRE-SEPARATORS]
---

# A lower bound on the mass of a short fibre forces a single jump

[Route](main-incidence.md) · Uses [T-SINGLE-JUMP](thm-single-jump.md), [P-FIBRE-SEPARATORS](prop-fibre-separators.md)

<a id="global-persistent-mass"></a>

Here we give a criterion for [(I5)](thm-single-jump.md) which requires a one-sided mass
bound. The argument distinguishes the word used to choose a target
from the words used on each elimination step.

**Theorem IX.** On a strongly connected sequence, let $x$ be a
nonnegative row, and suppose for fixed $C,\delta,\tau>0$ and words
$v$ of length $O(n)$ with $P=v^{-1}\{p\}$ that
$$
 \max_q (xw)_q\le C,\qquad (xw)(P)\ge\delta
                     \quad (|w|\le\tau n^2).                          \tag{U1}
$$
Then [(I5)](thm-single-jump.md) and [(I6)](thm-single-jump.md) hold along every extracted profile.

*Proof.* Call $r$ attainable if some word $u$ has a fibre containing
$r$ pairwise disjoint sets
$$
                        w_1^{-1}P,\ldots,w_r^{-1}P .
$$
Count the cost as the maximum of $|u|$ and the $|w_i|$.
At costs at most $\tau n^2$, (U1) gives $r\delta\le C$ by measuring
the disjoint sets with $x$ and the containing fibre with $xu$ at
its output. The value $1$ is attainable using $u=v$.

For $m=0$ the conclusion follows directly from [(S5)](thm-compression-profile.md) and the pair
bound. Take $m>0$. On any subsequence choose the largest $r$ attainable at cost
$o(n^2)$ along a further subsequence, and retain that subsequence
with witnesses $u,w_i$. For some constant $\xi>0$ with
$\xi<\tau$, eventually $r+1$ is impossible at cost $\le\xi n^2$.
Otherwise diagonal choice would increase $r$. Set $F=w_1^{-1}P$.
It is nonempty by (U1). It is proper for large $n$, since its containing
fibre belongs to $u$ of rank at least $(m-o(1))n$.

In fact whenever $y\in Q$ and $t$ of length $<n$ routes $p$ to $y$,
we have, for $|z|\le \xi n^2/2$,
$$
     y\in z^{-1}F\quad\Longrightarrow\quad
                          (vtz)^{-1}F=P.                             \tag{U2}
$$
The left side gives containment of $P$ in the displayed preimage.
If there were $b$ in that preimage outside $P$, choose $s$ of length
$<n$ with $ps=b$. Pull the $r$ disjoint sets back by $vsvtz$.
The first now contains both $(vs)^{-1}P$ and $P$, disjoint since
$Pvs=\{b\}$. Keep these two and the remaining $r-1$ sets. They
are nonempty by (U1), and lie in one fibre of $vsvtzu$.
All the witnessing lengths are $\le\xi n^2$ eventually, contrary
to maximality.

For each $y\in F$, (U2) with $z$ empty gives $Qvt\cap F=\{y\}$.
If $z_1^{-1}F\subsetneq z_2^{-1}F$, route $p$ to a point of the
difference. By (U2) the second inverse pulled back by $vt$ equals
$P$ while the first is disjoint from $P$ and nonempty by (U1).
This contradiction gives the antichain. Thus [Theorem IV](thm-single-jump.md) applies
with a selector of length $O(n)$, even though $w_1$ can have
length $o(n^2)$. The conclusion holds on the initial profile
because the argument works on a further subsequence of every
subsequence. $\square$
