---
id: T-TRANSITIVE-RETURNS
status: proved
statement: "In a synchronizing n-state DFA take a word w of length L and rank m≥2. Suppose words of length ≤b, b≥1, act as transitive permutations either on I=Qw or on the kernel classes of w. Let h be the directed diameter in those permutations and a=n−1+L. Then rt=O(ma+m²(b√h (a+bh)² log m)^(1/3)). In particular for bounded b and L=O(n) this is O(n^(17/6)(log n)^(1/3))."
requires: [D-DELETION-KERNELS, T-KERNEL-RETURNS, L-PERMUTATION-RATE, L-PERMUTATION-EXTENSION]
---

# A transitive permutation action on either side of a word

[Map](main-deletion.md) · Uses [D-DELETION-KERNELS](def-deletion-kernels.md),
[T-KERNEL-RETURNS](thm-kernel-returns.md),
[L-PERMUTATION-RATE](lem-permutation-rate.md) and
[L-PERMUTATION-EXTENSION](lem-permutation-extension.md)

Write $I=Qw$ and index the kernel classes by their outputs in $I$.
Choose **one** of the two actions in the statement for all the
short permutation generators. The words inducing them may be singular
on $Q$. On the image side they permute $I$. On the kernel side
a word $g$ acts by a permutation $\sigma_g$ on $I$ satisfying

$$
 (xg)w=(xw)\sigma_g\qquad(x\in Q).
$$

The other letters are unrestricted. Even $w$ itself may fail to
permute $I$. The rank can be any fraction of $n$.

## A weighted automaton on the labels

Use the selected permutations with cost $b$ each. Also use the
maps on $I$

$$
 R_v:i\longmapsto (iv)w,\qquad |v|\le n-1 ,
$$

with cost $a=n-1+L$ each. Overpaying for short representatives is
allowed. The return theorem gives synchronization, since $n-m+1\le
n-1$. A reset of this weighted automaton lifts at its cost plus $L$.

* For the action on $I$, prepend $w$ and realize $R_v$ by $vw$.
* For the action on kernel classes, realize $R_v$ by $wv$ before
  projecting to the labels. Indeed $(xwv)w=((xw)v)w$. All points
  in one current class go to a single next class. Append $w$ at
  the end to collapse the final class.

Only one copy of $w$ is paid outside the weighted word. Let $D$
be the largest shortest merger cost in this automaton and define
$\mu$ by these costs, with zero diagonal. Successively merging pairs
gives the first bound

$$
 \operatorname{rt}\le L+(m-1)D.                          \tag{1}
$$

## Why the distances have enough levels

A shortest weighted merger of cost $D$ visits pair costs decreasing
from $D$ to $0$ in steps of at most $\max(a,b)$, by optimality of
every suffix. Choose levels greedily in increasing order from
zero, taking the first available at least $8bh$ above the previous
choice. Their number $K$ satisfies

$$
 D\le K(8bh+\max(a,b)).
$$

Each selected permutation decreases $\mu$ by at most $b$. Thus the
integer array $\lfloor\mu/b\rfloor$ satisfies the unit inequality
of the permutation rate lemma and the chosen values have gaps
at least $8h$ there. With $q=\lceil8712m/K\rceil$ this gives
displacement per permutation generator of at least
$1/(64m q^2\sqrt h)$ on centered unit rows. Here
$q=O(m(a+bh)/D)$, since $K\le m$ by the row comparison in the
rate lemma.

The levels belong to the weighted action. A shortest merger in
the original automaton could spend most of its time outside the
image or use pairs unrelated to the kernel classes.

## Only one expensive letter in each extension

Let $\varnothing\ne S\subsetneq I$. There is a $v$ of length
at most $n-1$ such that $|R_v^{-1}S|\ne |S|$. To see this, test

$$
 \mathbf1_I M_v\big(M_w\mathbf1_S-(|S|/m)\mathbf1\big)
$$

on the original state set. A full reset gives a nonzero value.
The columns in this test for all $v$ are spanned by those through
length $n-1$, since successive spans grow until invariant.

On $I$ put $z=\mathbf1_I M_{R_v}-\mathbf1_I$. This is a centered
integer row of norm at most $m$ with $z\mathbf1_S\ne0$. By the
[integer sign argument](lem-permutation-extension.md#a-small-norm-suffices)
the rate gives an actual permutation word $g$ of at most
$O(m q^2\sqrt h\log m)$ generators with $zM_g\mathbf1_S>0$.
Consequently $R_vg$ strictly extends $S$. The charged cost is at
most $a+O(bm q^2\sqrt h\log m)$.

Iterating from a singleton and lifting gives

$$
 \operatorname{rt}\le L+ma+
 O\!\left(\frac{b m^4\sqrt h\,(a+bh)^2\log m}{D^2}\right).
$$

Bound the positive part of $\operatorname{rt}-L-ma$ using this
inequality and two copies of (1). Taking a cube root gives

$$
 \operatorname{rt}=
 O\!\left(ma+m^2\big(b\sqrt h\,(a+bh)^2\log m\big)^{1/3}\right).
$$

The constant is absolute. In particular $h\le m-1$ and $m\le n$.
For bounded $b$ even $L=o(n^{5/4}/\sqrt{\log n})$ suffices for
subcubic reset. When $L=O(n)$ it suffices that
$b=o(n^{1/6}/(\log n)^{1/3})$.

The [rooted applications](cor-rooted-returns.md) give two ways
to obtain the permutations. On the whole state set the
[direct argument](thm-transitive-subcubic.md) has a better dependence
on small diameter, since its distances have unit gaps.
For larger diameters [the local comparison](thm-local-returns.md)
replaces the second term by
$O(m^2 b^{1/4}(a+bm)^{3/4}(\log m)^{5/4})$.
