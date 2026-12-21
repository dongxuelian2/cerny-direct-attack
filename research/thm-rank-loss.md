---
id: T-RANK-LOSS
status: proved
statement: "Under strongly connected cubic delay use R, r and γ of T-INTEGER-RATIOS. If 1+γ<p<q≤3, R is constant on an open interval containing p and reaching q from below, then r(n^p)−r(Cn^p)≤n^(1+p−q+o(1)) for each fixed C>1. If R is constant on (a,b), 1+γ≤a<b≤3, then r(n^p)−r(n^s)≤n^(1+s−b+o(1)) whenever a<p≤s<b."
requires: [P-INVERSE-MASS, L-STABLE-COUPLING, T-INTEGER-RATIOS]
---

# A signed comparison without the square-root term

[Route](main-rank-ratios.md) · Uses [P-INVERSE-MASS](prop-inverse-mass.md), [L-STABLE-COUPLING](lem-stable-coupling.md) and [T-INTEGER-RATIOS](thm-integer-ratios.md)

The [finite product proof](thm-finite-rank-loss.md) gives another
derivation of this power estimate. Take $T=n$, start at a
slightly smaller interior power and end at a power just below
the right endpoint. The total loss is $o(n)$, and the initial
logarithmic factor fits before $n^p$.

The comparison leading to (AE8) sums absolute errors over
a linear number of fibres. Here we keep the signs until after
taking the first variation of the optimization. Only fibres
on which two **integer** counts differ require an error
estimate. An exponential derivative makes that estimate
uniform even for fibres of large mass.

## Exponential weights

Fix $0<\eta<1$ and put $\lambda=\log(2n)/n^2$. Maximize over
nonnegative rows of mass $n$ the function
$$
 \min_u\left\{\sum_i\psi((xM_u)_i)+\lambda |u|\right\},
                \qquad \psi(t)=(1-e^{-\eta t})/\eta .
$$
The empty word bounds the minimum by $n$. All active words
have length at most $n/\lambda=o(n^3)$. Take the law on
active words at a maximum given by the minimax argument of
[P-INVERSE-MASS](prop-inverse-mass.md). For each fibre $F$
of such a word write $m=x(F)$ and $g_F=e^{-\eta m}$. The
expected input gradient $g=\mathbb E_u\sum_F g_F b_F$
satisfies $(z-x)g\le0$ for every nonnegative row $z$ of
mass $n$.

In particular, as $n\to\infty$,
$$
                    xg/n\ge 1-\eta/\alpha-o(1).                 \tag{1}
$$
Indeed take $z$ uniform of mass $n$ on a subcubic image
$A_*$ of density tending to $\alpha$. Each composite
$A_*u$ has size $(\alpha+o(1))n$ uniformly. Apart from
$o(n)$ inputs of $A_*$ the occupied fibres thus have one
input of $A_*$ each. On these distinct fibres the sum of
$1-g_F$ is at most $\eta\sum_F m=\eta n$. This gives (1)
by $xg\ge zg$.

If $y$ is a convex combination of $xM_w$ through length $l$,
comparison of $wu$ with $u$ and concavity give
$$
 0\le(x-y)g,\qquad
 (x-y)g+\mathbb E_u\sum_F g_F f_\eta(y(F)-m)\le\lambda l,
 \qquad f_\eta(z)=z+(e^{-\eta z}-1)/\eta .                         \tag{2}
$$
Indeed $g_F f_\eta$ is exactly the tangent remainder of
$\psi$ at $m$. For each fixed $\theta>0$,
$$
          f_\eta(z)\ge c_{\eta,\theta}|z|
                              \qquad (|z|\ge\theta)               \tag{3}
$$
with $c_{\eta,\theta}>0$, by strict convexity and
$f_\eta(0)=f_\eta'(0)=0$. The factor $g_F$ is the same in
the gradient and the large-deviation cost.

## Comparing two cuts

Fix $D>2$. For $s\le t$ with logarithms to base $n$ in a
compact subinterval of a common open rank interval above
$1+\gamma$, let $r_i=r(i)$, $d_i=r_i-r(Di)$ and let $A_i$
be a minimizing image at $i=s,t$. Put $D_0=r_s-r_t=o(n)$
uniformly. Take $y_i$ from
[L-STABLE-COUPLING](lem-stable-coupling.md) with
$T=\lceil6n\log(2n)\rceil$. The two rows are chosen
independently of the active word. They are mixtures through
$2i$, and the return words fit through $Di$. For each fibre
put
$$
 c_i=|A_i\cap F|,\qquad
 Y_i=(r_i/n)y_i(F),\qquad z_i=y_i(F)-m .
