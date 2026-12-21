---
id: T-ROTATION
status: proved
statement: "In a strongly connected synchronizing DFA, |S|=n−m≥2,m≥4, suppose a proper cycle X of a permutation letter contains Q∖S and meets S. If |X|≥2m−1 or a letter of rank ≥n−1 sends some point from outside X into X, then c(S)≤3m−1."
requires: [L-ARRIVAL-SUPPORT, L-FRACTIONAL-CLIQUES]
---

# Rotation, forced omissions and the linear bound in every defect

[Route](main-arrivals.md) · Uses [L-ARRIVAL-SUPPORT](lem-arrival-support.md), [L-FRACTIONAL-CLIQUES](lem-fractional-cliques.md)

<a id="problem4-rotation-entry"></a>

Let $m\ge4$ and let the automaton be strongly connected and synchronizing.
Allow arbitrary finite alphabets and arbitrary initial $(n-m)$-sets $S$
of size at least two. Suppose a permutation letter $a$ has a cycle $X$
containing $Q\setminus S$ and meeting $S$, with $X\ne Q$.
Write $N=|X|$, $J=Q\setminus X$, and call a
letter $f$ with $Jf\cap X\ne\varnothing$ an entry. Then
$$
                           c(S)\le 3m-1                                  \tag{ROT}
$$
under **either** of these conditions.

* $N\ge 2m-1$.
* Some entry has rank at least $n-1$.

