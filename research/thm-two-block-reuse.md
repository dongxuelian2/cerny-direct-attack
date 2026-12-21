---
id: T-TWO-BLOCK-REUSE
status: proved
statement: "In the unpadded two-block family k=m−1≥2 with R=P, every choice of shortest marked fault words gives I=F=m−2, ε=1, N=m and v=2m−1."
requires: [T-ALL-SIZE-BUDGET, T-TWO-BLOCK]
---

# Sharpness requires a linear amount of reuse

[Route](main-budgets.md) · Uses [T-ALL-SIZE-BUDGET](thm-all-size-budget.md), [T-TWO-BLOCK](thm-two-block.md)

For the [unpadded two-block family](thm-two-block.md#problem4-two-block-proof)
take $k=m-1\ge2$, $R=P$, so the $X$ of (AS1) is the whole
active cycle. In this calculation use $X,Y$ for the two
chains as in the construction. The complete profile is
$$
 \begin{aligned}
   &e_s=0,\qquad e_{s+1}=k+2,\\
   &e_{s+1+j}=2k+1+j\quad(1\le j\le k),\qquad c=3k+2,\\
   &\boxed{\epsilon=1,\quad N=m,\quad v=2m-1,\quad
                      I=F=m-2.}                                \tag{AS6}
 \end{aligned}
$$
The last equality holds for **every** permitted choice of
the starting rows and shortest fault words. Thus even optimizing
those choices cannot make the repeated dimension sublinear.

**Arrival times.** The [late row calculation](thm-paid-flag.md#problem4-paid-flag)
gives the first larger set $B=P\cup Y\cup\{z\}$ at $k+2$.
It is unique. Through that time the $k$ pair blocks
$\{x_i,y_i\}$ remain missing by their merging times, so all
singletons, including $z$, are required. No $x_i$ for $i\ge2$
has yet appeared with $z$. Indeed the rows through $k$ are
the successive windows, the next active part is $Y$ or
$\{y_2,\ldots,y_k,z\}$, and one more letter can supply at
most $x_1$ from the $X$ chain. The first joint appearance
of $x_1,y_2$ is later, since producing them at $k+2$ would
require $z,y_1$ at $k+1$. Thus $x_1$ cannot be chosen either.

At $2k+j$ the $k-j+1$ disjoint pairs $\{x_i,y_i\}$ for
$i\ge j$ are still missing, as they merge in at most
$k-j+1$ letters. This proves the lower bound for $e_{s+1+j}$.
At $2k+1+j$ take $P\cup X\cup\{z,y_1,\ldots,y_j\}$.
The pairs $z,x_i$ were supplied by $Ba^i$ with the time
of $B$ charged. For $x_i,y_b$ with $b\le j$, use $Sa^b$
if $i>b$, and $Ba^i$ if $i<b$, using $z,y_{b-i}$ as inputs
in the latter case. If $i=b$, the row $Y_*a^i$ from the
late row calculation supplies the pair from $z,x_k$.
The remaining pairs are already covered by $S,B$ or their
indicated images. This proves the profile of times. The
points of $P$ are mandatory in every maximum set, since
each has appeared with every point by that point's first
arrival.

**First faults and spaces.** The only intervals of length
above one have lengths $k+2$ and $k$. Both $S$ and $B$ have
first fault length $2k+1$ on $P$. To check this, let $q_i$
count the two points of index $i$ with multiplicity.
Either letter shifts $q_i$ to $q_{i+1}$ for $i<k$.
The new $q_1$ under $a$ is the old count on $z,x_k$ and
under $b$ it is the old count on $p_0$. Starting from $S$
or $B$, all $q_i$ remain one through step $k$. For $S$
this follows from the windows. For $B$ the point $z$
persists that long, as $y_k$ is present before each of
those steps and $b$ fixes $z$. Also $x_k$ cannot arrive from
$B$ before $k$. In both cases $P$ stays full by the replacement
from the last pair. The shift now keeps $q_k=1$ through
$2k-1$, hence $P$ full through $2k$. The word $a^{2k}b$
gives a missing slot from $S$ and a double from $B$.

For every shortest fault from $S$, the first $k$ prefixes
give the windows and the next letter must be $a$, since
otherwise $q_1$ stays one at $k+1$ and $q_k$ at $2k$.
With coordinate rows denoted by $e_x^{\,T}$, put
$$
        U=\operatorname{span}\{e_{y_i}^{\,T}-e_{x_i}^{\,T}:
                                  1\le i\le k\}.
$$
Thus $M_s=U+\mathbb R(e_z^{\,T}-e_{y_1}^{\,T})$ has dimension
$k+1$. From $B$ the first $k-1$ prefixes preserve $z,P$
and all the pair counts, so $M_{s+1}\subseteq U$ and its
dimension is $k-1$ by (AS1). All other intervals contribute
zero. This proves (AS6). Here $b=k-1$, so (AS7) accounts
for all the unused dimension. For the common choice $a^{2k}b$
the first $k-1$ prefix differences from the two sets are
opposites, so even the marked rows in (AS4) cancel in pairs.
Consequently (AS8) is exact on the family for this choice.

The identity locates a precise obstacle to the general bound.
On this sharp family the directions used twice exchange
partners inside pairs. Directions changing the pair totals
are left unused in the same amount. A general comparison
between these two dimensions would have to survive the
absence of a prescribed pairing and account for the other
terms of (AS3).
