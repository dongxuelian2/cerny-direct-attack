---
id: R-SEPARATED-DENSITIES
status: proved
statement: "On an extracted strongly connected synchronizing sequence with positive cubic ratio use α≤m≤b_* and a fixed price P as in R-CUBIC-PRICE. Write b_i=lim r(in)/n for fixed positive integers i. If b_i<2α then m−α≥1/(P(i+1)). In particular b_*>α, and m=α forces b_*≥2α. In the latter case for every s=o(n²) with r(s)/n→α, all but o(n) points on any minimizing image through s are both unavoidable under prepending and individually separated under appending through κn² for some fixed κ>0."
requires: [D-RESET-SCALES, R-CUBIC-PRICE, L-DIAMETER-AVOIDANCE, T-PROTECTED-OUTPUT]
---

# A strict separation at linear length

[Route](main-rank-ratios.md) · Uses [D-RESET-SCALES](def-reset-scales.md), [R-CUBIC-PRICE](cor-cubic-price.md), [L-DIAMETER-AVOIDANCE](lem-diameter-avoidance.md) and [T-PROTECTED-OUTPUT](thm-protected-output.md)

The state diameter may be linear. The price $P$ is fixed
throughout, including when the integer $i$ is varied.

*Proof.* Choose the word $u$ of [R-CUBIC-PRICE](cor-cubic-price.md)
and let $Z=Qu$. Every fibre of $u$ meets every image
through $H=\lceil n^2/P\rceil-1$. If $b_i<2\alpha$, take
$X=Qa$ achieving minimum rank through $in$. For large $n$,
$|X|<2|Z|$, so some fibre meets $X$ in exactly one point
$p$. Thus $a^{-1}\{p\}$ meets every image through $H-in$.
This proper set has pair merge diameter at most $in$.

Start at a time $s=o(n^2)$ with $r(s)/n\to m$. The
[diameter avoidance bound](lem-diameter-avoidance.md)
applied to this fibre gives
$$
      r(s)-r(H-in)
           \ge \left\lfloor\frac{H-in-s}{(i+1)n}\right\rfloor .
$$
Divide by $n$ and use $r(H-in)/n\ge\alpha-o(1)$.
This proves the gap for fixed $i$. When $m>\alpha$,
$b_*>\alpha$ already follows from $b_*\ge m$. When
$m=\alpha$, every $b_i\ge2\alpha$, giving the stronger
inequality on taking the infimum.

Now let $X=Qa$ be a minimizing image as in the last
assertion, with $m=\alpha$. At least $2|Z|-|X|=|X|-o(n)$
members of $X$ are sole representatives of fibres of $u$,
and each belongs to $Qwa$ for $|w|\le H-|a|$. The mass-$n$
row $n\mathbf1_Z/|Z|$ has atoms at most $2/\alpha$ after
every word through $H$, since $Z$ is independent there.
Apply [T-PROTECTED-OUTPUT](thm-protected-output.md) to
each representative with selector $a$ and common window
$\min(H-|a|,n^2)$. Its factor $G$ is bounded in terms of
$P,\alpha$ and $|a|=o(n^2)$. Hence one $\kappa>0$ works
for all these representatives $p$, giving both
$$
     p\in Qwa,\qquad pw\notin (X\setminus\{p\})w
                            \qquad (|w|\le\kappa n^2).
$$
The constants and the exceptional count are uniform over
the minimizing images. $\square$

The second case can still leave a small set of vertices
supporting all early edges on $X$. The bound $b_*\ge2\alpha$
for that case complements the [small-diameter result](cor-capacity-selectors.md)
which imposes this inequality for every $m$ when $\Delta=o(n)$.
