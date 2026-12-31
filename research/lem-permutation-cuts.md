---
id: L-PERMUTATION-CUTS
status: proved
statement: "Let permutation letters act transitively on n≥2 points partitioned into k cells. Suppose for each integer m≥1 there is a list of m cell-preserving permutation words of length ≤b(m−1), b≥1, taking each point to each specified point of its cell of size s at most ⌈m/s⌉ times. For any union S of cells, a word of length at most b n (log n)² exp(O(k log(k+1))) sends at least min(|S|,n−|S|)/64 points across the cut in each direction. The implicit constants are absolute."
requires: [D-ACTIONS, L-PERMUTATION-DISPLACEMENT]
---

# Increasing the number of crossings of a cut

[Map](main-deletion.md) · Uses [D-ACTIONS](def-actions.md)
and the norm identity of
[L-PERMUTATION-DISPLACEMENT](lem-permutation-displacement.md)

A word preserving the cells sends each cell onto itself. Write
$s_i$ for the cell sizes and $R_m$ for the arithmetic mean of
the $m$ permutation matrices in the hypothesis. On any cell of
size $s_i=m$, this operator averages exactly. On a larger cell
each entry is at most $1/m$. The word cost of an operator is an
upper bound on the lengths of the words in its convex combination.
Costs add under multiplication.

For a union $S$ of cells put $s(S)=\min(|S|,n-|S|)$ and let
$f_L(S)$ be the largest value of $|Sw\setminus S|$ over permutation
words of length at most $L$. This is also the count in the other
direction for the same word. Maintain the assertion

$$
 f_L(S)\ge \min(h,s(S)/64)\qquad\text{for every such }S.       \tag{1}
$$

Here $h$ may be real. Initially $h=L=1$ works, since some letter
leaves each nontrivial cut by transitivity. The strategy is to
use one word twice with an intervening rearrangement. When too
many cells have sizes close to $h$, use a separate norm argument
which needs (1) for **all** cuts.

## Two copies of one word

Put $J=1+\lceil\log_{3/2} n\rceil$ and
$\alpha(h)=\sum_i\min(s_i/h,4h/s_i)$. When $\alpha(h)\le1/4$, set

$$
 h'=(2-\alpha(h)-1/(4J))h,\qquad L'=2L+32bhJ.
$$

We prove (1) for these new parameters. We need only consider
$s(S)>64h$, since otherwise the previous conclusion suffices.
Take a word $w$ of length at most $L$ with $q\ge h$ crossings.
If $q\ge2h$ we are done. Let $A\subset S$ be the points sent out
and $B\subset Q\setminus S$ the points sent in. For any intervening
cell-preserving permutation $u$, the crossing count for $wuw$ is

$$
 2q-|Awu\cap B|-|Bwu\cap A|.                              \tag{2}
$$

Indeed, after $wu$ the points occupied outside are $Awu$ and the
unoccupied points inside are $Bwu$. The last $w$ brings back the
first intersection and misses the second one in its departures.

Average the two losses in (2) over the list for
$m=\lceil32hJ\rceil$. On a cell of size $s_i$ just one intersection
can contribute. The mean for source and target portions of sizes
$x_i,y_i$ is at most $x_i y_i(1/s_i+1/m)$ by the list hypothesis.
Here $x_i y_i/s_i\le\min(s_i,4h^2/s_i)$ and
$\sum_i x_i y_i\le2q^2<8h^2$. Thus the mean loss is at most
$h\alpha(h)+h/(4J)$. Some actual word attains at least $h'$
crossings, at the indicated cost.

## Crossing at the intermediate cell sizes

For every $h$ satisfying (1), the following more expensive step works.

$$
 h'=2h,\qquad L'=128(k+1)^2\big(L+16b(k+1)h\big).            \tag{3}
$$

Again assume $s(S)>64h$. Suppose every word through length $L'$
has fewer than $\min(2h,s(S)/64)$ crossings. For every row $v$
in the convex hull of the translates of $\mathbf1_S$ through that
length, its deficit on $S$ and its mass off $S$ are both less than
$2h$. Hence $|S|-\|v\|^2<4h$.

Start at $\mathbf1_S$. In each step first multiply the current row
by $R_m$ with $m=\lceil16h\rceil$, and by one $R_{s_i}$ for each
cell of size less than $m$. Their total cost is at most $16b(k+1)h$.
The squared norm cannot increase. The resulting row $v$ is constant
on every smaller cell. On each larger cell, including size $m$, it
lies above $7/8$ inside $S$ or below $1/8$ outside $S$, coordinate
by coordinate. This follows from the entry bound $1/m$ for the
first operator, the deficit and mass bounds, and preservation of
constant rows and intervals on every cell by the other operators.

In $[1/4,3/4]$ there is an open interval of length at least
$1/(2(k+1))$ containing no entry of $v$, by the at most $k$ values
from smaller cells. Take the cut $S'$ on the high side of this
interval. It is a union of cells. Fewer than $8h$ points of $S$
are on the low side, by the deficit bound, and fewer than $8h$
points outside $S$ are on the high side. Thus $s(S')>56h$.
By (1) a word $g$ through length $L$ has at least $h/2$ crossings
of this cut in one direction. The replacement $v\mapsto(v+vM_g)/2$
reduces squared norm by at least

$$
 \tfrac14\|v-vM_g\|^2\ge \frac{h}{32(k+1)^2}.
$$

Repeat for $128(k+1)^2$ steps. All rows remain in the stated hull
since the total cost is at most $L'$. The loss is at least $4h$,
a contradiction. This proves (3). The auxiliary cut can depend on
the current row.

## Total cost

Use the first step whenever $\alpha(h)\le1/4$ and (3) otherwise.
The factor of growth of $h$ lies in $[3/2,2]$. Stop at the first
$h\ge n$. This takes at most $J$ steps and leaves $h\le2n$.
Over all starting scales the sum of $\alpha(h)$ is at most $12k$.
Indeed for each cell, up to $h=s_i/2$ the summands $4h/s_i$
have geometric sum at most six. Beyond it the terms $s_i/h$
also sum to at most six. Hence there are at most $48k$ steps of (3).

For $R=L/h$, an ordinary step gives, with $\delta=\alpha(h)+1/(4J)$,

$$
 R'\le e^\delta R+32bJ,
$$

since $2/(2-\delta)\le e^\delta$ for $0\le\delta\le1/2$.
Step (3) gives $R'=64(k+1)^2 R+1024b(k+1)^3$. Therefore the final
ratio is at most

$$
 e^{12k+1}[64(k+1)^2]^{48k}
 \left(1+32bJ^2+49152bk(k+1)^3\right).
$$

Multiplying by $h\le2n$ proves the bound. The
[reset application](thm-permutation-cuts.md) needs this estimate
on all cuts of the cells, with a separate word allowed for each.
