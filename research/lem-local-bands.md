---
id: L-LOCAL-BANDS
status: proved
statement: "For transitive permutation letters on n≥2 points let a symmetric real array μ have μ(xa,ya)≥μ(x,y)−1 for each letter a and K values separated by ≥64n. Put p=n/K and use J,A for a real row y as in L-LOCAL-TRANSPORTS. For r>0 with r≥2(J+2)√A set s_x=|{v:|y(v)−y(x)|≤r}|. For every integer 1≤L≤n, except for at most 64pLA/r² points, the sum of 1/s_x over points with s_x≤L/(4p) is at most 256p."
requires: [D-ACTIONS, L-PERMUTATION-BANDS, L-LOCAL-TRANSPORTS]
---

# Comparing distances at a local scale

[Map](main-deletion.md) · Uses [D-ACTIONS](def-actions.md),
[the sorted row comparison of L-PERMUTATION-BANDS](lem-permutation-bands.md)
and [L-LOCAL-TRANSPORTS](lem-local-transports.md)

All norms and actions are on the given $n$ points, and
$J=1+\lfloor\log_2 n\rfloor$. Here $A$ is the maximum squared
displacement of $y$ per letter over nonempty words through $4n$.
The exceptional set in the statement can depend on $L$. We use
positive words going both ways, taking an inverse only in a
comparison. The number of targets and the numbers of entries
near the different distance levels can both vary.

## Input sets and the cost of a disagreement

Let the separated values be $t_1,\ldots,t_K$, and set
$$
 m_i=\max_u|\{x:|\mu(x,u)-t_i|\le5n\}|.
$$
Each $m_i\ge1$. Sorted rows of $\mu$ differ coordinatewise
by at most $n-1$, by the two directed paths between row labels.
This comparison uses only the one-step inequality and works for
real entries. By symmetry, for every $x$ take $m_i$ points $u$
with $|\mu(x,u)-t_i|\le6n$, calling this set $U_i(x)$. At fixed
$x$ these sets are disjoint. In particular $K\le n$.

At each $u$ take the $l_u\ge L$ distinct targets $z\in Z_u$
and permutations $P=P_{uz}$ and $N=N_{uz}$ of the local
transports lemma. We have
$$
 \mu(xP,z)\ge\mu(x,u)-4l_u,\qquad
 \mu(xN,z)\le\mu(x,u)+4l_u .                            \tag{1}
$$
For each threshold $t$ in $[t_i-n,t_i+n]$ compare the truth
values of $\mu(xP,z)\ge t$ and $\mu(xN,z)\ge t$. Let
$d_i(x,u,z)$ be the length of the set of thresholds on which
they differ, divided by $2n$.

For a fixed threshold both tests are true equally often as $x$
varies. Thus the number of disagreements is twice the count with
the first false and the second true. By (1) this latter orientation
requires $|\mu(x,u)-t|\le4l_u$. There are at most $m_i$ relevant
indices $x$ over the whole interval, since $l_u\le n$.
For each such $x$ the possible thresholds have length at most
$8l_u$. Integrating the count gives
$$
 \sum_x d_i(x,u,z)\le 8m_i l_u/n .
$$

Give the distance comparisons the following weights.
$$
 a_x=\sum_u\sum_{z\in Z_u}\sum_{i=1}^K
          \frac{d_i(x,u,z)}{m_i l_u^2},
 \qquad \sum_x a_x\le8K .                              \tag{2}
$$
One factor $l_u$ accounts for the target count, the other for
the width in (1). Averaging over the threshold interval supplies
the factor $1/n$ even for short paths.

## Staying in a neighbourhood of a row entry

Write $B_x=\{v:|y(v)-y(x)|\le r\}$, so $s_x=|B_x|$. Call $(u,z)$
bad for $x$ if $xP$ or $xN$ lies outside $B_x$. In the decomposition
of the corresponding permutation the final factor changes a value
of $y$ by at most $(J+2)\sqrt A\le r/2$. The first factor must
change it by more than $r/2$. Its squared displacement is at
most $4LA$. Thus for each $(u,z)$ at most $32LA/r^2$ points
$x$ are bad, counting both transports.

At a fixed $x$, use just $u\in U_i(x)$ and give each $(u,z)$
weight $1/(m_i l_u)$. The total weight is $K$. The total bad
weight summed over $x$ is at most $32nLA/r^2$, by dropping
$1/m_i\le1$ and using disjointness at each $x$. Discard the
points $x$ at which the bad weight exceeds $K/2$. This discards
at most $64pLA/r^2$ points.

## Missing levels at a common target

Fix a remaining $x$ with $s=s_x\le L/(4p)$. For each $z$ put
$V_z=\{\mu(v,z):v\in B_x\}$. From the good terms further discard
a term at level $i$ if $t_i$ is within $12n$ of a member of $V_z$.
At this $z$ at most $s$ levels can be affected, by the spacing.
For one level their weight is at most $1/L$ since there are
at most $m_i$ choices of $u$. Over all $z$ this costs at most
$ns/L\le K/4$. Thus at least $K/4$ weight remains.

For each $z$ group the levels farther than $12n$ from $V_z$
by the components of the complement in the line of the closed
$12n$-neighbourhood of $V_z$. There are at most $s+1$ groups.
For any retained $(u,z)$ at level $i$ in a group $G$ both
transported values belong to $V_z$. By (1) the first is at
least $t_i-10n$ and the second at most $t_i+10n$. The first
therefore lies above the entire component, the second below it.
The whole interval $[t_j-n,t_j+n]$ for each $j\in G$ lies
between these two values. Hence $d_j(x,u,z)=1$ for **every**
$j\in G$.

Let $E_{z,G}$ be the retained inputs for this group, and write
$i(u)$ for the unique input level at $x$. Their contribution
to (2) is at least
$$
 \left(\sum_{u\in E_{z,G}}\frac1{l_u^2}\right)
 \left(\sum_{j\in G}\frac1{m_j}\right)
 \ge
 \left(\sum_{u\in E_{z,G}}\frac1{m_{i(u)} l_u}\right)^2 .
$$
Indeed $\sum_{u\in E_{z,G}}1/m_{i(u)}^2\le\sum_{j\in G}1/m_j$,
so this is Cauchy–Schwarz. No equality of target counts is needed.
There are at most $n(s+1)$ such groups over all $z$. Summing
and using Cauchy–Schwarz again gives
$$
 a_x\ge\frac{(K/4)^2}{n(s+1)}\ge\frac{K^2}{32ns}.
$$
By (2) the reciprocal sizes in the statement sum to at most
$256n/K$. The [range bound](lem-local-rate.md)
uses this estimate with a separate $L$ for each size scale.
The [scaled version](lem-scaled-bands.md) also changes $L$
with the distance level and accounts for every scale together.