$$
By equal total mass in the coupling, for either sign,
$$
          \sum_F [\pm(Y_i-c_i)]_+\le d_i+n^{-4}.                 \tag{4}
$$
By (1) and (2),
$$
 \mathbb E_u\sum_F g_F(Y_s-Y_t)
        \ge (1-\eta/\alpha-o(1))D_0-2\lambda t .                 \tag{5}
$$
On $c_s=c_t$ the sum is bounded above by $d_s+d_t+2n^{-4}$
using (4) and $g_F\le1$.

On $E=\{F:c_s\ne c_t\}$ we have
$$
      Y_s-Y_t\le D_0m/n+|z_s|+|z_t| .
$$
For fixed $0<\theta<1/8$, (2) and (3) give
$$
 \mathbb E_u\sum_{F\in E}g_F(|z_s|+|z_t|)
 \le 2\theta\,\mathbb E_u\sum_{F\in E}g_F
               +O_{\eta,\theta}(\lambda t).
$$
An integer gap of at least one on $E$ implies
$$
  1\le |Y_s-c_s|+|Y_t-c_t|+D_0m/n+|z_s|+|z_t|.
$$
Sum with weights $g_F$ and absorb $2\theta$ times the
weighted count. By (4) and $\sum_F m=n$ this gives
$$
 \mathbb E_u\sum_{F\in E}g_F
        \le 4(d_s+d_t+D_0)+O_{\eta,\theta}(\lambda t+n^{-4}).
                                                               \tag{6}
$$
The weighted count is $o(n)$ uniformly. Consequently
$\mathbb E_u\sum_{F\in E}g_F m=o(n)$ as well. To see this
first bound $m$ by a fixed cutoff on the small fibres, and
on the rest use $g_F\le e^{-\eta\,\mathrm{cutoff}}$ and
$\sum_F m=n$. Let the cutoff increase after taking the limit.

Combining the estimates with (5), for every fixed
$\delta>0$ we may choose $\eta,\theta$ sufficiently small,
then $n$ sufficiently large, to obtain
$$
       r_s-r_t\le (1+\delta)(d_s+d_t)
                              +O_\delta(\lambda t+n^{-4}).       \tag{7}
$$
All constants can depend on the sequence and the fixed
interval. In particular the error in (7) is linear in $t$.

## Iterating the comparison

Take $q'<q$ above $p$, choose a fixed $D>2$ and use the
geometric cuts $t_j=D^j n^p$ inside a compact subinterval
from just below $p$ to just above $q'$. As in the
[growth argument for (AE2)](thm-integer-ratios.md), write
$d_j=r(t_j)-r(t_{j+1})$ and $J=\lfloor(q'-p)\log_D n\rfloor$.
Assume $d_0\ge1$. For a constant $C_0$ depending only on the
room to the left and $D$, some negative index $i$ in this
range has $d_i\le C_0\sum_{l=i+1}^0d_l$. Otherwise the
backward sums over $\Omega(\log n)$ indices grow by a factor
greater than $1+C_0$ each time, exceeding $n$ for $C_0$
sufficiently large.

Put $S_j=\sum_{l=i+1}^j d_l$. Apply (7) at $t_i,t_{j+1}$.
Since $d_i\le C_0 S_j$, for $0\le j<J$ it gives
$$
       S_{j+1}\ge A S_j-O_\delta(\lambda t_{j+1}),
       \qquad A=1+\frac{1-\delta C_0}{1+\delta}.
$$
Take $\delta$ small enough that $1<A<2<D$. Solving backwards,
the error series has ratio $D/A>1$. Its last term is
$O_{D,\delta}(A^{-J}\lambda n^{q'})$, and $\lambda n^{q'}=o(n)$.
Thus
$$
              d_0\le S_0=O_{D,\delta}(n A^{-J}).
$$
Let $\delta$ decrease to zero, then $D$ to two and $q'$ increase
to $q$. This gives the first estimate for a doubling.
The estimate is uniform for starting exponents in any
compact subinterval below $q'$, using the same left margin
and $C_0$. Hence finitely many doublings give the result
for any fixed $C$, and $O(\log n)$ doublings from $n^p$
to $n^s$ give the second assertion on letting $q'$ tend
to $b$. $\square$

In particular if a plateau reaches three from the left,
the loss at exponent $p$ is bounded by $n^{p-2+o(1)}$.
The value of the profile at the endpoint is immaterial.
