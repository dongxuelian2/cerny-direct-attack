---
id: L-LIGHT-READING
status: proved
statement: "Under cubic delay, a bounded-length word with fixed cycle count, finitely many linear heavy cycles of positive limiting density and one light cycle L of density tending to zero as in (L1)–(L2), some |a|=O(n^(3/2)log(2n)) preserves C and a row d approximates (ya)|_L to o(1) on all tests through n^(7/4), with d-readings in one fixed finite set."
requires: [P-INVERSE-MASS, T-TWO-DIRECTED-CYCLES]
---

# Making the contribution of a light cycle exact

[Route](main-cancellation.md) · Uses [P-INVERSE-MASS](prop-inverse-mass.md), [T-TWO-DIRECTED-CYCLES](thm-two-directed-cycles.md)

<a id="global-light-reading"></a>

There is a second way to pass from a real estimate to an exact
identity. It allows a reference test to contain many light points.
The main operation replaces a row on the light cycle by one whose
values on **all** short tests belong to a single fixed finite set.

Use a strongly connected sequence and the row and target from
[Proposition I](prop-inverse-mass.md), assuming a positive lower bound for the reset ratio
$\operatorname{rt}/n^3$. Take a word $g$ of bounded length with a
fixed number of cycles. Apply $g^n$ and the averaging powers in
[Theorem XXIII](thm-two-directed-cycles.md). Keep the resulting row $y$ of mass $n$. Write $C$
for the cyclic points, $u_w$ for the restriction of the column
$b_{w^{-1}F}$ to $C$, and $c_n=x(F)$. For any fixed short budget
$o(n^2)$, uniformly over its words,
$$
                yu_w=c_n+o(1),\qquad c_n\to c>0 .                   \tag{L1}
$$
We pass to subsequences for all stated limits. Through length
$O(n)$ the error is $O(n^{-1/2})$. The densities of $y$ are
bounded by routing each atom into $F$ as in [(K3)](thm-two-directed-cycles.md).

For this section suppose that the cycles are
$H_1,\ldots,H_b,L$, with $b$ fixed, each $h_i=|H_i|=\Omega(n)$,
and $l=|L|$. Put $H=\bigcup_i H_i$. Suppose also that
$$
 y=\sum_i r_i\mathbf1_{H_i}+\beta\mathbf1_L,\qquad
          r_i\to r_i^*>0,\qquad \beta\to0.                           \tag{L2}
$$
Every short test has at most $K$ points on $H$ for some fixed $K$.
For a short word $s$ preserving $C$, $ysu_w$ abbreviates
$yM_su_w$ on $C$. The same estimates hold for this expression
with the combined length.

**Lemma XXIV.** Under (L1)–(L2) there is a short word $a$
preserving $C$ and a row $d$ on $L$ such that
$$
    \big((ya)|_L-d\big)(u_w|_L)=o(1),\qquad
         d\,(u_w|_L)\in\Lambda                                        \tag{L3}
$$
uniformly for $|w|\le n^{7/4}$, where $\Lambda$ is a fixed
finite subset of the reals. One may take
$|a|=O(n^{3/2}\log(2n))$. The row $d$ can depend on $n$.

## The two scales on the exceptional cycle

*Proof.* Put $A_i(w)=|H_i\cap w^{-1}F|$ and
$B(w)=|L\cap w^{-1}F|$. The matrix with rows $A_i$ through
length $n$ gains one in rank on adjoining the row of ones,
by the [incidence lemma](lem-incidence.md). Thus there is an integral combination
of at most $b+1$ of these columns killing all $A_i$ and
having nonzero coefficient sum. Its coefficients are bounded
since the entries are bounded integers, using maximal minors.
Pairing with $y$ in (L1) gives
$$
       \beta>0,\qquad \beta B(w_*)\ge c_0>0
                    \quad\text{for some }|w_*|\le n .
$$
In the full matrix of differences of counts from the empty
word, the last row of $B$ differences is independent of the
$A_i$ differences for large $n$. Take a basis of the $A$
differences and append the corresponding
$B$ differences. Under dependence these columns span all full
differences, including $(h_1,\ldots,h_b,l)^{\mathsf T}$. The
coefficients expressing this vector are $O(n)$, by restriction
to independent $A$ rows and bounded minors. The pairing of each
basis column with $(r_1,\ldots,r_b,\beta)$ is $O(n^{-1/2})$ by
(L1), whereas the pairing of the size vector is $n$. This is
impossible. Independence now gives a bounded integral combination
of differences with zero $A$ entries and a nonzero integer $B$
entry, again by minors of the $A$ rows. Thus
$$
                 \beta=O(n^{-1/2}),\qquad
                c_0\le R=\beta l=O(\sqrt n).                        \tag{L4}
