---
id: L-SEPARATE-SIGNATURE
status: proved
statement: "In a strongly connected synchronizing n-state DFA let p∈Qv be separated on Qv through B. Set l=2n+|v|, m=⌈log₂(h+1)⌉ for h≥1. Give h positions independent through H≤B labels in a metric space with a zero value, one label at distance >10(m+1)δ from zero for δ≥0. If 4h(m+1)²l≤H, at most m+1 images of this labelled set by words of length ≤L for some L≤4h(m+1)²l have union independent through H−L. At a position the vector of labels in the images, using zero for absence, is at sup distance >δ from every other such vector on the union and has first entry at distance >8(m+1)δ from zero."
requires: [L-SWITCH-INTERVAL, T-ONE-REMAINING-OUTPUT]
---

# Separating one list of labels with logarithmically many images

[Route](main-pair-orbits.md) · Uses [L-SWITCH-INTERVAL](lem-switch-interval.md) and [T-ONE-REMAINING-OUTPUT](thm-one-remaining-output.md)

Call the list of labels at a position its signature. Each
coordinate comes from an actual image, using the same word
on the entire original set. There is no linear structure
assumed on the labels.

## Adding one coordinate

Keep an independent union $U$ of the images constructed so
far. The first image is called the reference image. Start
with the empty word, and choose in it a centre $x$ whose
label is at distance greater than $10(m+1)\delta$ from zero.
Each change of centre below moves to another position of
the reference image at current signature distance at most
$\delta$. An extension moving all positions changes no
existing label, by independence. Thus throughout at most
$m$ changes, the first entry at the centre stays at
distance greater than $8(m+1)\delta$ from zero.

If some other signature lies within $\delta$ of the centre,
take the nonempty set of all such positions other than $x$.
All belong to the reference image by the first coordinate.
Use this set as the first set in
[L-SWITCH-INTERVAL](lem-switch-interval.md), at first state
$x$. As the extra set take all remaining positions of $U$
other than $x$ with signature distance at most
$4(m+1)\delta$ from the centre. Obtain two prefixes $s_1,s_0$
ending in $v$ at cost at most $|U|\ell$ with
$$
    xs_1=xs_0,\qquad ys_1=p
$$
for a neighbour $y$ within $\delta$ of $x$. On the other
branch the signature at $p$ differs from that at $x$ by
more than $4(m+1)\delta$ in at least one coordinate.
Indeed the first state does not go to $p$, all other close
positions are excluded, and if $p$ is absent use the zero
list.

Extend every current image by $s_1$. Add just the image
for **one** differing coordinate, extending its old word
by $s_0$ instead. In this new coordinate the two positions
$xs_1,ys_1$ have labels more than $4(m+1)\delta$ apart,
since the image of the centre agrees on the two branches.
The union may have cross coincidences later. Two readings
are already safe. The point $p$ is separated from every
other member of $Qv$, and the common first image is in
**both** $Us_1$ and $Us_0$. Hence no other member of the
added image can merge into this common first image during
the remaining budget, even if its current label there is
zero because the selected coordinate is absent.

Make the union independent by routing at most $h$ added
positions through $p$ at successive cuts ending in $v$,
at cost at most $h\ell$, as in
[T-ONE-REMAINING-OUTPUT](thm-one-remaining-output.md).
Earlier coincidences with the old union are allowed in
this procedure. Read the new coordinate after these
common routes. Its two specified values have persisted,
and the old coordinates on the reference image have
not changed.

## Counting candidates

Retain a set of candidate positions in the reference image,
initially the entire reference image. At step $i$ use the
two centres just obtained. For each, take the subset of
current candidates whose new entry is within $(m+1)\delta$
of that centre's new entry. These subsets are disjoint.
Choose the smaller one, retaining it and taking its centre.
Both centres are candidates before the choice. Indeed, on
each previously added coordinate for which a restriction
was made, the distance from the then chosen entry has
grown by at most $\delta$ per subsequent change, including
the prospective change to $y$. Thus both lie within every
previously imposed radius. The same reasoning applies to
any subsequent neighbour within $\delta$ in the first
$m$ steps.

The new candidate count is positive and at most half
the previous count. As $2^m>h$, the process must end
with no other signature within $\delta$ before completing
$m$ steps. At each step there are at most $(m+1)h$
old positions. The switch and common routes cost at most
$(m+2)h\ell$ in total, debiting the larger of the two
branch lengths. The stated bound leaves the required
independence and protection at every cut. This proves
the assertion. $\square$

Only the two centres need retain their new readings during
routing. Demanding exact preservation at every old position
would require an additional hypothesis. See
[three output positions](thm-three-residues.md) for an
application to the circle group.
