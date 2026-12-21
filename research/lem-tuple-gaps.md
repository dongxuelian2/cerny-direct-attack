---
id: L-TUPLE-GAPS
status: proved
statement: "For stable m>0 and fixed j≥1 let κ_j mark the first positive density of j-tuples in A merged by one word on scale n². Then κ₁=0, κ₂≤c²/2 and 0≤κ_{j+1}−κ_j≤1/2. Sets of limiting density s with js>m compress at normalized cost ≤κ_j. At regular u with f(u)<m, u≤J_c(f(u))."
requires: [D-RESET-SCALES, T-TUPLE-NEIGHBOURS, T-SINGLE-JUMP, L-ROOTED-THINNING]
---

# Gaps between simultaneous mergers

[Route](main-kernel.md) · Uses [D-RESET-SCALES](def-reset-scales.md), [T-TUPLE-NEIGHBOURS](thm-tuple-neighbours.md), [T-SINGLE-JUMP](thm-single-jump.md), [L-ROOTED-THINNING](lem-rooted-thinning.md)

<a id="global-tuple-gaps"></a>

Fix a strongly connected sequence as in [(S5)](thm-compression-profile.md) with $m>0$. Keep the
subcubic rank density $\alpha$ from [Proposition I](prop-inverse-mass.md). We use the
[simultaneous merger thresholds](thm-tuple-neighbours.md#global-common-neighbours).
For each fixed integer $j\ge1$, let $\mathcal M_j(u)$ be the ordered
$j$-tuples of distinct elements of $A=Qv$ merged by **one** word
of length at most $\lfloor un^2\rfloor$. Extract monotone limits of
the sizes divided by $n^j$ and of the maximum counts at a specified
first entry divided by $n^{j-1}$. Call positive times regular at
common continuity points of these profiles and $d,f$. Put
$$
 \begin{aligned}
 \kappa_j&=\inf\{u>0:\ u\text{ regular and }
               \lim|\mathcal M_j(u)|/n^j>0\},\\
 \kappa&=\kappa_2,\qquad
 D_*=\sup_{j\ge1}(\kappa_{j+1}-\kappa_j),\qquad k=c^2/2 .
 \end{aligned}                                                       \tag{T1}
$$
Then $\kappa_1=0$, $\kappa\le k$ by the last-pair argument in
[Theorem IV](thm-single-jump.md), and $0\le\kappa_{j+1}-\kappa_j\le1/2$ by projection
and the pair bound. At a regular time the first-entry counts differ
by $o(n^{j-1})$ uniformly. Indeed route each entry to a maximizing
entry at the time with $n+|v|$ letters subtracted, using a return
$uv$ with $|u|<n$. All but $o(n^{j-1})$ tuples at that entry lift
since the return misses $o(n)$ points. Hence whenever $js>m$,
sets of limiting density $s$ compress at normalized cost at most
$\kappa_j$. Apply $v$ first. If this preserves the set size, a
uniform tuple at any regular time above $\kappa_j$ meets the
resulting set in $js/m+o(1)$ entries on average.

We use one increasing function on $0\le h\le m$,
$$
 J_c(h)=\min\left\{\frac{c+h-c(m-h-c)_+}{2},\
               \frac{(c+\min(m,q(m,h)))^2}{2}\right\}.               \tag{T2}
$$
Thus $J_c(0)=k$, $J_c(m)=1/2$. For $s\le m/2$, [(S6)](thm-compression-profile.md) reads
$G_c(s)=J_c(m-2s)$, and we put $G_c(s)=k$ above $m/2$.
At any regular $u$ with $f(u)<m$,
$$
                         u\le J_c(f(u)).
$$
Indeed some pair of $A$ takes more than $un^2$ letters. Use the last
$\lfloor un^2\rfloor$ distinct pairs on its shortest merging path
in the two counts of [(M5)](lem-rooted-thinning.md). This version works independently of the
supremum $T$ in [Lemma 9](lem-rooted-thinning.md). In particular if $u<1/2$ then
$f(u)\ge F_c(u)$, including the case $f(u)=m$.
