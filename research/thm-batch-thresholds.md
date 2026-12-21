---
id: T-BATCH-THRESHOLDS
status: proved
statement: "If arbitrary sets have limiting density s>0 and normalized compression time T>κ_j, the onset of positive density of jointly mergeable j-tuples in stable A, then js≤m and f((T−κ_j)⁻)≤d(κ_j⁺)−c+(m−(j+1)s)₊."
requires: [T-TUPLE-NEIGHBOURS, T-FAST-CLOSURE]
---

# Onset times for merging batches

[Route](main-reset.md) · Uses [T-TUPLE-NEIGHBOURS](thm-tuple-neighbours.md), [T-FAST-CLOSURE](thm-fast-closure.md)

**Corollary 17.** Write $\kappa_j$ for the infimum of regular $u>0$
at which $\mathcal M_j(u)$ has positive limiting density. Put
$a=\lim_{t\to\infty}(1-d(t))$. Thus
$0\le a\le m$, $\kappa_1=0$ and $\kappa_j\le(j-1)/2$ by the pair
bound. Also $\kappa_2\le c^2/2$ by (S4) on the last distinct pairs
of a slow pair from $A$. Indeed, take a regular $u$ with $f(u)=0$.
Some pair in $A$ takes more than $un^2$ letters, and (S3) holds
with $h=0$ by lifting each fast neighbour. Thus $u\le c^2/2$.

For arbitrary sets of limiting density $s>0$ with normalized
compression time tending to $T>\kappa_j$,
$$
 js\le m,\qquad
 f((T-\kappa_j)^-)\ \le\
 d(\kappa_j^+)-c+(m-(j+1)s)_+ .                                    \tag{R15}
$$
If $R$ denotes the reset time on the extracted subsequence, then
for every finite $J\ge2$,
$$
 \limsup R/n^3\ \le\ \int_0^a
 \min\left(\frac12,\
       \min_{\substack{2\le j\le J\\js>m}}
          \frac{\kappa_j}{\lceil js/m\rceil-1}\right)\,ds .          \tag{R16}
$$
An empty inner minimum contributes $+\infty$. One may further cap
the integrand by a piecewise continuous uniform bound for one drop
at density $s$, for example (S6) or (R9) on its domain.

*Proof.* For regular $\kappa_j<\lambda<t<T$, applying $v$ gives an
independent set in $H_t$ of limiting density $s$. Theorem 16
applies to $\mathcal M_j(\lambda)$, which has positive density.
Choose a tuple with at most $((m-(j+1)s)_++o(1))n$ common
neighbours. Let $u$ merge it within $\lambda n^2$ letters.
The image $Auv\subseteq A$ misses at most
$(d(\lambda^+)-c+o(1))n$ points, by comparison with every later
continuity point of $d$. The common image of the tuple has
$(f(h)+o(1))n$ neighbours in $A$ for regular $0<h<t-\lambda$.
Each hit neighbour lifts through $uv$ to a distinct common neighbour
in $H_t$. This proves (R15) by taking $t$ up to $T$, $\lambda$
down to $\kappa_j$ and $h$ up to $T-\kappa_j$.

For (R16) first reach rank at most $(a+\epsilon)n$ at cost $O(n^2)$,
using a fixed large continuity point of $d$. Consider a current set
of limiting density $s$ away from the finitely many breakpoints
$js/m\in\mathbb Z$. At any regular $\lambda>\kappa_j$, a uniformly
chosen tuple in $\mathcal M_j(\lambda)$ meets a given subset of
$A$ of limiting density $s$ in $js/m+o(1)$ entries on average,
by the rooted counts in Theorem 16. Hence some tuple meets it in
at least $\lceil js/m\rceil$ entries. First send the current set
into $A$ by $v$. If this already removes $\lceil js/m\rceil-1$
points, the step is complete. Otherwise the limiting density stays
$s$, and merging the chosen tuple gives at least that many drops
at total cost at most $(\lambda+o(1))n^2$.

On each closed subinterval between breakpoints this estimate is
uniform by subsequence selection. Greedily use the best available
step there. Charge its cost to the guaranteed number of ranks
crossed, leaving further crossed ranks free. A step crossing an
interval boundary costs $O(n^2)$ and occurs at most once per
boundary. Use the pair bound in small neighbourhoods of the
breakpoints, then shrink these neighbourhoods, send
$\lambda\downarrow\kappa_j$ for each $j$ and let $\epsilon\downarrow0$.
The same argument with a finite mesh gives the additional cap
for piecewise continuous single-drop bounds. $\square$

In particular, $\liminf_{j\to\infty}\kappa_j/j=0$ suffices for
$R=o(n^3)$. For $s\ge\epsilon>0$ and $j\epsilon\ge2m$, the quotient
in (R16) is at most $2m\kappa_j/(j\epsilon)$, and the interval below
$\epsilon$ costs at most $\epsilon/2$. Thus a cubic lower bound
along a subsequence requires **linear growth** of the positive-density
merger thresholds, in addition to the initial zero interval of $f$.
The tuple size is fixed before taking each limit in $n$.
