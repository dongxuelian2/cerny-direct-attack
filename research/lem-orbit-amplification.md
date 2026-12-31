---
id: L-ORBIT-AMPLIFICATION
status: proved
statement: "Under the hypotheses of L-ORBIT-GAIN, if r=|O| and r·t/m≤1/16 for t=|S|, some word w of length O(log(nD) log(n) (n+T+L)) satisfies |P∩w⁻¹S|>t. No single word sending all of O into P is required."
requires: [D-ACTIONS, L-ORBIT-WEIGHTS, L-ORBIT-GAIN]
---

# Enlarging the surplus until the orbit itself gains a point

[Map](main-deletion.md) · Uses [D-ACTIONS](def-actions.md),
[L-ORBIT-WEIGHTS](lem-orbit-weights.md) and
[L-ORBIT-GAIN](lem-orbit-gain.md)

Take $V,\pi,a$ from the gain lemma. Throughout this proof
$r\cdot t$ denotes a product. With $\eta=(nD)^{-6}$ and
$\tau=\eta^2$, start with $Y=a^{-1}S$ of surplus
$$
 e=\pi\mathbf1_Y-t\ge\eta .
$$
We can stop whenever $|P\cap Y|>t$. Put $k=\lceil16\ln n\rceil$
and $C=k(n+T+L)$. At each step either some word through $C$
gives more than $t$ points of $P$ in the preimage of $Y$, or
one such word gives a new surplus at least $2e$.

## A product with two tests

Suppose for this step that
$$
 [P]M_h\mathbf1_Y\le t\qquad(|h|\le C),                    \tag{1}
$$
where $[U]$ is the indicator row of $U$. Form $k$ successive
factors $\widetilde V_i R_i$. Replace $W$ inside $V$ by an
approximation through $T$ on $\pi$ and the current remainder
defined below. This costs at most $\tau$ in $\ell^1$ on each
row, with zero error for an explicit average of two words.
Choose $R_i$ to approximate $J$ on two rows.
Each factor is a convex combination of actual words through
$n+T+L$. Denote the product by $Z$.

The first row for $R_i$ is $\pi\widetilde V_i$, of norm at most $5n$.
Since $\pi VJ=\pi$,
$$
 \|\pi\widetilde V_i R_i-\pi\|_1\le(1+\sqrt n)\tau .
$$
Right multiplication by a stochastic matrix contracts the
$\ell^1$ norm of signed rows. Telescoping yields
$\|\pi Z-\pi\|_1\le k(1+\sqrt n)\tau\le\eta/2$.
Thus the mean surplus of the preimages of $Y$ over the actual
terms is at least $e/2$.

The second test starts with the row $[O]$, initially all
remainder. In each factor apply $\widetilde V_i$ and split off the part
$v$ of the current remainder that has just entered $P$.
Use this $v$, of norm at most $r$, as the second row for $R_i$.
The remainder stays on $O$ under $R_i$. Since each outside
row of $V$ sends at least a quarter into $P$, one step leaves
at most three quarters of the previous remainder mass plus
$\tau$. Its final mass is at most $r(3/4)^k+4\tau\le n^{-3}+4\tau$.

Each $v R_i$ is acted on by the entire subsequent product.
Every term of that suffix is a word through $C$, so (1) gives
a contribution on $Y$ at most
$$
 \|v\|_1 t/m +\sqrt n\,\tau .
$$
This uses $vJ=(\|v\|_1/m)[P]$ and an indicator test for each
suffix separately. In particular a point may leave $P$ again.
The split masses sum to at most $r$, whence
$$
 [O]Z\mathbf1_Y\le n^{-3}+4\tau+r\cdot t/m+k\sqrt n\,\tau\le1/4 .
$$

## Choosing a single word

The last mean bounds the total coefficient of terms $h$ with
$O\cap h^{-1}Y\ne\varnothing$, by integrality. Under (1) every
term of positive surplus must be among those terms, since
$\pi$ equals one on $P$. The mean surplus is at least $e/2$,
so some individual term has surplus at least $2e$. Prepend it
and replace $Y$ by the corresponding preimage.

More than $\log_2(5n/\eta)$ doublings are impossible because
the whole row has mass at most $5n$. Thus a strict gain in
ordinary cardinality occurs within $O(\log(nD))$ steps. Counting
also the initial $a$ proves the length bound. This proof uses
(1) only for a single block at the current target. No uniform
claim on all the intermediate preimages of a fixed initial
subset is needed.
