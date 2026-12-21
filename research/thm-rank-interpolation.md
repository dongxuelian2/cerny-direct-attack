---
id: T-RANK-INTERPOLATION
status: proved
statement: "With stable m>0, for each subcubic word W on a common extraction write ν_r for its limiting count per n of r-point fibres on A and χ_W(s)=min{x:∑ν_r min(1,rx/m)≥s}. The normalized rank cost L satisfies −L′(s)≤G_c(χ_W(s)) almost everywhere on (0,α), simultaneously for countably many W."
requires: [L-KERNEL-AVERAGING, T-KERNEL-TAIL, L-TUPLE-GAPS, T-COMPRESSION-PROFILE]
---

# A bound at every rank from the full distribution of fibre sizes

[Route](main-kernel.md) · Uses [L-KERNEL-AVERAGING](lem-kernel-averaging.md), [T-KERNEL-TAIL](thm-kernel-tail.md), [L-TUPLE-GAPS](lem-tuple-gaps.md), [T-COMPRESSION-PROFILE](thm-compression-profile.md)

<a id="global-rank-interpolation"></a>

Let $L_n(s)$ be the shortest length to reach rank at most $sn$,
divided by $n^3$, at $s=i/n$, $1\le i\le n$. Interpolate linearly
and set $L_n(0)=L_n(1/n)$. The pair bound makes these functions
$1/2$-Lipschitz. Extract a uniform limit $L(s)$ in addition to the
preceding profiles. Then $L$ decreases weakly, $L(0)$ is the
limiting cubic ratio, and
$$
                 L(s)=0 \quad\Longleftrightarrow\quad s\ge\alpha .
$$
Indeed the minimizing words have length $o(n^3)$, and a zero
value of $L$ gives such words by uniform convergence.

Fix **any** word $W$ of length $o(n^3)$. For each positive integer
$r$ let $\nu_r$ be the limiting number, divided by $n$, of fibres
of $W$ on $A$ of size exactly $r$, after extraction. The rank density
on $A$ is $\beta=\sum_r\nu_r\ge\alpha$, since fibres of size $>k$
number at most $n/k$. Put
$$
    \Phi_W(x)=\sum_{r=1}^\infty\nu_r\min(1,rx/m),\qquad
    \chi_W(s)=\min\{x\in[0,m]:\Phi_W(x)\ge s\}
                           \quad(0\le s\le\alpha).
                                                                         \tag{V1}
$$
We take $m>0$. The series converges uniformly and
$\sum_r r\nu_r\le m$, so $\chi_W(s)\ge s$.
Mass in fibres of diverging size can give a strict inequality.

**Theorem XV.** At almost every $0<s<\alpha$,
$$
                       -L'(s)\le G_c(\chi_W(s)).                       \tag{V2}
$$
One can take the infimum of these upper bounds for any countable
family of choices of $W$ on a common subsequence, as well as the
bounds from [(T1)](lem-tuple-gaps.md). Thus any subcubic word with many large fibres
can reduce the integral at ranks below its own rank.

*Proof.* Call $s$ strict on the left if $L(s-\epsilon)>L(s)$
for every $0<\epsilon\le s$. For any sequence of sets $S=Qz$ of
limiting density $s$ with $|z|/n^3\to L(s)$ at such a point, we have
$$
          |Su|/n\longrightarrow s
                       \qquad\text{for all }|u|=o(n^3).               \tag{V3}
$$
Otherwise the cost of reaching a strictly smaller rank contradicts
left strictness. This statement holds uniformly on each prescribed
subcubic budget. For a positive rank gap at ranks tending to $s$,
take $z$ achieving the minimum cost at the upper rank of that gap
and put $Y=Sv$. The set $Y$ has limiting density $s$. For every
return product $g$ of length $o(n^2)$, $Yg$ hits $(s+o(1))n$
fibres of $W$ on $A$ by (V3).

For a regular $h$ use $H_h$ and $d_U$ as in [Lemma VI](lem-kernel-averaging.md).
For any $U\subseteq A$, pass to limiting distributions of $d_U$
on $Y$ and $A$. At a common continuity level $t$ with limiting
mass $x$ on $A$ at or below $t$, the limiting mass on $Y$ above
$t$ is at least
$$
                            (s-\Phi_W(x))_+ .                         \tag{V4}
$$
Indeed at most $\nu_r\min(1,rx/m)$ in limiting expected density
of size $r$ cells contain a point of low degree after translation,
by the majorant argument in [(T11)](thm-kernel-tail.md). Count the hit cells minus these
cells, summing first up to fixed $r\le k$ and allowing at most
$1/k$ more cells in normalized units. Then let $k$ increase.

It follows that if $e(U,Y)=o(n^2)$, there exists a set of density
$\chi_W(s)$ with $o(n^2)$ ordered incidences with $U$.
Indeed the limiting zero level on $A$ has mass at least $\chi_W(s)$
by (V4) as $t\downarrow0$. Take points of lowest degree.
If $Y$ is independent at time $h$, apply this observation twice,
first with $U=Y$ and then with $U$ the resulting set. By [(M2)](thm-stable-mixing.md)
the two resulting sets give
$$
       f(h)>0\quad\Longrightarrow\quad 2\chi_W(s)+f(h)\le m .
$$
Equations [(T2)](lem-tuple-gaps.md) and [(S6)](thm-compression-profile.md) now bound the limiting normalized rank gap
by $G_c(\chi_W(s))$, taking every regular $h$ strictly below the
gap, since $|v|=o(n^2)$. This applies to every sequence of positive
gaps at ranks tending to $s$ by further extraction.

At each point of differentiability with $L'(s)<0$, left strictness
holds. To see the derivative bound explicitly, if the derivative
in absolute value exceeded the stated upper bound, choose a number
strictly between them. On arbitrarily small intervals about $s$
the mean cost per rank exceeds that number. Uniform convergence
gives individual normalized gaps of $L_n$ exceeding it on a diagonal
sequence of these intervals, contradicting the preceding estimate.
At points with zero derivative the bound holds directly. Since $L$
is Lipschitz, it is the integral of its derivative up to an additive
constant. This proves (V2). $\square$

For example, take $W$ minimizing at density $\alpha$ with
$m/3<\alpha\le m/2$. For $m/3\le x\le m/2$, the two smallest cell
sizes and $\sum_r r\nu_r\le m$ give
$$
       \alpha-\Phi_W(x)\ \ge\ 2\rho(m/2-x),\qquad
                \rho=(3\alpha-m)/m .
$$
This is the same estimate as in [(T11)](thm-kernel-tail.md). Consequently at
$m/3<s<\alpha$ one can use the upper bound
$J_c((\alpha-s)/\rho)$ in (V2). More generally let $d$ be the
limiting density of points in fibres of $W$ on $A$ whose sizes
diverge, defined by $d=m-\sum_r r\nu_r$. Then
$\chi_W(s)\ge ms/(m-d)$ if $d<m$, by (V1). In particular the
envelope detects a positive total mass in large fibres even when
each such fibre has size $o(n)$.
