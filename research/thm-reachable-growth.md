---
id: T-REACHABLE-GROWTH
status: proved
statement: "For stable density m=1−c>0 at positive continuity time t of f and any h∈[f(t),m], put r=m−h. The reachable fast-pair density L at ⌊tn²⌋ satisfies 2L≤1−r−min(c,m)(√(h²+r²)−h)/2."
requires: [T-REACHABLE-CUT]
---

# Counting slow edges as the union of closures grows

[Route](main-reset.md) · Uses [T-REACHABLE-CUT](thm-reachable-cut.md)

<a id="global-reachable-growth"></a>

**Theorem 12.** Let $t>0$ be a continuity point of $f$ and take
$j=\lfloor tn^2\rfloor$. For any $h\in[f(t),m]$ put
$$
 r=m-h,\qquad z=\frac{\sqrt{h^2+r^2}-h}{2}.
$$
With $L$ as in Theorem 11,
$$
                  2L\le 1-r-z\min(c,m).                           \tag{R5}
$$

*Proof.* The case $r=0$ follows by counting all pairs. First take
$0<r<m-f(t)$, with $h=m-r$. We will pass to the endpoint by
continuity. Put $\theta=r-z$. The useful identities are
$$
 z(h+z)=r^2/4,\qquad 0<z\le r/2\le\theta,\qquad m-\theta=h+z\ge r/2.
$$
Call a set $Y=Au$ with $|u|\le P$ a seed. In each seed every vertex
has at least $rn$ neighbours in $G=G_j$ for large $n$, even at the
shifted threshold $j+P$, by lifting fast neighbours to $A$.
There is also a uniform cut estimate. In any partition of a seed
into parts of sizes $xn+o(n),yn+o(n)$, with $x+y=m$, the slow edges
between the parts number at least
$$
  (\phi(x,y)-o(1))n^2,\qquad
  \phi(x,y)=p(r-p),\qquad p=\min(x,y,r/2).                         \tag{R6}
$$
Indeed the slow graph on $A$ at time $j+P$ satisfies (M1) and has
uniform degree $(m-f(t)+o(1))n$. Complementation changes the
diagonal convention on at most $o(n)$ entries per row under a
return, by the $o(n)$ loss, and a shift of $P$ changes each row by
$o(n)$ at a continuity point. The proof of [Theorem 8](thm-stable-mixing.md#global-pollard)
therefore applies to this graph. Lift each element of $Y$ once to
$A$ through $u$. The two lifted sets have the same sizes, and a
slow edge between them at time $j+P$ maps to a slow edge at time
$j$. Applying (M2) gives (R6). This also proves uniformity by
passing to limits of part sizes on any sequence of exceptions.

Use the stabilized family of [Theorem 3](thm-fast-closure.md#global-skew-closure) with
input threshold strictly between $rn$ and $(m-f(t))n$, separated
from both by a fixed multiple of $n$. There are boundedly many
closures. Each has an ordering starting with its seed, in which
every subsequent vertex has at least $rn$ slow neighbours earlier
in the order. Each vertex thus has at least $rn$ slow neighbours
in its own closure. Every $Aw$ lies in a member of the family.

For $D\subseteq Q$, write $s(D)$ for the number of unordered slow
edges inside $D$, and set
$$
 \Phi(D)=2s(D)/n^2-r|D|/n.
$$
Start with $D=A$. While a closure $C$ contains a point outside $D$
and $|C\cap D|\ge\theta n$, replace $D$ by $D\cup C$. We claim that
$$
 \Phi(D\cup C)-\Phi(D)\ge z|C\setminus D|/n-o(1).                  \tag{R7}
$$
Pass to limits for the finitely many sizes. Let the seed of $C$
have densities $x$ outside $D$ and $y$ inside $D$. The increment
from the seed alone is at least $\phi(x,y)-o(1)$. Indeed the sum
of its internal degrees at the new vertices pays for $rx$, and
the edges across the split are counted once more in $2s$.

Read the rest of $C$ in its order. Each new vertex outside $D$
contributes at least $r/n$ after subtracting its vertex cost.
For a vertex already in $D$ with $wn$ earlier vertices in $C\cap D$,
there are at least $(r-w)n$ earlier neighbours outside $D$. Up to
$w=\theta$ this contributes at least $2(r-w)/n$ with zero vertex
cost. Each credited edge has its later endpoint at the step that
credits it. Thus it suffices to verify
$$
 \phi(x,y)+2\int_{\min(y,\theta)}^\theta(r-w)\,dw\ \ge\ zx,
 \qquad x=m-y.
$$
The integral is the limit of the sums over successive old vertices.
If $y\ge\theta$, either $x\le r/2$, giving $x(r-x)\ge zx$, or
$\phi=r^2/4=z(m-\theta)\ge zx$. For $r/2\le y\le\theta$ we have
$\phi=r^2/4$ and the integral term supplies at least $z(\theta-y)$.
For $y<r/2$ the loss from $r^2/4$ is $(r/2-y)^2$. The extra
integral term up to $r/2$ is at least $r(r/2-y)$, covering both
this loss and $z(r/2-y)$. This proves (R7).

At termination let $|D|/n\to d$. Since $\Phi(A)\ge0$ and each
closure enters at most once, $\liminf\Phi(D)\ge z(d-m)$.
If $D=Q$ this saves $zc$ in the doubled pair count. Otherwise
each closure meeting the exterior has fewer than $\theta n$ points
in $D$ and has size at least $(m-o(1))n$. Such a closure exists
by strong connectivity. Hence the exterior has size at least
$(m-\theta-o(1))n\ge(z-o(1))n$. Every vertex in $D$ occurring
together with any exterior point in some $Aw$ has at least
$(r-\theta)n=zn$ slow neighbours outside, by the internal degree
of that closure. For every other vertex in $D$ all its cross pairs
lie outside $\mathcal R(A)$.

Sum $2s(D)$ and the full degrees in $G$ outside $D$. This pays
for the baseline $r$ and the surplus $\Phi(D)$, using each slow
cross edge once. The second copy of each slow cross edge and the
excluded fast cross pairs give at least $zd-o(1)$ more in the
doubled count divided by $n^2$. This saves at least $zm$.
Taking subsequences for the two termination cases proves (R5).
$\square$
