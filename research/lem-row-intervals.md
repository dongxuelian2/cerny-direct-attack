---
id: L-ROW-INTERVALS
status: proved
statement: "Given n≥1 real values y(x) and radii r_x≥0, let B_x={v:|y(v)−y(x)|≤r_x}. There is a row z taking at most 66∑_x 1/|B_x| distinct values, all from y, with ∑_x |y(x)−z(x)|²≤64∑_x r_x². For every set U of indices and t>0, at most 3|U|+64∑_{x∉U} r_x²/t² entries have |y(x)−z(x)|≥t."
requires: []
---

# Approximating a row using intervals of unequal radii

[Map](main-deletion.md) · [Application to permutation letters](thm-transitive-subcubic.md)

Give each entry weight $1/|B_x|$. Visit the entries in nondecreasing
order of $y(x)$, breaking ties arbitrarily. Whenever the weight
accumulated since the last selection reaches $1/66$, select the
current value as a centre and restart at zero. The total weight
is at least one. Thus there is a centre, and their number satisfies
the claimed bound. Any interval containing no centre has total
weight less than $1/66$, since its entries are consecutive.

Take $z(x)$ to be a nearest centre to $y(x)$ and put
$d_x=|y(x)-z(x)|$. For $t>0$ let $F(t)$ count $d_x>t$ and $R(t)$
count $r_x>t$. We prove

$$
 F(4t)\le2R(t)+\tfrac18 F(2t).                            \tag{1}
$$

Partition the line into half-open intervals of length $t$. Consider
any interval $I$ with an entry having $d_x>4t$. It contains no
centre. Write $m$ for its number of entries and $m'$ for the combined
number in $I$ and its two neighbours.

* If more than half of the $m$ radii exceed $t$, the entries of
  $I$ cost at most twice their contribution to $R(t)$.
* Otherwise at least $m/2$ entries have $B_x$ contained in these
  three intervals. The weight in $I$ is at least $m/(2m')$, hence
  $m'>33m$. Some neighbouring interval contains more than $16m$
  entries. Every one of them has distance greater than $2t$ from
  the centres, by comparison with the given entry in $I$.
  Charge $m$ to that neighbour. Any neighbour can be charged at
  most twice.

This proves (1). Integrate with weight $2t$ and use
$\int_0^\infty 2t F(ct)\,dt=c^{-2}\sum_x d_x^2$ for $c>0$.
Then
$\sum_x d_x^2\le32\sum_x r_x^2+\tfrac12\sum_x d_x^2$,
as required. The estimate allows repeated coordinates and zero
radii.

For the tail estimate let $S=\sum_{x\notin U}r_x^2$.
Use $R(t)\le |U|+S/t^2$ in (1). Iterating

$$
 F(t)\le 2|U|+32S/t^2+\tfrac18 F(t/2)
$$

gives $F(t)\le(16/7)|U|+64S/t^2$ by geometric summation.
Approach $t$ from below to include equality. This form allows
[incomplete transports](lem-rooted-bands.md) on a few indices.
