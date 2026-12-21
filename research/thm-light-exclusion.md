---
id: T-LIGHT-EXCLUSION
status: proved
statement: "Under (L1)–(L2) cubic delay is impossible if the heavy count rows are independent on tests through n^(3/2), or if every gcd of a heavy cycle length with the light length is bounded."
requires: [L-LIGHT-READING, L-INCIDENCE]
---

# Two ways to exclude the light cycle

[Route](main-cancellation.md) · Uses [L-LIGHT-READING](lem-light-reading.md), [L-INCIDENCE](lem-incidence.md)

<a id="global-light-cancellation"></a>

**Theorem XXV.** Under the hypotheses of [Lemma XXIV](lem-light-reading.md) each of the
following conditions gives a contradiction to positive cubic delay.

1. The $b$ count rows $A_i(w)$ on words $|w|\le n$ are linearly
   independent over the reals.
2. All $\gcd(h_i,l)$ are bounded.

In the first condition one may use all words of length at most
$n^{3/2}$ for the independence test. The second allows arbitrary
dependencies of count rows.

*Proof of the first assertion.* Start with the lifted tests
$(u_w,1)$ for $|w|\le n^{3/2}$. At each stage we have a linear
operator on lifts and its outputs $(z_w,t_w)$. To eliminate cycle
$H_i$ choose one output $(z_*,t_*)$ for which
$m_i=\sum_{x\in H_i}z_*(x)\ne0$. Use the operation
$$
 \begin{aligned}
      z'&=\sum_{q\in H_i} z_*(q) M_{g^{h_i-q}}z
                   -\sum_{q\in H_i}z(q) M_{g^{h_i-q}}z_*,\\
      t'&=m_i t-t_*\sum_{q\in H_i} z(q).
 \end{aligned}                                                       \tag{L7}
$$
Use cyclic coordinates on $H_i$ and the representatives of
[(K7)](thm-two-directed-cycles.md). Commutativity of convolution on that cycle kills it
pointwise. Previously killed cycles stay zero. For each remaining
cycle $H_j$ its count row becomes $m_i$ times the old row minus
the old count of $z_*$ there times the pivot row. The remaining
rows therefore stay independent. This gives a pivot at every step.

The number of operations is fixed. If all current outputs use
integer combinations of coefficient norm at most $B$ and length
at most $t$, the next bounds are $2KB^2$ and $t+n|g|$.
Indeed the absolute sum on a heavy cycle is at most $KB$.
The final expression thus has bounded coefficient norm and uses
words of length below $n^{7/4}$. Its column vanishes on $H$,
and its scalar has the form
$$
                      t_w'=m_1\cdots m_b+\lambda u_w
$$
with a single row $\lambda$. Write its column as $T u_w$.
Apply $ya$ to the column, using the word from [(L3)](lem-light-reading.md). By [(L1)](lem-light-reading.md)
and [(L3)](lem-light-reading.md),
$$
                  d\,(T u_w)|_L-c\,t_w'=o(1).
$$
The expression on the left ranges in a fixed finite set. Hence
it vanishes for every $|w|\le n$ for large $n$. This gives a
row on the cyclic points assigning the same nonzero value
$c\,m_1\cdots m_b$ to all those tests, a contradiction. $\square$

*Proof of the second assertion.* For each $|w|\le n$ put
$D_w(j)=d\,(u_{g^j w}|_L)$. This is $l$-periodic and finite
valued. By [(L1)](lem-light-reading.md) and [(L3)](lem-light-reading.md), for $0\le j\le 2n$ it agrees up
to uniform $o(1)$ with $c$ minus a sum of $h_i$-periodic
functions, using the contributions from $(ya)|_{H_i}$.
With $T$ the forward shift,
$$
                  \prod_i (T^{h_i}-1) D_w=0                         \tag{L8}
$$
exactly for large $n$. Indeed the left hand side lies in a
fixed finite set and is $o(1)$ on a full period, since
$\sum_i h_i+l\le n$. Diagonalizing the shift on the cyclic group
of order $l$ shows that every frequency present has order
dividing some $\gcd(h_i,l)$. The period of $D_w$ therefore
divides the bounded number $\operatorname{lcm}_i\gcd(h_i,l)$.

Average the approximate identity using the independent powers
of $g$ uniform modulo every cycle length. The mean of $D_w$
lies in a fixed finite set by the bounded period. Each heavy
contribution is the count $A_i(w)$ times the average density
of $ya$ on $H_i$. Pass to limits of these bounded densities
and replace them with their limits. The resulting equality
is exact by finiteness. The mean of $D_w$ equals
$d(L) B(w)/l$, where $d(L)$ is the sum of $d$. We have thus
obtained a single row constant on each cycle with value $c$
on every test through length $n$, again impossible. $\square$

**Finite control.** [Coverage and reproduced counts](calc-count-transport.md) · [check_count_transport.py](../scripts/direct_attack/check_count_transport.py)
