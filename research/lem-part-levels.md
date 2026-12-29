---
id: L-PART-LEVELS
status: proved
statement: "In a synchronizing n-state DFA let B permute m≥2 parts transitively. Let a B-closed set K reachable under B from every state omit s states, and some B-word through g≥1 collapse a whole nonempty fibre of K. On the parts take a symmetric array H with H(ib,jb)≥H(i,j)−1 for b∈B. If all but Z unordered state pairs have full merging distance within a≥m of some entry of H, then rt=O(m(s²+n+mg log m+Z)+m² min(a^(2/3)(log m)³,a^(3/4)(log m)^(5/4)))."
requires: [D-DELETION-KERNELS, L-LOCAL-RATE, L-PERMUTATION-SWEEP, L-PERMUTATION-EXTENSION]
---

# Distance levels and visits to one collapsing fibre

[Map](main-deletion.md) · Uses [D-DELETION-KERNELS](def-deletion-kernels.md),
[L-LOCAL-RATE](lem-local-rate.md),
[L-PERMUTATION-SWEEP](lem-permutation-sweep.md)
and [L-PERMUTATION-EXTENSION](lem-permutation-extension.md)

Here we require **every state to reach $K$ under $B$**.
This holds automatically when $B$ is rooted and $K$ is nonempty
and closed. The condition is used in the first routing below.
Write $\pi$ for the label map and $D$ for the largest full
merging distance.

## Two ways to collapse all fibres

Send all states into $K$ at cost at most $s(s+1)/2$. With $j$
distinct exterior states in the current image, the shortest path
from any of them into $K$ costs at most $s-j+1$. Its interior
avoids all $j$ states, and closure prevents any escape.
Every fibre meets $K$ by transitivity. Once inside, route
one label at a time to the given collapse, at cost at most
$m-1+g$ per label. All letters of $B$ permute the labels, so
an original part already sent to a singleton stays collapsed.
Merge the remaining $m$ points by at most $m-1$ full pair
mergers. With $E=m(s^2+n+mg\log m)$ this gives
$$
 \operatorname{rt}=O(E+mD).                              \tag{1}
$$

If $D\le2Z$ we are done. Otherwise a shortest merger of length
$D$ visits distinct pairs realizing the integers $1,\ldots,D$.
More than $D/2$ of these integers lie within $a$ of entries of
$H$. Select such integers greedily from below, leaving gaps of
at least $2a+64m$. The corresponding entries are at least $64m$
apart, and their number $k$ is at least $cD/a$ for an absolute
$c>0$, since $a\ge m$. Put
$$
 p=m/k=O(ma/D),\quad J=1+\lfloor\log_2 m\rfloor,\quad
 F=\min(p^2J^8,p^3J^4+p^2J^6) .
$$
By the local rate lemma, for every real row on the labels some
$B$-word through $m$ has squared displacement per letter at
least an absolute constant times the squared range divided by $F$.

Use the sweep lemma with cost $g$ at the specified fibre.
Including the initial routing, a $B$-word $w$ mapping every
part to one point exists with
$$
 |w|=O(s^2+m+m(g+F)\log m).
$$
This second construction will be used once per strict extension.

## Extension on the labels

Let $I=Qw$, a transversal. For a proper nonempty set $S$ of
labels take the column $\mathbf1_{\pi^{-1}S}-(|S|/m)\mathbf1$.
A full reset sends it to a nonzero constant. Its translates
through length $n-1$ span all translates by stabilization of
successive spans. Thus some full word $f$ through $n-1$
has nonzero evaluation against the indicator row of $I$.
Equivalently the centered integer row
$$
 z(i)=|\{x\in I:\pi(xf)=i\}|-1
$$
satisfies $z\mathbf1_S\ne0$. It has norm at most $m$.
For centered rows the rate above is at least $c'/(mF)$ times
the squared norm, since the squared range is at least the
squared norm divided by $m$. The
[integer sign argument](lem-permutation-extension.md#a-small-norm-suffices)
now supplies a $B$-word $v$ through $O(mF\log m)$ with
$zM_v\mathbf1_S>0$ on labels.

Consequently the preimage of $\pi^{-1}S$ under $wfv$ is a
union of more than $|S|$ whole parts, since $w$ maps the parts
bijectively onto $I$. Starting with one part, use at most $m-1$
extensions and append $w$ for its collapse. This gives
$$
 \operatorname{rt}=O(E+m^2FJ).                            \tag{2}
$$

## Combining the estimates

The positive excess over a sufficiently large absolute multiple
of $E$ is bounded by $O(mD)$ and by $O(m^4a^2J^9/D^2)$ using
$F\le p^2J^8$. Two copies of the first bound and one of the
second give $O(m^2 a^{2/3}J^3)$ on taking a cube root.
Using the other bound for $F$, the same excess is at most
$$
 O\left(\frac{m^5a^3J^5}{D^3}+\frac{m^4a^2J^7}{D^2}\right).
$$
Use three copies of the first bound with the first term if
that term dominates, or two copies with the second term otherwise.
Taking the respective roots gives
$O(m^2(a^{3/4}J^{5/4}+a^{2/3}J^{7/3}))$.
The second summand is absorbed since $(J^{13}/a)^{1/12}$ is
bounded for $a\ge m$. Together with $D\le2Z$ in the earlier
case this proves the claim.

The [comparison of fibres](lem-fibre-gaps.md) gives one way
to count $Z$ without any bound on the length of a word
collapsing all the fibres simultaneously.
