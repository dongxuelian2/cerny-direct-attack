---
id: T-POSITIVE-ITERATION
status: proved
statement: "In the near-cubic setting of Theorem XXXVIII no nonempty (R19) subfamily has a long-count span through n with a basis of signed integral combinations of tests through n^(2−ζ), ζ>0 fixed, with zero residual counts and coefficient ℓ¹ norm n^o(1)."
requires: [T-LARGE-ATOMS, L-SUFFIX-DOMINATION]
---

# Improving the discrepancy by averaging after truncation

[Route](main-phases.md) · Uses [T-LARGE-ATOMS](thm-large-atoms.md), [L-SUFFIX-DOMINATION](lem-suffix-domination.md)

<a id="global-positive-iteration"></a>

The next argument can be used with residual mass greater than
$\sqrt n$. The integral quantity in the proof is the value
before a random suffix is averaged. Truncation makes the error
exactly zero whenever this integer vanishes. The expected
error then decreases by the probability of a nonzero reading.

Use [Theorem XXXVIII](thm-long-periods.md) and the split $H,L$ in [Theorem XXXIX](thm-large-atoms.md).
Choose any nonempty subfamily of the targets from [(R19)](thm-small-gcd-power.md). For
a test $u=u_{w,F}$ in this subfamily write
$$
         h(u)=(\mathbf1_{X_i}u)_{i\in I},\qquad
         l(u)=(\mathbf1_{X_j}u)_{j\in J}.
$$
Let $W$ be the span of the $h(u)$ for these targets through
length $n$. It also contains the $h(u)$ for arbitrary lengths
by stabilization of the full inverse columns for each target.

**Theorem XL.** The following reference condition is impossible.
There is a basis of $W$ of the form
$$
     h_r=\sum_u d_{ru} h(u),\qquad
          \sum_u d_{ru} l(u)=0,\qquad
          \sum_u |d_{ru}|\le n^{o(1)},\quad d_{ru}\in\mathbb Z ,      \tag{R34}
$$
using tests with $|w|\le n^{2-\zeta}$ for some fixed $\zeta>0$.
The coefficients may have either sign and combine different
targets. In particular, if the long-cycle counts have rank one,
a single test meeting $H$ and missing $L$ suffices for a
contradiction. In this statement the long cycles mean those
indexed by $I$.

## Keeping the zero readings fixed

*Proof.* Let $\alpha_L$ be as in [Theorem XXXIX](thm-large-atoms.md).
Take $\alpha_L<t<1$ with $1+t>2-\zeta$ and set
$N=\lceil n^{1+t}\rceil$. We use fixed multiples of $N$ as
windows and spend a fixed multiple at each step. Write
$\tau_r=\sum_u d_{ru}$. By [(R19)](thm-small-gcd-power.md),
$$
              (\rho_i/m)_{i\in I}\cdot h_r
                       =\tau_r+O(n^{-1+t+o(1)}).
$$
Here $\rho_i$ is the density of $y$ on $X_i$. There is an
exact nonnegative rational solution to the equations with
right sides $\tau_r$, with numerators and common denominator
at most $n^{o(1)}$. To see this, reduce the nonnegative
combination on the left to one on independent columns of the
matrix with rows $h_r^{\mathsf T}$, by subtracting dependencies
until one coefficient vanishes at each step. The right side
lies in their span by integral minors, since the entries are
$n^{o(1)}$ by [(Q3)](thm-cycle-densities.md) and the error is polynomially small.
The exact coefficients differ from those in the reduced
combination by at most $n^{-1+t+o(1)}$, again by minors.
Cramer's rule gives the size bound, so a strictly negative
coefficient is impossible.

Clear denominators. This gives $M\ge1$ and $a_i\ge0$, all
subpower integers, with $\sum_i a_i h_{r,i}=M\tau_r$.
Put $A=\sum_{i\in I}a_i\mathbf1_{X_i}$ and define
$$
                d(u)=M-Au,\qquad z=(M/m)y|_L .
$$
The functionals $A$ and $(M/m)y|_H$ differ by at most
$n^{-1+t+o(1)}$ on every test in the window. Indeed the
coordinates of $h(u)$ in the basis (R34) are at most
$n^{o(1)}$ by [(Q3)](thm-cycle-densities.md) and integral minors. Thus $d(u)$ is
a nonnegative integer and initially
$$
       d(u)=zu+O(n^{-\delta+o(1)}),\qquad
       z\ge0,\quad |z|\le n^{\alpha_L+o(1)},\quad
       \operatorname{supp}(z)\subseteq L,                           \tag{R35}
$$
with $\delta=1-t$. In subsequent rounds $A,M,d$ stay fixed
and $\delta$ increases.

## Bounding the number of entries read

