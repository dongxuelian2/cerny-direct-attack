---
id: L-PERMUTATION-ENTRY
status: proved
statement: "Let P be an orbit of the permutation letters of an n-state DFA, m=|P|≥2, O=Q∖P of size r≥1. Each point of O reaches P in ≤r letters. Suppose every indicator on P admits averaging on P to Euclidean error n⁻⁵ by a convex combination of permutation words through L. If every fibre through length r contains ≤H points of P and Hr³/m≤1/2, some w of length ≤r(L+r) sends O into P. Alternatively for j=⌈r ln(4r)⌉, if every fibre through length j(L+r) contains ≤H points of P and Hr²/m≤1/4, such a w has length ≤j(L+r). For the second assertion require averaging for every nonnegative row on P of mass ≤r."
requires: [D-ACTIONS]
---

# Two ways to send the exceptional states into a large orbit

[Map](main-deletion.md) · Uses [D-ACTIONS](def-actions.md)

A word $w$ is required to satisfy $Ow\subseteq P$. It may send
points of $P$ out. For a nonnegative row $u$ supported on $P$,
averaging means approximating $(\|u\|_1/m)[P]$ by $uR$, where
$R$ is a convex combination of the given permutation actions.
The operator may depend on $u$. The [orbit averages lemma](lem-permutation-averages.md)
supplies such operators. Fix one word $f_x$ through length $r$
taking each $x\in O$ into $P$.

## Avoid all the exits of the chosen paths

Let $B$ be the union of $P\cap f_x^{-1}O$ over $x\in O$. There
are $r$ paths and at most $r$ relevant fibres per path, hence
$|B|\le r^2H$ under the first hypothesis.

Start with $U=O$. While $U$ meets $O$, average the row $[U\cap P]$
and test on $B$. The resulting mean intersection is at most

$$
 |U\cap P|\,|B|/m+\sqrt n\,n^{-5}\le r^3H/m+n^{-9/2}<1 .
$$

Some actual permutation word $g$ through length $L$ sends $U\cap P$
off $B$. Choose $x\in Ug\cap O$, which is nonempty since $g$
preserves $P$ and $O$. Apply $f_x$. Every point of $Ug\cap P$ is
in $P$ at the end, and $x$ enters $P$. Replacing $U$ by $Ugf_x$
decreases $|U\cap O|$ by at least one. There are at most $r$ steps.

## Charge only the final loss after each first entry

Use the second hypothesis. Start with the row $[O]$ and form a
product of $j$ operators $M_{f_x}R$. Keep a decomposition of the
current row into a remainder on $O$ and terms already transferred
at earlier steps. Apply every operator to **all** terms.

For a nonzero remainder of mass $a$, take $x$ with at least $a/r$
at that coordinate. After applying $f_x$ to the remainder, split
off its part $v$ on $P$. Choose $R$ to average $v$. It preserves
the supports $P$ and $O$ setwise, so the mass still in the
remainder is at most $a(1-1/r)$. Stop early if it vanishes.
The final remainder has mass at most $r\exp(-j/r)\le1/4$.

Each term $vR$ has a suffix which is a convex combination of words
$h$ through length $j(L+r)$. There are at most $rH$ points of $P$
in $h^{-1}O$ for each such $h$. Thus its final mass on $O$ is at
most

$$
 \|v\|_1 rH/m + n^{-9/2}.
$$

The masses split off sum to at most $r$. Counting also the remainder,
the final mass on $O$ is at most
$1/4+r^2H/m+j n^{-9/2}<1$, since $j\le 2n^2$ for $n\ge3$.
The whole product is a convex combination of words of the claimed
cost. A single word contributes the integer $|O\cap w^{-1}O|$,
so some word sends every point of $O$ into $P$.

The second calculation permits departures from $P$ at intermediate
steps. Its stronger fibre hypothesis is used on every suffix after
a transfer. The [application](thm-permutation-orbit.md) compares
the two length budgets.
