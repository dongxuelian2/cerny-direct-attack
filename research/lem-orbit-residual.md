---
id: L-ORBIT-RESIDUAL
status: proved
statement: "Let P be a permutation orbit of size m≥2 on n≥8 states, O=Q∖P of size r≥1. Every point of O reaches P. Suppose nonnegative rows on P of mass ≤2 can be averaged on P to Euclidean error n⁻⁵ by convex combinations of permutation words through L. Put T=⌈4r ln n⌉(L+r). If every fibre through T contains ≤H points of P, H≥1, and 16H²r³<m², there are two words through T each sending at most 4Hr²/m points of O outside P, with disjoint sets of such points."
requires: [D-ACTIONS, L-PERMUTATION-ENTRY]
---

# Two words with disjoint sets of missed entries

[Map](main-deletion.md) · Uses [D-ACTIONS](def-actions.md)
and [the first-entry calculation of L-PERMUTATION-ENTRY](lem-permutation-entry.md)

Put $j=\lceil4r\ln n\rceil$ and $T=j(L+r)$. Use $[U]$ for
the indicator row of a subset. All permutation words preserve
both $P$ and $O$.

## A weighted first-entry estimate

For every nonnegative row $u$ on $O$ of mass at most two there
is a word $w$ through $T$ with
$$
 u M_w\mathbf1_O\le 4Hr/m .                            \tag{1}
$$

For clarity, use the first-entry calculation with the following
normalization. For $x\in O$ take $f_x$ of length at most $r$
sending $x$ to $P$, by a shortest path. Start with the row $u$
as remainder. At each of the $j$ steps choose $x$ carrying at
least a $1/r$ fraction of the remaining mass. Apply $f_x$.
Set aside the portion $v$ of the remainder newly on $P$.
Apply a convex combination $R$ of permutation words through $L$
averaging $v$ within the stated tolerance. The still unassigned
part stays on $O$. Apply both operations to **all** rows already
set aside as well. Stop early at zero remainder.

The final remainder has mass at most $2\exp(-j/r)\le2n^{-4}$.
Each portion $vR$ has a suffix which is a convex combination
of words $h$ through $T$. Each such $h$ takes at most $rH$
points of $P$ into $O$ by the fibre hypothesis. The final
mass on $O$ from this portion is at most
$\|v\|_1 rH/m+n^{-9/2}$ by approximation on $P$.
Thus the mass of the whole product on $O$ is at most
$$
 2Hr/m+2n^{-4}+j n^{-9/2}\le 4Hr/m .
$$
Here $j\le5n^2$, $n\ge8$ and $Hr/m\ge1/n$. Taking a single
term proves (1).

## The second input row

Apply (1) to $[O]/r$ and call the word $w_0$. Let
$R_i=\{x\in O:xw_i\in O\}$. We have $|R_0|\le4Hr^2/m$.
If $R_0$ is empty take $w_1=w_0$. Otherwise apply (1) to
$$
 [O]/r+[R_0]/|R_0|
$$
to obtain $w_1$. The first summand gives the same bound on
$|R_1|$. The second gives
$$
 |R_0\cap R_1|\le |R_0|\cdot4Hr/m\le16H^2r^3/m^2<1.
$$
The intersection is empty. Each point of $O$ enters $P$
under at least one of the two words. We have no need for a word
sending all of $O$ into $P$ at the same time. The sum of the two
residual counts controls a [stationary denominator](lem-orbit-weights.md).
