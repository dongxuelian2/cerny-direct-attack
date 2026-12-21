---
id: T-THREE-RESIDUES
status: proved
statement: "Let a strongly connected synchronizing n-state DFA have p∈Qv separated on Qv through B. Take ∅≠P⊊Q with |Pt|≤3. Suppose a real row y reads an integer k≠0 within ε on every inverse of P through H. Let E⊆Q and suppose the sum of distances of the y entries outside E to integers in each tested inverse is ≤η. Put h=1+|E|, m=⌈log₂(h+1)⌉, L=20h(m+1)²(2n+|v|). Then L≤H, L+|t|≤B and 100(m+1)(ε+η)<1 cannot all hold."
requires: [L-SEPARATE-SIGNATURE, T-SINGLETON-PARTNERS, T-ONE-REMAINING-OUTPUT, L-INCIDENCE]
---

# Three outputs at nearly linear cost in the number of exceptions

[Route](main-pair-orbits.md) · Uses [L-SEPARATE-SIGNATURE](lem-separate-signature.md), [T-SINGLETON-PARTNERS](thm-singleton-partners.md), [T-ONE-REMAINING-OUTPUT](thm-one-remaining-output.md) and [L-INCIDENCE](lem-incidence.md)

The word $t$ costs only one occurrence in the separation
budget. The protected point may be unrelated to $P$.
The approximation error is not multiplied by the number
of exceptions.

## A large label

*Proof.* Suppose all three inequalities hold. Round the
entries outside $E$ to their nearest integers and keep
the entries on $E$. Write $z$ for the resulting row,
$\epsilon_0=\epsilon+\eta$ and $\ell=2n+|v|$.
Each required sum still lies within $\epsilon_0$ of $k$.

As in the preliminary routing of
[T-ONE-REMAINING-OUTPUT](thm-one-remaining-output.md),
send the positions from $E$ through $p$ at successive
cuts ending in $v$ with one word $s$ of length at most
$h\ell$. Write $S=Es$, counting coincident positions once.
The set $S$ is independent through $B-|s|$. Label each point
of $S$ by its entry in $zM_s$ modulo one, using the usual
distance on $\mathbb R/\mathbb Z$. All other entries of
$zM_s$ are integers.

Every test through $n$ reads at most three positions of
$S$ by independence after appending $t$. Some label has
distance greater than $20(m+1)\epsilon_0$ from zero.
Otherwise rounding every entry of $zM_s$ to a nearest
integer changes each such reading by at most
$60(m+1)\epsilon_0$. The integer readings are then exactly
$k$, contradicting [L-INCIDENCE](lem-incidence.md) on $Q$
after division by $k$. In particular $S$ is nonempty.

## One position and at most one partner

Use [L-SEPARATE-SIGNATURE](lem-separate-signature.md) with
$\delta=2\epsilon_0$ on $S$. We obtain a union $U$ of
at most $m+1$ images of $S$ by words $d_i$ of length
at most $L_0\le4h(m+1)^2\ell$. It is independent through
$B-|s|-L_0$. Write $\sigma(u)$ for the signature at $u$
and use the maximum distance in the product of circle
groups. At a point $x\in U$,
$$
    \operatorname{dist}(\sigma(x),\sigma(u))>2\epsilon_0
                              \quad(u\in U\setminus\{x\}).
$$
The first entry at $x$ is farther than $16(m'+1)\epsilon_0$
from zero, where $m'=\lceil\log_2(|S|+1)\rceil\le m$.
In particular its distance exceeds $2\epsilon_0$, also
when the tolerance vanishes.

Every test by $w$ with $|w|\le L-|s|-L_0$ satisfies
$$
     \operatorname{dist}\!\left(
        \sum_{u\in U\cap w^{-1}P}\sigma(u),0\right)\le\epsilon_0 .
                                                                    \tag{1}
$$
Indeed the $i$th coordinate is the reading of $z$ on the
test by $sd_iw$ modulo one. Each image is injective on
$S$, and each coordinate uses just one original test.

If no $y'\ne x$ in $U$ has
$\operatorname{dist}(\sigma(x)+\sigma(y'),0)\le\epsilon_0$,
take $a=x$ and $J=\varnothing$. Otherwise take such a
$y'$, put $a=y'$ and $J=\{x\}$. In the latter case the
first entry at $a$ is farther than $\epsilon_0$ from zero,
and any $u\ne a$ with
$\operatorname{dist}(\sigma(a)+\sigma(u),0)\le\epsilon_0$
must be $x$, by the triangle inequality and separation
of the signature at $x$. In both cases a test reading $a$
must read at least one other point of $U$. If just one,
that point belongs to $J$.

Fix $q\in P$. Besides $qt$ at most two outputs are available
on $Pt$. Apply [T-SINGLETON-PARTNERS](thm-singleton-partners.md)
with both companion sets equal to $U\setminus\{a\}$.
Its conclusion contradicts (1). If this companion set is
empty, route $a$ to $q$ directly. In either case the extra
cost is at most $\Delta+4(m+1)h\ell$, which together with
$|s|+L_0$ fits within $L$. The independence budget includes
the terminal $|t|$. This proves the theorem. $\square$

With bounded inverse counts on a support $X$, entries at
distance at most $\tau$ there can be left outside $E$ at
cost $\eta\le K\tau$ if at most $K$ points are read from
$X$. Taking $\tau$ of order $1/\log^2(2n)$ loses only
logarithmic factors in the length when the sum of distances
to integers is controlled. The [half-integral selection
bound](thm-two-remaining-outputs.md) addresses a different
situation where only a hit is compulsory.
