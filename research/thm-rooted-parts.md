---
id: T-ROOTED-PARTS
status: proved
statement: "Let B be a rooted subalphabet of a synchronizing n-state DFA with complete multipartite G(B) on m≥2 parts. Let w be a B-word of rank m and Z the number of unordered pairs within a part or with merging length more than n below the maximum for their two parts (full alphabet). Then rt=O(n^(17/6)(log n)^(1/3)+n(|w|+Z)). In particular for r=n−m one has rt=O(n^(17/6)(log n)^(1/3)+rn²), so cubic delay forces r=Ω(n) on each such restriction."
requires: [D-DELETION-KERNELS, L-DELETION-GRAPHS, T-DELETION-FOREST, T-PAIR-RETURN-COVER, L-PERMUTATION-RATE, L-PERMUTATION-EXTENSION, L-ROOTED-EXTENSION]
---

# The linear rank gap for a rooted multipartite deletion

[Map](main-deletion.md) · Uses [D-DELETION-KERNELS](def-deletion-kernels.md),
[L-DELETION-GRAPHS](lem-deletion-graphs.md),
[T-DELETION-FOREST](thm-deletion-forest.md),
[T-PAIR-RETURN-COVER](thm-pair-return-cover.md),
[L-PERMUTATION-RATE](lem-permutation-rate.md),
[L-PERMUTATION-EXTENSION](lem-permutation-extension.md) and
[L-ROOTED-EXTENSION](lem-rooted-extension.md)

Take the parts $\mathcal P$ of $G(B)$. By the partition action,
every $B$-letter permutes the parts. Rootedness makes this action
transitive because every part can reach the part of a common target.
Let $h\le m-1$ be the directed diameter on parts. All pair lengths
$\mu$ in what follows use the full alphabet.

## The maximum on each pair of parts

For distinct $U,V\in\mathcal P$ put
$a(U,V)=\max_{x\in U,y\in V}\mu(x,y)$ and set $a(U,U)=0$.
Taking a maximizing pair and applying a letter $b\in B$ shows

$$
 a(Ub,Vb)\ge a(U,V)-1 .
$$

This array therefore meets the hypothesis of the permutation rate
lemma. Full-alphabet letters outside $B$ can split parts freely.

Write $D=\max\mu$, $d=D/n^2$. If $D\le 2Z$ the claim follows
from the direct pair bound. Otherwise follow a shortest merger
from a maximizing pair. At least $D/2$ of its distinct lengths
occur on pairs outside the exceptional set counted by $Z$. Greedily
select at least $D/(20n)$ of those lengths with successive gaps at
least $10n$. Replacing each by the corresponding value of $a$ adds
between zero and $n$. The resulting levels have gaps at least $8h$.
The permutation rate lemma on $m$ parts gives a rate
$\lambda\ge c d^2/n^{3/2}$ for an absolute $c>0$.

## One return per extension

Write $I=Qw$. The word $w$ is constant on each part, and sends the
parts bijectively to the points of $I$. The set $I$ meets each
part once. For a nonempty proper $S\subset I$, write $\mathcal T$
for the parts sent by $w$ into $S$. As in the nonzero change
argument of the rooted extension lemma, take a word $f$ of length
at most $n-1$ such that $|I\cap(fw)^{-1}S|\ne |S|$. This step
only uses synchronization and the given $w$.

For $U\in\mathcal P$ let $z(U)=|\{x\in I:xf\in U\}|-1$.
It is a centered integer row of norm at most $m$, and
$z\mathbf1_{\mathcal T}\ne0$. Apply the
[sign extraction argument](lem-permutation-extension.md#a-small-norm-suffices)
on the permutation action on parts with $L=h$ and the rate
$\lambda$. That part of the proof requires only the centered row,
the nonzero evaluation and the displacement inequality. We obtain
a $B$-word $g$ of length $O(n^{3/2}\log(n)/d^2)$ with
$zM_g\mathbf1_{\mathcal T}>0$ in this action. Then
$|I\cap(fgw)^{-1}S|>|S|$.

Starting with a singleton and adjoining at most $m-1$ such
extensions, then prepending $w$, gives

$$
 \operatorname{rt}\le n|w|+O(n^{5/2}\log(n)/d^2).
$$

The competing bound is $dn^3$. If the reset threshold exceeds
$2n|w|$, absorb the additive term and multiply by two copies of
the competing bound. Taking the cube root proves the first estimate.

## Many singleton parts

At most $2r$ states lie in nonsingleton parts. Every pair of
singleton parts realizes its maximum, so $Z\le2rn$. If $2r<n$
there is a singleton part. Every minimum image contains all singleton
parts. By the rooted extension lemma some $w$ has length at most
$2r^2$. This proves the second estimate. For $2r\ge n$ the
elementary pair bound suffices.

In particular at positive cubic delay, every rooted complete
multipartite deletion must have a **linear** deficit in its number
of parts. If the minimum rank is achieved within $o(n^2)$ letters,
there must also be quadratically many exceptional pairs in the
first test. The [moving-clique proof](thm-rooted-subcubic.md)
handles multiple kernel partitions with a logarithmic loss.

Independently of $Z$, [short returns](cor-rooted-returns.md)
give a subcubic bound whenever $|w|=o(n^{5/4}/\sqrt{\log n})$.
They use merging distances in a weighted automaton on the parts.
When every part has at most two points the
[pairwise choice argument](thm-rooted-double.md) removes the
length condition entirely.
