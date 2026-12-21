---
id: T-INTEGRATED-RANK
status: proved
statement: "For a graph on n vertices with optimum clique-polytope mass D and optimizer y, span all optimizer differences and x−y for feasible denominator-r grids with r(D−x(Q))≤u. The integral of the dimension over 0≤u≤1 is ≤n−D."
requires: [L-COVER-RANK]
---

# Integrating the ranks of all mass levels

[Route](main-budgets.md) · Uses [L-COVER-RANK](lem-cover-rank.md)

<a id="problem4-integrated-rank"></a>

For any graph on $n$ vertices let $D$ be the clique-polytope
optimum, $b$ its optimal affine dimension, and $y$ one optimizer.
For $0\le u\le1$ let $V(u)$ be spanned by

* all differences between optimizers, and
* $x-y$ for every feasible grid point $x\in r^{-1}\mathbb Z^n$,
  over **all** positive integers $r$ with $r(D-x(Q))\le u$.

Let $H(u)$ be the rank of the clique indicators whose weight is
**greater** than $u$ in at least one optimum fractional cover.
Then
$$
 \boxed{\dim V(u)+H(u)\le n,\qquad
         \int_0^1\dim V(u)\,du\le n-D.}                          \tag{IR1}
$$
More precisely the right side in the integral can be reduced
by $\int_0^1 H(u)\,du-D$. These bounded monotone rank functions
have only finitely many changes of value.

**Proof.** In an optimal cover a column of weight $\lambda>u$
must be tight at every indicated $x$. A positive slack would
cost at least $\lambda/r>D-x(Q)$ by (FB3) with no restoration.
It is tight at all optimizers as well. Thus the two spans are
orthogonal. Take any extreme optimal cover. Its positive columns
are independent by (RG1), and each weight is at most one.
Their contribution to the integral of the threshold count
is exactly their total weight $D$. Taking the rank across all
optima can only increase this integral. This proves (IR1).

**A time inequality at positive gap.** Suppose a family of
mass-$M$ prefix points on the same $1/r$ grid has affine dimension
$a$ at depth $t$, $M>1$. Allow $j$ further letters. Take as target
either $G_{t+j}$ with $U_{t+j}=Q$, or $P_h$ with $t+j+h<c(S)$.
Require $t+j<c(S)$ in both cases. Use $D,b$ for the target,
and suppose $0<\theta=r(D-M)<1$. Put $R=\min(n,a+j+1)$. Then
$$
       \boxed{\theta b+(1-\theta)\max(b+1,R)\le n-D.}             \tag{IR2}
$$
Indeed the cumulative images have affine dimension at least
$R-1$ by the invariant-hull argument in (FB5). Their differences
from $y$ span at least $R$ dimensions since $D\ne M$, and at
least one of these directions is outside the zero-sum space.
Thus $\dim V(u)\ge\max(b+1,R)$ for $u\ge\theta$ and it is at
least $b$ elsewhere. Integration proves (IR2). In particular
for $\theta\le1/2$,
$$
                         R+b\le2(n-D).                           \tag{IR3}
$$
The two ranks grow in different families. The same integral
also charges intermediate grid masses without counting any
direction twice.

## A shorter deadline for the first unit of fractional gain

Assume $n\ge2m$, $m\ge2$, and $c(S)>\lfloor3m/2\rfloor$.
For any interval $m\le p\le q\le\lfloor3m/2\rfloor$ on which
$\gamma_i=s+\delta$ with $0<\delta<1$ fixed, one has
$$
                  q\le m-1+\delta(p-b_p).                       \tag{IR4}
$$
Apply (IR2) at $G_q$ to the ordinary integral row starting at
zero depth, with $j=q$ and $R=q+1$ since $q<n$. Use
$b_q\ge b_p+q-p$ and $n-D=m-\delta$. The same calculation
applies up to any $q<\min(n,c(S))$.

If $G_m$ is triangle-free, then
$$
                    \boxed{\gamma_{\lfloor3m/2\rfloor}\ge s+1.}  \tag{IR5}
$$
No condition on the suffix cover is needed. Every later graph
is triangle-free and has half-integral optimum by the tight
edge argument of (FB11). If $\gamma_m=s$, then $\alpha(G_m)=s$,
and there is a matching of size $m$. Indeed for a maximum
independent set $S$ the optimum cover spends one unit at each
point of $S$. Its edges to the complement certify Hall's
condition as in (FB11). Here $c(S)>m+1$, so (MA1) gives a
compatible $(s+1)$-set by $m+1$. If $\gamma_m=s+1/2$, the
last index of that plateau is at most
$m-1+\lfloor(m-b_m)/2\rfloor$ by (IR4), or compression
intervenes. This gives (IR5) in all cases. In particular a
candidate for $L=3m$ with $\beta_{m-1}\le s+1$ in this setting
must satisfy
$$
 \gamma_i=\beta_{3m-1-i}=s+1
             \qquad(\lfloor3m/2\rfloor\le i\le2m).              \tag{IR6}
$$
The [integral deadline](thm-integral-deadline.md#problem4-integral-deadline) below also
gives a compatible set at the left endpoint.

More generally **without any restriction on the graph**, for
$m\ge2$ and $m+1\le i<c(S)$ we have
$$
             \gamma_i\ge s+1-\frac{m-1}{\min(i,n-1)}.           \tag{IR7}
$$
By (RG3) $\gamma_i>s$. For a gain $\delta<1$, (IR2) implies
$(1-\delta)\min(n,i+1)\le m-\delta$, giving the result.
For $i\le n-1$ the stronger inequality is
$\delta(i-b_i)\ge i+1-m$. The same lower bounds apply to
$\beta_h$ whenever $i+h<c(S)$, replacing $b_i$ by $d_h$
in the stronger inequality when $\delta=\beta_h-s<1$.
For example at $L=3m$, $n\ge2m$, the suffix mass at depth
$m$ is strictly greater than $s+1/2$.
