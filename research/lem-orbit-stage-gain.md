---
id: L-ORBIT-STAGE-GAIN
status: proved
statement: "In a synchronizing n-state DFA, n≥8, take P of size m, O of size r, stages w₁,…,wₖ through T, J and W of L-ORBIT-STAGES and a common denominator D of its normalized stationary row. Suppose each pair of real rows of norms ≤5n admits simultaneous approximation of multiplication by J to Euclidean error (nD)⁻¹⁵ by a convex combination of permutation words through L′. If S⊂P has 1≤t=|S|<m and rt/m≤1/16 where rt denotes r times t, then some word through O(log(nD) (n+k(T+L′))) has more than t points of P in the preimage of S."
requires: [D-ACTIONS, L-ORBIT-STAGES, L-ORBIT-GAIN, L-ORBIT-AMPLIFICATION]
---

# One passage through the stages for each doubling

[Map](main-deletion.md) · Uses [D-ACTIONS](def-actions.md),
[L-ORBIT-STAGES](lem-orbit-stages.md),
[L-ORBIT-GAIN](lem-orbit-gain.md)
and [the surplus argument of L-ORBIT-AMPLIFICATION](lem-orbit-amplification.md)

Put $\eta=(nD)^{-6}$, $\tau=\eta^2$ and
$\sigma=(nD)^{-15}$. The error satisfies
$k\sqrt n\,\sigma\le\tau$ since $k\le n$.
Approximate $W$ on any two nonnegative rows of mass at most $5n$
by replacing each $J$ successively on the two current rows.
Each step costs at most $\sqrt n\,\sigma$ in $\ell^1$, and all
following stochastic multiplications contract this norm. Thus
a combination of words through $k(T+L')$ approximates $W$ to
$\ell^1$ error $\tau$ on the two inputs.

## Starting surplus

The gain lemma applies with this bound for $W$ and length $L'$
for $J$. Take its word $a$, $V=(1-\delta)W+\delta M_f$ and
stationary row $\pi$ for $VJ$ normalized to one on $P$. We have
$|a|\le2n+k(T+L')+L'$, $|f|\le n-1$,
$\delta\le1/(128nD)$ and $\|\pi\|_1\le5n$. The set $Y=a^{-1}S$
has surplus
$$
 e=\pi\mathbf1_Y-t\ge\eta .
$$

## Keeping both tests in a single passage

At any such target $Y$ stop if a word through $C=n+k(T+L')$
has more than $t$ points of $P$ in its preimage. Otherwise
$$
 [P] M_h\mathbf1_Y\le t\qquad(|h|\le C).                  \tag{1}
$$
We realize $VJ=(1-\delta)W+\delta M_fJ$ by short combinations
for two purposes.

* In the $W$ term use the first row to track $\pi$, with a
  replacement $R_i$ for each $J$ on the current row. In the
  $M_fJ$ term choose a separate replacement after $f$ on
  $\pi M_f$. The resulting stochastic matrix $Z$ is a convex
  combination of words through $C$ and
  $\|\pi Z-\pi\|_1\le\tau$. The mean surplus at the preimages
  of $Y$ is therefore at least $e/2$.
* In the $W$ term also track the remainder of $[O]$ which has
  yet to enter $P$ at a stage end. Immediately after $w_i$,
  split off its part $v$ in $P$. Use $v$ as the second row for
  $R_i$. The outside support of the remainder after $R_i$ is
  contained in $R_i^{\rm out}$, the union of outside orbits
  in the construction of the stages lemma. Indeed that lemma
  allows arbitrary intervening permutation words. In particular
  no remainder survives the last stage.

The split rows have total mass $r$. Each $vR_i$ followed by the
remaining product contributes at most
$\|v\|_1t/m+\sqrt n\,\sigma$ on $Y$, by (1) on each suffix
and $vJ=(\|v\|_1/m)[P]$. Charge the other term $\delta M_fJ$
in full, using its actual short replacement. We get
$$
 [O]Z\mathbf1_Y
 \le r\cdot t/m+k\sqrt n\,\sigma+\delta r\le1/4 .
$$

Only terms with an outside point in the preimage can have
positive surplus under (1), since $\pi$ equals one on $P$.
Their total weight is at most $1/4$. Some term therefore gives
surplus at least $2e$. Prepend it and repeat. The surplus is
bounded by $5n$, so at most $O(\log(nD))$ doublings are possible.
Counting also $a$ proves the claim. This uses just one passage
per doubling because the stage construction excludes paths
staying outside throughout the whole passage.
