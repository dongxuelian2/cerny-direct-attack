---
id: L-ROOTED-BANDS
status: proved
statement: "In a synchronizing n-state DFA let B be rooted, C the intersection of its minimum images, M=|C|≥2 and s=n−M. Suppose K≥max(1,8s) full merging lengths occur on pairs in C, with successive gaps at least 8n. For a real row y on C put Δ=max over B-words g through length n of ∑_{x∈C,xg∈C}|y(xg)−y(x)|². Except on U⊆C of size ≤256Ms/K there are radii r_x≥0 with ∑_{x∈C∖U} r_x²≤256MΔ/K and ∑_{x∈C∖U} 1/|{v∈C:|y(v)−y(x)|≤r_x}|≤196M/K."
requires: [D-DELETION-KERNELS, L-ROOTED-CLIQUES, L-PERMUTATION-BANDS]
---

# Transport on the intersection of minimum images

[Map](main-deletion.md) · Uses [D-DELETION-KERNELS](def-deletion-kernels.md),
[L-ROOTED-CLIQUES](lem-rooted-cliques.md) and the counting argument
of [L-PERMUTATION-BANDS](lem-permutation-bands.md)

Write $\mathcal I=\mathcal I(B)$ and let $\mu$ denote the **full**
pair merging length with zero diagonal. Every $B$-word maps each
$I\in\mathcal I$ bijectively onto a member of $\mathcal I$.
The common set $C$ can change under a single letter. Restricted
to the points starting and ending in $C$, the word is injective.
Counting all of $C$ as a permutation domain would miss some
threshold disagreements.

## Maximizing the number above a threshold

For $x\in C$ and an integer $t$ define

$$
 H_x(t)=\max_{I\in\mathcal I}|\{v\in I:\mu(x,v)\ge t\}|.
$$

Since $C$ lies in the sink, for each $u,z\in C$ choose a $B$-word
$g_{uz}$ of length at most $n$ taking $u$ to $z$. Sending a
maximizing image for $u$ along that word gives

$$
 H_u(t+n)\le H_z(t)\le H_u(t-n).                         \tag{1}
$$

The second comparison uses $g_{zu}$. The maximizing images may
depend both on the point and on the threshold.

Let $t_1<\cdots<t_K$ be the chosen levels. Put

$$
 m_i=\max_{u\in C}\big(H_u(t_i-n)-H_u(t_i+n+1)\big).
$$

Write $H_x(t)$ as the count in $C$ plus the maximum count in
$I\setminus C$. The latter is nonincreasing in $t$ with total
drop at most $s$. In particular $m_i\ge1$ since $t_i$ occurs
in $C$, and the $C$-count within $n$ of $t_i$ at any $u$ is at
most $m_i$. By (1) for every $x\in C$,

$$
 H_x(t_i-2n)-H_x(t_i+2n+1)\ge m_i.
$$

At all but at most $s$ indices for this $x$, there are at least
$m_i$ choices $u\in C$ with $|\mu(x,u)-t_i|\le2n$. Indeed the
enlarged bands are disjoint, so a shortfall consumes at least
one unit of the outside drop. For those indices choose disjoint
sets $U_i(x)$ of $m_i$ such inputs each.

## Two partial bijections

For given $u,z$ use the following domain $D_{uz}\subseteq C$.
Require $x^+=xg_{uz}\in C$ and require a preimage $x^-\in C$
with $x^-g_{zu}=x$. The preimage is unique. At most $s$ points
of $C$ fail each requirement by injectivity on $C$. On the domain,

$$
 \mu(x^+,z)\ge\mu(x,u)-n,\qquad
 \mu(x^-,z)\le\mu(x,u)+n.                                \tag{2}
$$

Let $d_i(x,u,z)$ indicate that the two left sides disagree on being
at least $t_i$, and put it equal to zero outside the domain.
For fixed $u,z,i$ at most $3m_i$ disagreements occur.

* Within $n$ of $t_i$ in the original row the count is at most $m_i$.
* Below that band a disagreement requires $\mu(x^+,z)\ge t_i$.
  Apply $g_{uz}$ to a maximizing image for $H_u(t_i+n)$.
  All $H_u(t_i+n)$ high entries reach levels at least $t_i$.
  All the low starting points just counted also belong to that
  image because they lie in $C$. Their outputs are distinct from
  the high outputs. Thus there are at most
  $H_z(t_i)-H_u(t_i+n)\le m_i$ by (1).
* Above the band a disagreement requires $\mu(x^-,z)<t_i$.
  Apply $g_{zu}$ to a maximizing image for $H_z(t_i+n)$.
  The $x^-$ are distinct members of $C$ outside the high entries,
  yet reach levels at least $t_i$ at $u$. Their number is at most
  $H_u(t_i)-H_z(t_i+n)\le m_i$.

This avoids paying $s$ missing points separately at each threshold.

## The reciprocal bound

Sum over $u,z\in C$. For each $x\in C$ put

$$
 a_x=\frac1M\sum_{u,z}\sum_i d_i(x,u,z)/m_i,\quad
 c_x=\frac1M|\{(u,z):x\notin D_{uz}\}|,
$$

$$
 b_x=\frac1M\sum_{u,z:\,x\in D_{uz}}
  \left(|y(x^+)-y(x)|^2+|y(x^-)-y(x)|^2\right).
$$

Summing in $x$ gives at most $3MK,2Ms,2M\Delta$, respectively.
For the inverse term change variables from $x$ to $x^-$ and use
the forward word $g_{zu}$. Omit $U=\{x:c_x>K/128\}$, of size at
most $256Ms/K$. For all remaining points take $r_x^2=128 b_x/K$
and write $B_x$ for the ball in the statement.

Fix a remaining $x$. For each $z$ call an input $u$ bad if $x$
is outside the domain or either transported point lies outside
$B_x$. The mean number of bad inputs over $z$ is at most $K/64$.
Hence some $z$ has at most $K/16$ bad inputs and
$\sum_{u,i}d_i(x,u,z)/m_i\le4a_x$. Besides the at most $s\le K/8$
missing input sets, discard the indices with fewer than half
their inputs good, costing at most $K/8$ more.

At least $3K/4$ indices remain. The
[gap count](lem-permutation-bands.md#missing-levels-have-a-cost-in-both-directions)
now applies verbatim with (2), $h=n$ and $V=\{\mu(v,z):v\in B_x\}$.
Indeed if $|B_x|<K/4$, discarding thresholds within $3n$ of $V$
still leaves at least $K/2$ of them. Each good input of a remaining
index disagrees at all thresholds in its gap. Thus
$1/|B_x|\le4/K+64a_x/K^2$. Summing proves the second bound, since
$4+64\cdot3=196$. The radii bound follows from the sum of $b_x$.
