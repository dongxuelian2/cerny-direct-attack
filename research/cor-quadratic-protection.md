---
id: R-QUADRATIC-PROTECTION
status: proved
statement: "On a subsequence of every strongly connected synchronizing sequence with rt≥δn³ (fixed δ>0), some |v|=o(n²), p∈Qv and fixed σ>0 satisfy p∈Qwv and pw∉(Qv∖{p})w for every |w|≤σn²."
requires: [T-PROTECTED-OUTPUT, L-QUANTITATIVE-FIBRE, P-COLUMN-ELIMINATION]
---

# A protected output without a linear selector assumption

[Route](main-selectors.md) · Uses [T-PROTECTED-OUTPUT](thm-protected-output.md), [L-QUANTITATIVE-FIBRE](lem-quantitative-fibre.md), [P-COLUMN-ELIMINATION](prop-column-elimination.md)

<a id="global-unavoidable-fibre"></a>

**Corollary XLVIII.** On every strongly connected sequence with
$\operatorname{rt}\ge\delta n^3$ there are words $v$ of length
$o(n^2)$, points $p\in Qv$ and a constant $\sigma>0$ such that,
for $P=v^{-1}\{p\}$,
$$
 \begin{aligned}
      Qwv&\ni p &&(|w|\le \sigma n^2),\\
      pw&\notin (Qv\setminus\{p\})w &&(|w|\le \sigma n^2).
 \end{aligned}                                                       \tag{AA13}
$$
One may pass to a subsequence in this assertion. More precisely,
on a subsequence take the smallest fixed cardinality $j$ for which
some $j$-set requires $\Omega(n^2)$ letters to avoid. One can
choose $v$ to hit any prescribed point $p$ of such a set and miss
all its other points. If $j=1$ take $v$ empty.

*Proof.* Estimate [(K1)](lem-quantitative-fibre.md), followed by routing any point into its
target in at most $n-1$ further letters, gives the hypothesis
of [Lemma XLVI](lem-unavoidable-mass.md) with $M=O_\delta(1)$ and $H$ a sufficiently small
fixed multiple of $n^2$. The same estimate gives an unavoidable
set of bounded size throughout a quadratic window. For this
last observation the target mass is at least $1-o(1)$ by
routing a largest atom into it, and we decrease the window so
that the discrepancy is below $1/4$.

For each size from one to this fixed bound pass to limits of the
maximum avoidance time divided by $n^2$, truncated at one.
Let $j$ be the first size with positive limit. Choose a witnessing
set $F$ and take a word $v$ avoiding $F\setminus\{p\}$ in $o(n^2)$
letters. Then $Qv\cap F=\{p\}$ and $v^{-1}F=P$. Any word
avoiding $P$ followed by $v$ avoids $F$. Thus by decreasing $H$
by a fixed factor if necessary, $P\in\mathcal P$. In [(AA12)](thm-protected-output.md),
$G$ is bounded, $D=\Omega(n^2)$ and $|v|=o(n^2)$, giving
(AA13). The estimate is uniform over the choices of $p$ and
over witnesses with a common positive lower bound for the
normalized avoidance time. $\square$

A consequence of (AA13) is that the distinct inverse sets
$w^{-1}P$ through $\sigma n^2/2$ form an antichain. In fact for
any $y\in Q$ choose $t$ of length at most $n-1$ with $pt=y$.
For every such $w$ with $yw\in P$ we have
$$
                           (vtw)^{-1}P=P.                            \tag{AA14}
$$
Otherwise $twv$ would merge $p$ with a second point of $Qv$.
A strict inclusion between two inverse sets is impossible by
routing $p$ to a point of the difference and using the first
part of (AA13) on the smaller set. In particular each $y\in P$
admits a selector $vt$ for $P$ of length at most $|v|+n-1$.
In [(I4)](prop-column-elimination.md) this gives a lower bound of order $n^2/(|v|+n)$ on
the number of columns of an inconsistent relation on an image
of length $o(n^2)$ through tests of length $n$. For $|v|=O(n)$
it gives the full linear bound and hence [(I5)](thm-single-jump.md).