In particular this proves the bound for every such cycle when all letters
have rank at least $n-1$, with arbitrary other permutations, any number of
singular letters and arbitrary action of $a$ off $X$. The
[Wang–Dong construction](thm-two-block.md#problem4-two-block-proof) attains equality
at $N=2m-1$. For avoid-or-compress the usual avoidance bound gives
$\min(q,3m-1)$ in these domains. The cycle hypothesis is additional
structure on a feasible table in (FA3). The finite reduction alone
places the holes in a bounded set.

## A return inequality for arbitrary alphabets

For $B\subseteq S$ put $D=\max_{b\in B,y\ne b}p(b,y)$, using actual
first pair appearances capped at the proposed delay $L\le c(S)$.
Take $B\ne\varnothing$. In (FA4) one can take $B=R$ and $D\le m$
when $R$ is nonempty. Write $P_h$ for the pairs merging by time $h$,
and $M(w)=Q\setminus Qw$. Then for $x\in Bw$,
$$
 \bigcup_{v:\, |v|+h\le L-1-D-|w|}
     v^{-1}\big(N_{P_h}(xv)\big)\ \subseteq\ M(w)
       \qquad(h\ge1).                                             \tag{RET}
$$
Here $v^{-1}$ denotes set preimage. Indeed if $y\in Qw$ contributes,
its supplier and the supplier of $x$ are distinct and co-occur by
time $D$. Following $wv$ and a merger gives a contradiction.
The same missing set pays for **all** the terms, including different
$h$. This uses the joint-entry principle of (JEN) with the original
co-occurrence times.

For example fix a permutation word $u$ of positive length with $xu=x$.
Any set $A$ of partners of $x$ in $P_h$ forces
$\bigcup_{i=0}^t Au^{-i}\subseteq M(w)$ when
$t|u|+h\le L-1-D-|w|$. On each $u$-cycle $C$ meeting $A$ this costs
at least $\min(|C|,|A\cap C|+t)$ omissions, since each step grows a
proper nonempty segment union by at least one point. In particular
if a permutation letter has disjoint cycles of lengths $p,q$, $x$
is on the first, and a kernel pair meets both, first rotate $x$ to
its endpoint in $s<p$ steps. The successive partner preimages have
period $q/\gcd(p,q)$. With $d=|M(w)|<q/\gcd(p,q)$ one obtains
$$
             c(S)\le D+|w|+s+pd+1
$$
when $D$ uses uncapped finite appearances, by trying the $d+1$
rotations $s,s+p,\ldots,s+pd$. The full period of the pair can thus
overestimate the delay at a cheap entry.

## The rotation argument and the opposite-pair case

Assume $c(S)\ge3m$. Number $X$ modulo $N$ in the direction of $a$.
The largest run $D$ of holes on $X$ is at most $m$. Every state
co-occurs with every distinct member of $J$ within $D$ rotations.
Thus $P_{2m-1}$ has all its edges in $X$. There is an immediate kernel
pair by synchronization. If $N>2m$, one of its first $2m+1$ backward
rotations lies in $S$, since each hole rules out at most two rotation
times. Hence $N\le2m$. Each immediate pair generates its whole
rotation orbit in $P_N$.

At $N=2m$, the opposite pairs, if present as a kernel orbit, give
a perfect matching by time $m$. Every safe image through depth
$2m-1$ consists of $J$ and a transversal. Their row rank is at most
$m+1$. Any other kernel orbit is a union of cycles with total
independence number at most $m$. Equality is necessary and makes
them all even. Through depth $m-1$ every image then contains $J$
and alternates on each cycle, giving rank at most $1+m/2$ because
the cycles have length at least four. Both bounds contradict rank
growth. Indeed over the rationals the uncompressed rows through
depth $t$ span at least $t+1$ dimensions until full rank. A plateau
is invariant under all letters, hence contains the constant-word
images $|S|e_x$ for all $x$ by synchronization and strong connectivity.
This uses the growing flag of actual rows, in the same spirit as
[Strugacz's affine flags](thm-strugacz-strip.md#problem4-strugacz-strip).

Suppose $N\le2m-2$ and some kernel pair is nonopposite.
Choose an entry $f$ of defect at most one as in (ROT).
For $z\in Jf\cap X$, the two distinct partners from this orbit
must both be missing from $Qf$ by (RET), since $D+1+N\le3m-1$.
This contradicts the defect bound.

Now suppose all immediate pairs are opposite and $N=2k\le2m-2$.
The matching $M$ of opposite points lies in $P_k$. Some letter
$g$ pulls back $M$ to a nonmatching pair, since otherwise $M$
together with the diagonal is closed under every inverse image,
contrary to synchronization. Here $n>2$ and a nonmatching pair
means a distinct pair outside $M$. All such pullbacks lie inside
$X$ by the bound on $P_{2m-1}$.

In fact at least two distinct nonmatching pairs arise from $g$.
If a double fibre lands on a point whose partner is hit, each of
its two inputs gives such a pair with any supplier of that partner.
Otherwise let $d$ count double fibres and $j$ count entries from
$J$ under $g$. The $j$ entry targets have missing partners too,
since pairs touching $J$ are excluded. At most $j$ doubles can land
in $J$. Thus at least $d$ distinct partners are missing, using the
entire defect. Exactly $j$ doubles land in $J$, and the $2k-2d$
remaining single inputs of $X$ map bijectively to whole matching
blocks. Their pulled-back matching and the original matching
on these inputs differ in at least two edges if they differ at all.

For a new edge of circular distance $b<k$, the set $T=S\cap X$
avoids this difference since $k+1+2k-1\le3m-1$. The disjoint sets
$T,T+b$ fit inside a projected interval of length $2k-D+b$.
Consequently $D\le2(m-k)+b$. From any fixed $z\in X$ the first
forward visit to either endpoint takes at most $2k-b-1$ rotations,
with a unique extremal edge at each fixed $b$. Thus for one of
the two new edges this visit takes $s$ steps with
$$
 D+1+s+(k+1)\le 2m+k+1\le3m.
$$
Equality at $3m$ requires $b=D-2(m-k)$ and the unique extremal
placement, so we can achieve at most $3m-1$.

Use $z\in Jf\cap X$ for an entry of defect at most one.
The opposite partner is missing by (RET) applied to $M$.
The new edge after $s$ rotations forces a second, distinct omission,
a contradiction.

## The sharp odd length, with unrestricted letter ranks

It remains to treat $N=2m-1=2k+1$, where $k=m-1\ge3$.
Every immediate pair orbit has independence number at least $k$
because it avoids $S$. Its cycles all have odd length, so it forms
one odd cycle. Its maximum independent sets are exactly $N$ windows
of length $k$ in a suitable cyclic order (step two along the graph).
Indeed there is one gap of three steps and all other gaps have two.
All $a$-rotations of $S\cap X$ give these windows. In window coordinates
the graph joins $i$ to $i+k$ and $a$ adds a unit modulo $N$.
Every other pair of $X$ occurs in some window, so every immediate
kernel pair belongs to the same graph. Include all of $J$ in each
window row $W_i$ starting at $i$.

We use the [odd-cycle transformation lemma](lem-cycle-preservation.md#problem4-odd-cycle-span-refinement--odd-cycle-transformation-lemma-self-contained)
and its [equality conditions](lem-cycle-crossing.md#problem4-odd-cycle-equality-crossing).
The $N$ rows are independent over the rationals, a singular letter
preserves at most $k+2$ of them, and at equality its row kernel
is contained in the span of the preserved inputs. The row differences
$W_i-W_{i+1}=e_i-e_{i+k}$ will locate the kernels.
Strong connectivity supplies an entry $f$. Through depth $k+1$
all images are windows since the whole graph lies in $P_N$.
Thus $f$ preserves at least $k+1$ distinct rotations. All outputs
contain $z\in Jf\cap X$, which belongs to just $k$ windows, so $f$
is singular. Its kernel consists of disjoint doubled pairs and singletons.

**One doubled pair.** Either partner of $z$ in the cycle gives a
compression by first rotating to supply a preimage of that partner,
then applying $f$, rotating to the kernel and applying $f$ again,
provided the partner is hit by $f$. At least one partner is hit.
The cost is at most $D+1+2k+1\le3k+3$. To avoid a shorter word,
$D=k+1$, exactly one partner is hit, and the rotation from $z$ for
it costs $2k$. Hence in the actual direction of $a$ we may write
$S\cap X=[0,k-1]$, and the kernel has distance $k$, the unique
distance avoided by this interval. Use this numbering as window
coordinates. The only possible supplier of the hit partner is
$2k$, the last point reached from $S$. The kernel contains $z-1$.

The $k+1$ inputs $W_0,\ldots,W_k$ have exactly $k$ distinct
outputs by the rank bound and the common $z$. Their span contains
the kernel difference. By independence of the full window family
the doubled pair is $\{j,j+k\}$ for $0\le j<k$.
The $k$ outputs intersect on $X$ exactly in $z$. Thus exactly one
input from $J$ crosses. The remaining slot of $J$ receives the
double, as the inputs have empty common intersection on $X$.
The entry $z$ occurs already in $Sf$ so $z\le k$: if $z>k$,
then $Sf a^{2k-z}$ contains $2k$ and all of $J$ by time $k$,
beating the required supply cost. Hence $z=j+1$, and $2k$ maps
to $z+k$.

Let $t_i$ be the start of $W_i f$. Consecutive outputs agree at
step $j$ and otherwise differ by one exchanged point, so their
starts traverse the $k$ windows containing $z$ monotonically,
with one repeat. A reversal would repeat another window.
For $0\le i<k$, the output avoids $2k$, since it contains $J$
and is reached by time $k$. Also $t_0\in\{0,1\}$, by rotating
its last point to $2k$ as above. An increasing traversal starts
at $z-k+1$, giving $z=k-1$ or $k$. A decreasing traversal starts
at $z$, hence $z=1$, $j=0$ and $k=3$ (start $-1$ at index three).
The following words give the contradictions. For each nonrepeat
step $i$, $if$ is the departing point and $(i+k)f$ the arriving
point, which determines all the arrows used here.

* For $z=k$, $a^{2k}f$ supplies $k-1,2k$ from $k-2,2k$.
  Append $a^kf$.
* For $z=k-1$, $a^{k+1}f$ supplies $k-1,2k-1$ from $J,2k$.
  They map to $k-2,2k-2$, so append $ff$.
* In the decreasing case $a^4f$ supplies $1,4$ from $J,6$.
  They map to $3,0$, so append $ff$.

**At least two doubled pairs.** Two different kernel edges cover the
whole cycle by backward rotations through $N-2$, so all images
through depth $k+2$ are windows. The $k+2$ rotations at depths
$0,\ldots,k+1$ exhaust the preservation domain of $f$.
The two edges must be consecutive under rotation by $a$, and there
are exactly two. Otherwise rotations through $N-3$ suffice (the
largest spacing between marked positions is at most $N-2$),
giving $k+3$ preserved windows.

By equality, $f$ has exactly one entry target $z$ and maps the
preserved inputs onto all $k$ windows containing it. The one vacant
slot in $J$ receives a doubled pair since $k+2$ windows have empty
intersection on $X$. Write the other pair as $\{i,i+k\}$.
Its target in $X$ differs from $z$ and is absent in some output.
The unique input window missing this pair is $W_{i+k+1}$, so it
lies in the preservation domain. The corresponding missing window
for the pair sent to $J$ lies outside. These two missing windows
are consecutive under $a$, making $W_{i+k+1}$ an endpoint of the
$k+2$ successive rotations. Also $W_i,W_{i+1}$ belong to the
domain by the row-kernel condition. They lie at opposite offsets
$\pm k$ from that endpoint in window coordinates. Their offsets
in rotation time, measured inward, sum to $2k+1$ and are both at
most $k+1$. Thus they are $k,k+1$ in some order. Since $k$ is
invertible modulo $2k+1$, $a$ acts by $+1$ or $-1$ in window
coordinates. Orient and translate so $a$ adds one and $S=W_0$.

The two kernel edges now start at $j,j+1$ with $j=0$ or $k-1$
(their starts must lie in $[0,k]$, with the missing window for
the internal double at either endpoint of $[0,k+1]$).
The pair sent to $J$ starts at $r=1$ or $k-1$, respectively.
Again the output starts traverse all $k$ windows containing $z$
monotonically with repeats at the two kernel steps. The first
start $b$ is zero or one. Indeed $Sf$ is a preserved input, and
from a start $2\le b\le k+1$ we could reach $W_{k+2}$ by depth
$1+k+2-b\le k+1$, enlarging the preservation domain.

Here is the explicit final calculation. Put $\epsilon=+1$ or $-1$
for the traversal direction. The starts are
$t_i=b+\epsilon(i-|\{j,j+1\}\cap[0,i)|)$.
At nonrepeat steps the images of $i,i+k$ are $t_i,t_i+k$ if
increasing, and $t_i+k-1,t_i-1$ if decreasing. The internal double
maps to $z-\epsilon$ for $j=0$ or $z+\epsilon$ for $j=k-1$,
as follows by using the shared input $k$ in steps $0,k$.
Here $z=b+k-1$ if increasing and $z=b$ otherwise.
The table gives an edge $\{x,x+k\}$ in $Sa^u f$ modulo $N$,
and a rotation $v$ sending it to a kernel edge. The two suppliers
in each row lie in $Sa^u$, in the displayed order.

| $j$ | $\epsilon$ | $u$ | suppliers | $x$ | $v$ |
|---|---|---|---|---|---|
| $0$ | $+$ | $k+2$ | $0,2k$ | $k-2+b$ | $k+3-b$ |
| $0$ | $-$ | $k+2$ | $2k,0$ | $k+2+b$ | $k-1-b$ |
| $k-1$ | $+$ | $2k$ | $0,2k$ | $b$ | $k-1-b$ |
| $k-1$ | $-$ | $2k$ | $2k,0$ | $b-1$ | $k-b$ |

The word $a^u f a^v f$ costs at most $3k+2$ except in the first
row when $k+b<5$. For $(k,b)=(3,0)$ use $v=0$ since $x=1$.
For $(3,1),(4,0)$ the first row gives respectively $[2,5]$ and
$[2,6]$ on $X$ after $a^u f$. Applying $f$ to these intervals
gives sets containing $1,4$ and $0,4$, respectively. Append $ff$
to $a^u f$. This proves (ROT).

The [independent controls](../scripts/problem4/check_rotation_entry.py)
use direct set images for the boundary words and a separate check
of the cyclic spacing argument. The proof applies for all $m\ge4$.
Within the proper-cycle hypothesis the remaining case has
$m<N\le2m-2$ and every entry has defect at least two.
In the general problem even the existence of a permutation moving
all the holes on one cycle requires additional hypotheses.
