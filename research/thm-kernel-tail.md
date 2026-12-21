---
id: T-KERNEL-TAIL
status: proved
statement: "For Y=Qz⊆A of density b with |z|=o(n³), m/(j+1)<α≤m/j and w=j((j+1)α−m)/m, at common continuity level t with limiting density x of d_U≤t in A, the limiting density of d_U>t in Y is ≥max{b−x,w(m/j−x)₊+(1−w)(m/(j+1)−x)₊}, normalizing by n."
requires: [L-KERNEL-AVERAGING, P-PRUNE-NEIGHBOURS]
---

# A lower bound for the degree distribution on a word image

[Route](main-kernel.md) · Uses [L-KERNEL-AVERAGING](lem-kernel-averaging.md), [P-PRUNE-NEIGHBOURS](prop-prune-neighbours.md)

For $a\in[0,m]$ let $W_a(U)$ be the $\lfloor an\rfloor$ points
of $A$ of lowest $d_U$, with an arbitrary tie rule and truncation
at $|A|$. Suppose $Y=Qz\subseteq A$ with $|z|=o(n^3)$, $|Y|/n\to b$.
Choose an integer $j\ge1$ with
$$
  \frac{m}{j+1}<\alpha\le\frac mj,\qquad
  \rho=\frac{(j+1)\alpha-m}{m},\qquad w=j\rho\in(0,1].
$$

**Theorem VII.** Pass to any subsequence on which the empirical
distributions of $d_U$ on $A$ and $Y$, with mass $1/n$ per point,
converge weakly. At every common continuity level $t$ put
$x=\lim|\{p\in A:d_U(p)\le t\}|/n$. Then
$$
 \lim\frac1n|\{p\in Y:d_U(p)>t\}|
 \ \ge\ \max\left\{b-x,\
            w(m/j-x)_++(1-w)(m/(j+1)-x)_+\right\}.                    \tag{T11}
$$
In particular for any such $Y$ and any $U\subseteq A$,
$$
 e(U,Y)\ \ge\ w\,e(U,W_{m/j}(U))
       +(1-w)e(U,W_{m/(j+1)}(U))-o(n^2).                              \tag{T12}
$$
If $e(U,Y)=o(n^2)$, then $e(U,W_{m/j}(U))=o(n^2)$.

*Proof.* Pass further so the number of size $r$ cells of $\mathcal P$
divided by $n$ tends to $\nu_r$ for $1\le r\le j$. Then
$$
           \sum_{r=1}^j(j+1-r)\nu_r\ge (j+1)\alpha-m .
$$
Use a continuous majorant $\phi$ of $\mathbf1_{[0,t]}$ taking
values in $[0,1]$ and zero above $t+\eta$, for $0\le t<1$.
Under [(T10)](lem-kernel-averaging.md) the expected number of size $r$ cells containing a point
with $d_{Ug}\le t$ is at most the sum of $\mathbb E_g\phi(d_{Ug})$
over their $r(\nu_r+o(1))n$ points. The $L^2$ error contributes
$o(n)$ by Cauchy–Schwarz. Each remaining cell forces a point of
$Yg$ with $d_{Ug}>t$, apart from $o(n)$ exceptions by [(T3)](prop-prune-neighbours.md).
Lifting back to $Y$ gives distinct points with $d_U>t-o(1)$.
Use continuity at $t$ and then let $\eta\downarrow0$. The lower
bound is at least
$$
                  \sum_{r=1}^j \nu_r(1-rx/m)_+.
$$
The endpoint $t=1$ is immediate. For $m/(j+1)\le x\le m/j$,
$1-rx/m\ge(j+1-r)(1-jx/m)$ when $r\le j$. This gives the required
second term. For $x<m/(j+1)$ that term is $\alpha-x\le b-x$.
The ordinary bound $b-x$ holds throughout. Integrate the tails
over $0\le t\le1$ to obtain (T12), using subsequence selection
for arbitrary sequences. $\square$