$$

For any short word $s$ preserving $C$, let
$P_s=\{p\in H:ps\in L\}$. Rotate after $s$ and test with
$u_{w_*}$. Each input of $P_s$ contributes at least a constant
times $B(w_*)/l$ in expectation. By (L1),
$$
                          |P_s|=O(R).                               \tag{L5}
$$
Form $f$ of length $O(n)$ using $w_*$, a route from a common
target to $H_1$, and $g^n$. As in [Theorem XXIII](thm-two-directed-cycles.md) this sends
$\Omega(1/\beta)$ points of $L$ into $H$. Alternate independent
averaging powers with $f$ for $O(R\log(2n))$ steps, enough to
make the probability of never entering $H$ at most $n^{-2}$.
After first entrance the next rotation is uniform on the cycle
reached, and (L5) bounds the chance of finishing in $L$ by
$O(R/n)$ since every $h_i=\Omega(n)$. Thus some realization
$v$ satisfies
$$
       |P_v|=O(R),\qquad
       |\{p\in L:pv\in L\}|/l=O(R/n),\qquad
       |v|=O(n^{3/2}\log(2n)).                                      \tag{L6}
$$

## Exposing a bounded total mass

Write $P=P_v$ and start with $z_1=\beta\mathbf1_L M_v$.
Its total is $R$ and $z_1(L)=O(R^2/n)=O(1)$. In
$z_2=z_1 M_{g^I v}$ choose an averaging exponent $I$ so that
the contribution from $L$ to $L$ is $o(1)$ and the contribution
from $H$ to $L$ is $O(1)$. The respective expectations are
$O(R/n)$ and $O(R^2/n)$ by (L6). Markov's inequality with
three times each expectation suffices. The latter contribution
can be listed as masses $c_j=z_1(j)$ at $jg^I v$ for the
$j\in H$ sent into $L$. Each short test reads at most $K$ of
these entries, counting repetitions, by applying the bound
on $H$ to the word with prefix $g^I v$.

For each $p\in P$ choose a test $u_{t_p}$ with $|t_p|<n$
containing it, by strong connectivity. Their union on $H$
is a set $E$ of size $O(R)$ containing $P$. Choose another
averaging power $g^J$ so that $z_3=z_2 M_{g^J}$ satisfies
$$
        z_3(E)=O(1),\qquad
        z_3(\{p\in L:pv\in L\})=o(1).
$$
The expectations are again $O(R^2/n)$ and $O(R/n)$, respectively.
For the second use $z_2(L)=O(1)$.

Combine the list of entries of $z_3$ on $E$ with the preceding
list of $c_j$ on $L$, rotating their positions by $g^J$.
The combined mass is bounded. Each $u_{t_p}$ reads at most
$2K$ entries from this list, and their sum equals
$z_3 u_{t_p}+o(1)$. By (L1) it differs by $o(1)$ from a
number in the fixed finite set
$$
            \{c-\textstyle\sum_i r_i^* a_i:0\le a_i\le K,\
                                           a_i\in\mathbb Z\}.
$$
Indeed the remaining part of $yM_{v g^I v g^J}$ comes from
the original $H_i$, with at most $K$ hits for the combined
word. Each entry on $P$ occurs in at least one of these sums.

## A finite set of limiting weights

Sort the combined list in decreasing order, pad by zeros, and
pass to limits $b_j^*$ at every fixed position $j$. Since the
mass is bounded, the entries are $O(1/j)$ uniformly. In any
nonnegative sequence tending to zero, only finitely many
positive entries can occur in sums of at most $2K$ terms
equal to a member of a given finite set. For any positive
target a largest summand is at least the target divided by
$2K$, leaving finitely many choices. Subtract it and induct
on the number of terms, stopping at remainder zero.

Apply this observation to $(b_j^*)$. For any fixed position
with positive limit occurring on $P$ infinitely often, take
one of the displayed sums witnessing that occurrence. On a
subsequence each other index stays fixed or tends to infinity
and the target stays fixed. Taking the limit gives an exact
positive sum of the stated kind containing that entry.
Consequently every weight of $z_3$ on $P$ can be replaced
with uniform error $o(1)$ by a member of a fixed finite set,
using the limiting weights at those finitely many positions
and zero elsewhere. The uniform tail bound justifies the
replacement even when $|P|$ grows.

Set $a=v g^I v g^J v$. For $(ya)|_L$ retain the original $H_i$
inputs ending in $L$ with weights $r_i^*$ in place of $r_i$.
Add the replaced entries on $P$ at their images under $v$.
This gives $d$. The omitted mass from $L$ in the last step is
$o(1)$, and each short test reads at most $K$ entries of
each of the two retained lists. This proves (L3). $\square$
