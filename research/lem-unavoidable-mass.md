---
id: L-UNAVOIDABLE-MASS
status: proved
statement: "In a strongly connected complete DFA with x≥0 of mass n, ‖xw‖∞≤M for |w|≤H, 4n≤H≤n², T=⌊H/(2n)⌋, D=H−T(n−1), one mass-n y≥0 has ‖ys‖∞≤M and ys(P)≥T/(2n) for every |s|≤D and every P hit by every image through H."
requires: [L-SUFFIX-DOMINATION]
---

# Avoidance and merging at the same time scale

[Route](main-selectors.md) · Uses [L-SUFFIX-DOMINATION](lem-suffix-domination.md)

<a id="global-fibre-protection"></a>

A single use of [(Q1)](lem-suffix-domination.md) puts positive mass simultaneously on
**every** set hit by all short words. We apply this to the two
thresholds in [Szykuła, Sections 2.2 and 2.3](https://arxiv.org/abs/2608.24245).
For a word $v$ and $p\in Qv$, the state $p$ has to stay separate
from every other member of $Qv$ if its input fibre is hard to avoid.
The case of an empty word concerns a specified state and all other
states.

**Lemma XLVI.** Suppose a strongly connected complete automaton
has a row $x\ge0$ of mass $n$ satisfying
$$
          \|xM_w\|_\infty\le M \qquad(|w|\le H),\quad
                       4n\le H\le n^2 .
$$
Set $T=\lfloor H/(2n)\rfloor$, $D=H-T(n-1)$ and
$G=\lfloor 2nM/T\rfloor$. Let $\mathcal P$ be the family of all
$P\subseteq Q$ with $Qw\cap P\ne\varnothing$ for $|w|\le H$.
There is one nonnegative row $y$ of mass $n$ such that
$$
 \|y M_s\|_\infty\le M,\qquad
             yM_s b_P\ge T/(2n)
                    \qquad(P\in\mathcal P,\ |s|\le D).              \tag{AA11}
$$
Consequently a fibre of any word of length at most $D$
contains at most $G$ pairwise disjoint sets of the form
$s^{-1}P$ with $P\in\mathcal P$, $|s|\le D$.

*Proof.* In [(Q1)](lem-suffix-domination.md) take the rows $x$ and $\mathbf1$, both of mass
$n$, and let $y=\mathbb E xM_u$. The word lengths in $us$ and
in the corresponding suffix followed by $s$ are at most $H$.
The former gives the upper bound. Each suffix followed by $s$
sends at least one point into $P$, so [(Q1)](lem-suffix-domination.md) gives the lower bound.
Sum it on disjoint sets and apply the upper bound at the common
output. $\square$
