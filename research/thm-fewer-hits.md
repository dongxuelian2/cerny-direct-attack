---
id: T-FEWER-HITS
status: proved
statement: "For a strongly connected synchronizing DFA with X=Qa, |X|≥2, ∅≠F⊊Q, k=|X∩F|≥1, b=10⌈log₂(n+1)⌉, if random |s|≤ℓ maps X into X and E|X∩(swa)⁻¹F|≤k+1/16 through |w|≤n+bℓ, some |v|≤2|a|+n+bℓ gives Qv⊆X and |Qv∩F|<k."
requires: [T-COMMON-PREFIX, P-INVERSE-MASS]
---

# Reducing the number of occupied outputs

[Route](main-selectors.md) · Uses [T-COMMON-PREFIX](thm-common-prefix.md), [P-INVERSE-MASS](prop-inverse-mass.md)

<a id="global-losing-one-output"></a>

The following form has no hypothesis on the number of
representatives except for an upper bound on a mean. An
avoidance need only lose one of the current outputs.

**Theorem LVIII.** Let $X=Qa$, $|X|\ge2$, and $\varnothing\ne F\subsetneq Q$
on a strongly connected synchronizing automaton. Put
$k=|X\cap F|\ge1$, and suppose $s$ is a random word of length
at most $l$ mapping $X$ into $X$. Set
$b=10\lceil\log_2(n+1)\rceil$. Suppose
$$
       \mathbb E |X\cap(sw a)^{-1}F|\le k+1/16
                                  \qquad (|w|\le n+bl).             \tag{AD9}
$$
There exists a word $v$ of length at most $2|a|+n+bl$ with
$Qv\subseteq X$ and $|Qv\cap F|<k$.

*Proof.* Suppose every $Qawa$ for $|w|\le n+bl$ contains $X\cap F$.
For each $q\in X\cap F$ put $P_q=a^{-1}\{q\}$. These sets
are disjoint and each is proper. Every test
$X\cap t^{-1}P_q$ through length $n+bl$ is nonempty. For
$|w|\le n+(b-1)l$, subtracting the other $k-1$ lower bounds
from (AD9) gives
$$
           \mathbb E |X\cap(sw)^{-1}P_q|\le 1+1/16 .                \tag{AD10}
$$
Use the [incidence lemma](lem-incidence.md) for $P_q$ and the nonemptiness
version after [(AD5)](thm-common-prefix.md). Every step takes $r$ to at most
$17r/32+1$. After $b-1$ steps this is strictly below three,
since $(17/32)^{b-1}(n+1)+32/15<3$ for $n\ge2$.
This already contradicts the lower bound of three terms
for distinct nonempty columns. This proves the claim with $v=awa$. $\square$

In particular let $M$ bound $xM_t b_F$ for a nonnegative
row of mass $n$ through
$n+bl+2|a|$, with $l=|a|+T\Delta$. A sufficient condition for (AD9) is
$$
               \frac{|X|M}{n(1-(1-1/n)^T)}\le k+1/16               \tag{AD11}
$$
by [(AD6)](thm-common-prefix.md) applied to $wa$. Under [Proposition I](prop-inverse-mass.md) with
$\Delta=o(n/\log(2n))$, the family retained in [(AD2)](thm-integer-capacity.md) on
the shorter scale of [Corollary LVII](cor-two-hits.md) satisfies (AD11) with
$T=\lceil Cn\rceil$ and a fixed $C$ depending only on $K$.
Indeed $M=x(F)+o(1)$ there and $|X|x(F)/n=k+o(1)$.
Thus one can lower the number of hits in
$O_K((|a|+n\Delta)\log(2n))$ letters. For $k=2$ this is a
selector by [Proposition I](prop-inverse-mass.md). The ratio in (AD11) must be
checked afresh for any further decrease.
