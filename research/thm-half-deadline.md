---
id: T-HALF-DEADLINE
status: proved
statement: "Under n≥2m,m≥2, if G_m has 2m−1 nonisolates, compression or a compatible (s+1)-set occurs by ⌊(3m+1)/2⌋, improving to ⌊3m/2⌋ if γ_m>s."
requires: [T-ODD-GAP, T-INTEGRAL-DEADLINE]
---

# Time cost of the last half unit

[Route](main-budgets.md) · Uses [T-ODD-GAP](thm-odd-gap.md), [T-INTEGRAL-DEADLINE](thm-integral-deadline.md)

Let $n\ge2m$, $m\ge2$, $p=\lfloor3m/2\rfloor$, and suppose
$G_m$ has $2m-1$ nonisolated vertices. Then compression or a
compatible $(s+1)$-set occurs by
$$
                \boxed{\lfloor(3m+1)/2\rfloor.}                 \tag{OG3}
$$
If $\gamma_m>s$ the deadline improves to $p$. Indeed while
both events are absent, the support is fixed by (ID2) and
(OG1) applies at every depth. By (RG3) the mass is $s+1/2$
from $m+1$ onward, or already from $m$ if $\gamma_m>s$.
For a plateau starting at $u$ the last possible depth is
$m-1+\lfloor(u-b_u)/2\rfloor$ by (IR4), giving both claims.
All depths used are below $n$. For odd $m$, delay beyond $p$
therefore requires **both** a partition at $m$ and a unique
fractional optimizer at $m+1$.

In particular suppose $c(S)\ge3m$ and a compatible gain is
still absent at the deadline in (OG3). The support at $m$
is at most $2m$ by (ID2). The $2m$ case gives a compatible
gain by $m+1$ via (MA1), and (OG3) excludes $2m-1$. Thus
**at most $2m-2$ vertices are nonisolated** and the triangle
in (ID1) is compulsory. In fact (ID3) with $i=\lfloor(3m+1)/2\rfloor$
forces the triangle with an immediate collision in $G_{m+2}$,
since $2i-v\ge m+2$.

Once a compatible gain occurs by $2m$, an additional bound
$\beta_{m-1}\le s+1$ fixes the common mass at $s+1$ up to depth $2m$.
The first time of this gain and the dimension remaining at
that time still matter for the compression bound.

## Which triangles can actually cause delay?

The peeling step makes sense for **every** support size in
(ID2). For $e\le t\le i$ start with $G_t[X]$. While a
nonempty independent set has equally many neighbours, delete
it together with those neighbours. Denote the remaining vertex
set by $K_t$ for the chosen sequence. The projected rows remain
maximum, witness every vertex and nonedge, and have no common
point, by the same matching argument. In particular the process
ends with strict expansion or the empty graph. Put $D_2=|J|+v/2$.
For every choice of the deletions,
$$
 \begin{aligned}
 \gamma_t=D_2 &\ \Longleftrightarrow\
                         G_t[K_t]\text{ is triangle-free},\\
 \omega(G_t[K_t])\ge r\ge3 &\ \Longrightarrow\
                    D_2-\gamma_t\ge\tfrac12-\tfrac1r .
 \end{aligned}                                                  \tag{OG4}
$$
Indeed the gap from half the order on $X$ is unchanged at each
peel. With strict expansion one can delete any one vertex $u$
and still match every independent set of the remaining graph
into its neighbourhood. The upper bound by half its order
follows by matching the vertices of weight above half as in
(ID2). Hence on $K_t$ every optimizer has every coordinate at
least $1/2-(D_2-\gamma_t)$. Summing on the clique proves the
second assertion. For a triangle-free remainder the half
vector suffices.

Now take $v<2m$ and $0\le j\le i-e$, with $a_i+j\ge v$.
For **each** such peeling at $t=i-j$ there exist a triangle
$T$ in $G_t[K_t]$ and a word of length at most $j$ such that
$$
                   |Tw|=1\quad\text{or}\quad Tw\in E(H).         \tag{OG5}
$$
To see this take the edge optimizer with one on $J$ and each
deleted independent set, zero on its deleted neighbours, and
half on $K_t$. If all its images through $j$ are edge-feasible
in $H$, they are optimal there. Their affine dimension is at
least $j$ by the reset argument, contradicting (ID2). Thus
some singleton or edge of $H$ pulls back to a clique of
weight greater than one. A point of weight one has no positive
neighbour, so the clique must contain three points of $K_t$.
This proves (OG5). The first collision in this word still
gives (ID4), though the points just before that collision need
not lie in $K_t$.

Every peeled pair sum at $t$ is one on the ordinary rows
through $t$. For each peeled pair record the first depth
at which a row hits both or neither, using infinity if none
exists. Let $l_u$ count those records at most $u$, for
$t\le u\le i$. The surviving $(v-|K_t|)/2-l_u$ equations
on $X$ and the mass equation are independent since $K_t$ is
nonempty. Thus
$$
             |K_t|+2l_u\ge 2(a_u+1)-v\ge 2u+2-v .
$$
At $j=v-i$ this lower bound reaches at least $t+2$ by $u=i$.

For example, take $i\ge m+1$ with $2i-v\ge e$ in this
no-gain setting. Use $j=v-i$ and $t=2i-v$. Whenever $t\ge m+1$
one obtains the simultaneous budget
$$
       \frac{t+1-m}{t-b_t}
          \ \le\ \gamma_t-s\
          \le\ m-\frac v2-\frac16                              \tag{OG6}
$$
Indeed (RG3) and the optimal cover rank bound give
$b_t\le m-1$, so the left side lies in $(0,1]$. For gains
below one apply the stronger inequality of (IR7) with $t<n$.
The right side follows from (OG4) and (OG5).
For $v=2m-1$, (OG1) actually rules out the delay
altogether at such a cut by (RG3). For smaller supports the
triple in (OG5) and the remaining time for its common image
are additional constraints even when the mass inequality is
inconclusive.

**A single cut for the linear bound.** For $m\ge6$, $n\ge2m$,
$c(S)\ge3m$, put $i=\lceil3m/2\rceil$. Either there is a
compatible $(s+1)$-set by $i$, or all of the following hold.

* The support is fixed from $e$ through $i$, with
  $i+1\le v\le2m-2$.
* For every $m+2\le t\le 2i-v$ and every peeling at $t$,
  there is a triangle in the remaining graph carried to one
  state or a pair still missing at $i$ by a word of length
  at most $i-t\le\lceil m/2\rceil-2$.
* Throughout this interval,
  $(t+1-m)/(t-b_t)\le\gamma_t-s\le m-v/2-1/6$.

Indeed use (OG3) and (ID2) for the first assertion, then
(OG5) at $H=G_i$ with $j=i-t$, since $a_i+j\ge2i-t\ge v$.
The proof of (OG6) applies at each such $t$. The interval
contains $m+2$. In the first branch the larger set can be
used in (FB6). The remaining cost depends on the time spent
before its first appearance.
