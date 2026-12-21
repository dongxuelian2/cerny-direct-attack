---
id: T-COMMON-PREFIX
status: proved
statement: "In a strongly connected synchronizing DFA let U_t=X∩t⁻¹F on X=Qa form a nonempty-set antichain through n+bℓ, ∅≠F⊊Q. For a random |s|≤ℓ preserving X by inclusion, if E|U_{sw}|≤1+θ for |w|≤n+(b−1)ℓ, b≥1 integral, 0<θ<1, then 3≤θ^b(|X|+1)."
requires: [L-INCIDENCE, L-SUFFIX-DOMINATION]
---

# Shortening an exact relation by a common random prefix

[Route](main-selectors.md) · Uses [L-INCIDENCE](lem-incidence.md), [L-SUFFIX-DOMINATION](lem-suffix-domination.md)

<a id="global-circuit-contraction"></a>

There is a way to use [(Q1)](lem-suffix-domination.md) directly on a certificate. The law
needs to give a small **mean** number of hits on each column.
An entire relation then shortens in one step. Its coefficients
belong to an arbitrary field, independently of the real numbers
used to select the prefix.

**Theorem LVI.** Let $F$ be a nonempty proper target on a
strongly connected synchronizing automaton, $X=Qa$, $b\ge1$
an integer, and $0<\theta<1$. Suppose $s$ is a random word
of length at most $l$ satisfying $Xs\subseteq X$ for every
realization. Put $U_t=X\cap t^{-1}F$. Suppose all $U_t$
through $n+bl$ are nonempty and the distinct sets form an
antichain. Each of the following conditions implies
$$
                       3\le\theta^b (|X|+1).                        \tag{AD5}
$$

* For every $|w|\le n+(b-1)l$, $\mathbb E|U_{sw}|\le1+\theta$.
* There is an $E\subseteq X$ with $|U_t\setminus E|\le1$
  for $|t|\le n+bl$ and $\mathbb E|E\cap U_{sw}|\le\theta$
  for $|w|\le n+(b-1)l$.

*Proof.* Work over any field. Take an initial certificate through
length $n$ by the [incidence lemma](lem-incidence.md). For a current certificate of
$r$ terms, use one common $s$ on all terms. The relation pulls
back on $X$ by $q\mapsto qs$, preserving the sum of the
coefficients. Repeated columns are allowed in this calculation.

In both cases the probability that a given column has at least
two points after pullback is at most $\theta$. The first case
uses nonemptiness, the second uses the necessary hit on $E$.
Select $s$ so at most $\theta r$ terms have this property.
Every singleton drops out when repetitions are combined, since
its point belongs to no other distinct column by the antichain.
The new certificate therefore has at most $\theta r$ terms.
After $b$ steps at most $\theta^b(|X|+1)$ remain. Two distinct
nonempty indicator columns are independent. This proves (AD5).
$\square$

There is also a version using just nonemptiness, for the first
condition. Every point in the pulled back relation occurs at
least twice, by its coordinate equation. Choose a realization
with total incidence at most $(1+\theta)r$. Then the union has
size at most $(1+\theta)r/2$. A smallest certificate among
these columns has at most $(1+\theta)r/2+1$ terms by the rank
argument of the [incidence lemma](lem-incidence.md). This recurrence gives a
bounded certificate after $O_\theta(\log(2n))$ steps. An
independent lower bound tending to infinity, such as [(I3)](prop-inverse-mass.md)
with a subquadratic budget, suffices in that case.

## Two ways to choose the common prefix

Suppose $x\ge0$ has mass $n$ with $x M_w b_F\le M$ through $H$.
Put $l=|a|+T\Delta$ and require $n+bl+|a|\le H$.
Use [(Q1)](lem-suffix-domination.md) for $x$ and $\mathbf1_X$, allowing arbitrary positive
integers $T$ as in [(AD1)](lem-stable-coupling.md). Append $a$ to the two words.
For the suffix $s$ with this ending,
$$
     \mathbb E|U_{sw}|
            \le\frac{|X| M}{n(1-(1-1/n)^T)}
                                   \qquad (|w|\le n+(b-1)l).       \tag{AD6}
$$
In the second case use $\mathbf1_E$ in place of $\mathbf1_X$
to obtain the same estimate with $|E|$ in the numerator,
for the expected count on $E$. The case $E=\varnothing$
would give all singletons immediately.

In particular in [Proposition I](prop-inverse-mass.md) fix $F$ and any $X=Qa$.
Let $G\subseteq X$ meet every $w^{-1}F$ through
$\tau n^2/2$ in at most one point. There are constants $c_0,c_1>0$ depending only on the
constants in that proposition such that
$$
      |X|-|G|\ge c_1 n
             \qquad\text{or}\qquad
      |a|+\Delta\,(|X|-|G|)\ge c_0 n^2/\log(2n).                    \tag{AD7}
$$
Indeed take $b=\lceil\log_2(n+1)\rceil+1$, $\theta=1/2$,
$E=X\setminus G$ and $T=\lceil 4(K+1)|E|\rceil$.
For $T\le n$ the second version of (AD6) is at most $1/2$,
using $M=K+1$. For $T\le n$, if the length in the second alternative is
smaller, the required budgets and antichain follow from
[Proposition I](prop-inverse-mass.md) by taking $c_0$ sufficiently small, contradicting
(AD5). The first alternative covers $T>n$. This proves (AD7).

## Shortening a relation

[Theorem LVI](#global-circuit-contraction) pulls a
whole certificate back by a single random prefix sending its
ground set into itself. If each resulting inverse is nonempty
and has mean size at most $1+\theta<2$, only a fraction
$\theta$ of the terms need have size above one. Under the
antichain hypothesis all singleton coefficients cancel.
Without the antichain, the total number of incidences divided
by two bounds the size of the union. Taking a new minimal
relation adds at most one to that bound. The latter argument
works down to a contradiction for mean at most $1+1/16$.
The law is common to all columns. The chosen realization can
depend on the entire current relation.

If $k$ outputs all have to survive, simultaneous lower
bounds of one for the other $k-1$ bring a total mean
$k+1/16$ into the last case for any specified output.
[Theorem LVIII](thm-fewer-hits.md#global-losing-one-output) thus
removes at least one output. In particular when
$\Delta=n^{o(1)}$, a count of two at an early cut would give
a short selector and violate [(AC2)](thm-forward-erasure.md) as above. This proves
$R(1+)\ge3\alpha$. More generally [(AE12)](cor-width-one.md) limits constant
intervals to length one. To compare $p$ with a terminal
power $q$, the uniform design estimate needs $p<q-1$,
while the summed discrepancy estimate needs only $p<q$.

**Finite control.** [Coverage and reproduced counts](calc-count-transport.md) · [check_count_transport.py](../scripts/direct_attack/check_count_transport.py)