Given (R35), first choose a single prefix $v_0$ preserving
$C$ by using [(R28)](thm-large-atoms.md) repeatedly on the part of $z$ which has
yet to enter $H$ at a step boundary. At each step the mass
of this part decreases by a factor at most
$n^{\alpha_L-t+o(1)}$. Record the row first arriving on
$H$ at this step, at the time of arrival. Carry the recorded
mass forward under every further word. After any fixed
number of steps greater than $(\alpha_L+\delta+1)/(t-\alpha_L)$
the part never recorded has mass at most $n^{-\delta-1}$
for large $n$. The cost is $O(N)$.

For a later test, including all the words after each recording,
the number of nonzero entries read from the recorded rows is
at most $n^{o(1)}$ by [(Q3)](thm-cycle-densities.md), since they start on $H$.
This counts the original entries even when many have since
coalesced. Delete from every record the entries at most
$2n^{-\delta+\epsilon_n}$, where $\epsilon_n=o(1)$ is chosen
so that $n^{-\delta+\epsilon_n}$ bounds the error in (R35).
Also delete the unrecorded part. Write $z_0$ for the resulting
row at the end of $v_0$, and $r=zM_{v_0}$ for the full row.
For every further word $v$ preserving $C$ and every test
$u$ within the combined budget we have
$$
 \left|d(M_{v_0v}u)-z_0M_v u\right|
       \le n^{-\delta+o(1)}
                        \mathbf1_{\{d(M_{v_0v}u)>0\}} .             \tag{R36}
$$
Indeed a zero reading excludes every retained entry by positivity.
The loss on the other tests is bounded by the number of entries
read times the cutoff, plus the unrecorded mass.

## Gaining a power at each round

Apply [(Q1)](lem-suffix-domination.md) with $T=\lfloor n^t\rfloor$ to $y$ and $r$,
appending the same independent $g^{n+j}$ to both laws with $j$
the sum of uniform residues for all the cycles. Write $v$ for
the resulting suffix. In case $r=0$ use just the averaging
power. By [(R19)](thm-small-gcd-power.md), uniformly over the remaining tests,
$$
                \mathbb E\,r M_v u\le n^{\alpha_L-t+o(1)} .
$$
Every positive $d(M_{v_0v}u)$ requires $rM_vu\ge1/2$ by (R35).
Average (R36) using this bound on the probability of a
positive integer. The nonnegative row
$$
         Y=\mathbb E\,(A M_{v_0}+z_0)M_v
$$
is constant on every cycle and satisfies
$$
                  |M-Yu|\le n^{-\delta+\alpha_L-t+o(1)} .           \tag{R37}
$$
It has $Y(L)\le n^{\alpha_L+o(1)}$ by [(R27)](thm-large-atoms.md) on the original
inputs of $A$, and the mass bound on $z_0$.

Evaluate (R37) on the combinations in (R34). The row $Y|_L$
contributes exactly zero by uniformity on each cycle. Thus
$Y|_H-A$ evaluated on the reference combinations is bounded
by $n^{-\delta+\alpha_L-t+o(1)}$. Use their subpower basis
coordinates once more. We obtain (R35) with $z'=Y|_L$ and
new exponent $\delta+t-\alpha_L$. In particular the residual
remains nonnegative, a condition used in (R36).

Choose in advance a fixed number of rounds making the final
exponent greater than $k+2$. At each round the number of steps
defining $v_0$ is bounded in terms of this final exponent and
$t-\alpha_L$. Thus a sufficiently large fixed initial multiple
of $N$ permits all rounds with the reference tests still
available at the end. On words through length $n$ for any one
target the count rows have integer entries at most $n$.
In a minor testing an increase of rank on adjoining the
constant row $M$, subtract the linear combination given by
$A+z'$ in the final (R35). The resulting determinant has
magnitude at most $O_k(n^k)n^{-k-2+o(1)}$. Integrality gives
exact consistency and the [incidence lemma](lem-incidence.md) gives the
contradiction. $\square$

## Motivation for the averaging step

* [Theorem XXXVIII](thm-long-periods.md#global-sparse-references) reverses
  [(Q1)](lem-suffix-domination.md) on the union of many targets. It gives separate reference
  columns for each long cycle and puts the errors that have a
  small sum over phases into the next residual row. This removes
  the gcd condition between the long cycles and the rest.
* [Theorem XXXIX](thm-large-atoms.md#global-sparse-large-atoms) treats
  two proportional long-cycle counts using the full period.
  Positivity and the integer reading [(R30)](thm-large-atoms.md) bound the number of
  large atoms by the residual mass up to subpower factors.
  Keep track of when each part of the mass first entered the
  long cycles. Later tests still read few entries from each
  group of arrivals. This gives the constraint [(R26)](thm-large-atoms.md) in the
  four-cycle case.
* [Theorem XL](#global-positive-iteration) discards
  small entries so that tests with zero integer reading are
  exact. A random suffix makes the chance of a positive reading
  small, multiplying the error by that probability. The reference
  condition (R34) restores a nonnegative residual after averaging.
  The next proof uses a new exact fit each round. Its hypotheses
  cover all fixed cycle counts.
