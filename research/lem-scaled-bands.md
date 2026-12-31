---
id: L-SCALED-BANDS
status: proved
statement: "For transitive permutation letters on n≥2 points let a symmetric array μ satisfy μ(xa,ya)≥μ(x,y)−1 for each letter a and have K≥1 entries with values spaced at least 64n apart. For a nonconstant real row y use J=1+⌊log₂ n⌋ and A=max ‖yM_w−y‖²/|w| over words of length 1 to 4n. With r=2(J+2)√A and s_x=|{v:|y(v)−y(x)|≤r}| one has ∑_x 1/s_x=O((n/K)J²), with an absolute constant."
requires: [D-ACTIONS, L-PERMUTATION-BANDS, L-LOCAL-TRANSPORTS, L-LOCAL-BANDS]
---

# Choose the target count using the multiplicity of the distance

[Map](main-deletion.md) · Uses [D-ACTIONS](def-actions.md),
[the sorted row comparison](lem-permutation-bands.md),
[L-LOCAL-TRANSPORTS](lem-local-transports.md)
and [the integrated comparisons of L-LOCAL-BANDS](lem-local-bands.md)

The scale in the [first range proof](lem-local-rate.md) uses a
single number of targets for a given neighbourhood size. When
some distance occurs infrequently it can be matched at only
a few targets. Counting those targets separately allows a
smaller neighbourhood radius. We give the simultaneous count.

## Distance intervals with controlled growth

Keep every $J$th value in the ordered list, starting with the
first. Write $t_i$ for the retained values, $1\le i\le k$,
so $k\ge K/J$ and their spacing is at least $64Jn$.
For $R\ge5$ define
$$
 m_i(R)=\max_x|\{u:|\mu(x,u)-t_i|\le Rn\}|.
$$
For each $i$ choose $R_i=5+8j$ with $0\le j<J$ such that
$$
 1\le m_i=m_i(R_i),\qquad m_i(R_i+8)\le2m_i .             \tag{1}
$$
This is possible since $m_i(5)\ge1$ and $2^J>n$.

In every row $x$ choose $m_i$ inputs $u\in U_i(x)$ with
$|\mu(x,u)-t_i|\le(R_i+1)n$. Indeed the sorted rows of
$\mu$ differ coordinatewise by at most $n-1$, by transitivity
in both directions and the one-step hypothesis. The intervals
of radii $(R_i+8)n$ are disjoint by the spacing, so the
chosen sets at each $x$ are disjoint. In particular
$\sum_i m_i\le n$.

## A common charge for all scales

For **each** power of two $L\le n$ and each $u$ take the
$l=l_{L,u}\ge L$ targets $z\in Z_{L,u}$ and their transports
$P,N$ taking $u$ to $z$ as in the local transports lemma.
The first has a word of length through $4l$ and the inverse
of the second has such a word. Thus
$$
 \mu(xP,z)\ge\mu(x,u)-4l,\qquad
 \mu(xN,z)\le\mu(x,u)+4l .                              \tag{2}
$$
Let $d_i(x,L,u,z)$ be the fraction of thresholds in
$[t_i-n,t_i+n]$ where the two transported values lie on
different sides, with equality assigned to the upper side.
The [integration argument](lem-local-bands.md) gives
$$
 \sum_x d_i(x,L,u,z)\le 8m_i l/n .
$$
Indeed at any threshold the two directions of disagreement
have equal counts, since $P,N$ permute the row indices.
The orientation with the first below and the second above
or equal needs $|\mu(x,u)-t_i|\le5n$ and has threshold
length at most $8l$. Symmetry and (1) bound the number of
possible $x$ by $m_i$. Consequently
$$
 A_x=\sum_L\sum_u\sum_{z\in Z_{L,u}}\sum_{i=1}^k
       \frac{d_i(x,L,u,z)}{m_i l_{L,u}^2},
 \qquad \sum_x A_x\le 8kJ .                              \tag{3}
$$
This charge includes all target scales once. It will be used
for all neighbourhood sizes without a second summation over
scales.

## Select a scale for each level

