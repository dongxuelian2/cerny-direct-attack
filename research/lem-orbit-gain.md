---
id: L-ORBIT-GAIN
status: proved
statement: "In a synchronizing n-state DFA, n≥8, take P,O,J,W,π₀ of L-ORBIT-WEIGHTS and a common denominator D of π₀. Put τ=(nD)⁻¹². Suppose each pair of rows of Euclidean norm ≤5n admits simultaneous approximation of multiplication by J to Euclidean error τ by a convex combination of permutation words through L, and each pair of nonnegative rows of mass ≤5n admits simultaneous approximation of multiplication by W to ℓ¹ error τ by a convex combination of words through T. For S⊂P with 1≤t=|S|<m there are V=(1−δ)W+δM_f with |f|≤n−1 and 0≤δ≤1/(128nD), its normalized stationary row π for VJ and a word a through 2n+T+L with πM_a 1_S≥t+(nD)⁻⁶."
requires: [D-ACTIONS, L-ORBIT-WEIGHTS, L-PERMUTATION-EXTENSION]
---

# A strict gain after a small change of the averaging matrix

[Map](main-deletion.md) · Uses [D-ACTIONS](def-actions.md),
[L-ORBIT-WEIGHTS](lem-orbit-weights.md) and
[the sign test of L-PERMUTATION-EXTENSION](lem-permutation-extension.md)

Write $\eta=(nD)^{-6}$, so $\tau=\eta^2$. An approximation
on a row, tested against an indicator column, costs at most
$\sqrt n\,\tau$ in absolute error. The unperturbed row $\pi_0$
has mass at most $3n$ and entries with common denominator $D$.
Every row $\pi_\delta$ furnished by the weights lemma has
$\pi_\delta\mathbf1_S=t$. For such a row $\rho$ write
$d(\rho)=\rho\mathbf1_O$. For any word $f$,
$$
 \rho M_f J\mathbf1_S
    =t+\big(d(\rho)-d(\rho M_f)\big)t/m ,                 \tag{1}
$$
by conservation of mass and averaging on $P$.

## A short test

There is a full-alphabet word $f$ through length $n-1$ with
$\pi_0 M_f\mathbf1_S\ne t$. Use the column
$\mathbf1_S-(t/\|\pi_0\|_1)\mathbf1$. A reset sends it to a
nonzero constant because $0<t<m\le\|\pi_0\|_1$. The translates
through length $n-1$ span all translates by successive spans.
Set
$$
 \Delta=d(\pi_0 M_f)-d(\pi_0).
$$
A nonzero $\Delta$ has magnitude at least $1/D$.

If $\Delta<0$, equation (1) for $\pi_0$ gives a surplus of
at least $1/(mD)$. Approximate $J$ on $\pi_0 M_f$ and take an
actual term, giving surplus at least $\eta$. Use $\delta=0$.

## Zero change of outside mass

If $\Delta=0$, again take $\delta=0$. On $P$ the row
$z=(\pi_0 M_f)|_P-[P]|_P$ is centered with norm at most $4n$.
Extend it by zero. We have $z\mathbf1_S\ne0$. Choose a basis
of the permutation translates of $\mathbf1_S$ given by words
$b_i$ through length $n-1$, by the span argument.

For each permutation word $g$, at least one
$zM_g M_{b_i}\mathbf1_S$ is nonzero since the inverse translate
lies in the span. Every such value is an integer multiple of
$1/D$. If all values for $|g|\le L$ were nonpositive, their sum
over the basis would be at most $-1/D$ for each $g$. Averaging
on $z$ gives absolute value at most $n^{3/2}\tau<1/D$ since
$zJ=0$. Thus some $fgb_i$ gives surplus at least $1/D$. This
word costs at most $2n-2+L$.

## An increase of outside mass

If $\Delta>0$, put $\delta=1/(128nD)$ and $\pi=\pi_\delta$.
The change in $\Delta$ on replacing $\pi_0$ by $\pi$ is at
most $2\|\pi-\pi_0\|_1\le48n\delta<1/(2D)$. Thus
$$
 \pi M_f J\mathbf1_S\le t-1/(2mD).
$$
Since $\pi VJ=\pi$ and $V=(1-\delta)W+\delta M_f$, this forces
$$
 \pi WJ\mathbf1_S\ge t+\delta/(2mD).
$$
Approximate $W$ on $\pi$ by a combination $\widetilde W$ through
$T$. Approximate $J$ on $\pi\widetilde W$, of norm at most $5n$.
The first error costs at most $\tau$ after applying $J$ by
$\ell^1$ contraction. One term through $T+L$ therefore has
surplus at least $\delta/(2mD)-(1+\sqrt n)\tau\ge\eta$, since
$m\le n$ and $n\ge8$. This step needs no denominator estimate
for the perturbed stationary row. In particular the perturbing
word may send every point of $O$ back into $O$.

The [conversion to ordinary cardinality](lem-orbit-amplification.md)
uses the same $V$ and $\pi$ throughout a sequence of enlargements
of the surplus.