For $B_x=\{v:|y(v)-y(x)|\le r\}$ write $s_x=|B_x|$.
Fix a power of two $S$ and consider $S\le s_x<2S$.
Points in classes $S>k/256$ together contribute at most
$256n/k$ to the reciprocal sum, so assume $S\le k/256$.

Discard levels with $m_i>n/(32S)$. At most $32S\le k/8$
are lost, since $\sum_i m_i\le n$. For each remaining level
let $h_i$ be the largest power of two through $m_i$ and put
$$
 L_i=32 S h_i\le n .
$$
For each $u\in U_i(x)$ take just the targets for $L=L_i$,
giving each $(i,u,z)$ weight $1/(m_i l_{L_i,u})$.
The initial weight is at least $7k/8$.

We discard terms of two kinds.

1. **A point moves too far.** Either $xP$ or $xN$ lies
   outside $B_x$. For fixed $L,u,z$ this happens for at
   most $32LA/r^2$ points. Indeed the final factor changes
   each value by at most $r/2$, and each first factor has
   squared displacement at most $4LA$. For a fixed $L$
   all the selected $m_i$ satisfy $1/m_i\le32S/L$.
   At a fixed $x,u$ at most one $i$ applies. Thus after
   weighting and summing over $x,u,z$, this loss for $L$
   is at most $1024nSA/r^2$. Over all $L$ discard those
   points $x$ of the size class losing more than $k/4$.
   Their number is at most $4096JnSA/(kr^2)$.
2. **A level is near a possible output.** For fixed $x,z$
   put $V_z=\{\mu(v,z):v\in B_x\}$. Discard an input at
   level $i$ if the distance from $t_i$ to $V_z$ is at
   most $(R_i+8)n$. At fixed $z,i$ the weight is at most
   $1/L_i$ because at most $m_i$ inputs apply. For each
   $v\in B_x$ there are at most $2m_i$ such targets by
   (1). The total near weight at level $i$ is at most
   $2s_x m_i/L_i\le1/4$, since $m_i<2h_i$ and $s_x<2S$.

Every remaining point $x$ therefore retains weight at least
$k/4$. The reciprocal sum over points discarded in step 1
over all $S$ is bounded by
$$
 \frac{4096 J^2 n A}{k r^2}=O(n/k).                      \tag{4}
$$

## One reverse comparison for different numbers of targets

At a remaining $x$ and fixed $z$, group the retained terms by
the component $G$ of $\mathbb R\setminus V_z$ containing $t_i$.
For every term both transported values are in $V_z$. The
first is at least $t_i-(R_i+5)n$ and the second at most
$t_i+(R_i+5)n$ by (2) and the input condition. The near
test therefore places the first above the entire component
and the second below it. For every **represented** level $j$
in this group the interval $[t_j-n,t_j+n]$ lies within $G$.
Hence $d_j(x,L_i,u,z)=1$ for each term and each such $j$.

Write $E$ for the terms of one group, $I_E$ for its represented
levels and $l_e=l_{L_i,u}$ for $e=(i,u,z)$. Their contribution
to (3) is at least
$$
 \left(\sum_{e\in E}\frac1{l_e^2}\right)
 \left(\sum_{j\in I_E}\frac1{m_j}\right)
 \ \ge\
 \left(\sum_{e\in E}\frac1{m_{i(e)}l_e}\right)^2 .
$$
This is Cauchy–Schwarz, since at most $m_j$ inputs occur at
level $j$ for a fixed target. The indices $(L_i,u,z)$ are
distinct over all retained terms at this $x$, by disjointness
of the input sets. Thus no contribution to (3) is used twice,
even when $L_i$ varies inside a group.

There are at most $n(s_x+1)$ groups, so another application
of Cauchy–Schwarz gives $A_x\ge k^2/(32ns_x)$. Summing over
all remaining $x$ in (3) gives reciprocal sum $O(nJ/k)$.
Including (4) and the large classes and using $k\ge K/J$
proves the claim. The [range argument](lem-local-rate.md)
converts this count into a bound on the displacement per letter.
