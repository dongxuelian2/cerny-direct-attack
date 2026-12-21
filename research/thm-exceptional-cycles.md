---
id: T-EXCEPTIONAL-CYCLES
status: proved
statement: "For 0<η≤1 with η² log n→∞, a word of length ≤n^(1−η) having one cycle with at most n^(1−η) cyclic points on all other cycles combined implies rt≤n^(3−η²/10000) for all large complete synchronizing automata, with denominator 1000 under strong connectivity."
requires: [L-QUANTITATIVE-FIBRE, L-SUFFIX-DOMINATION, T-TWO-DIRECTED-CYCLES]
---

# A power saving with arbitrarily many exceptional cycles

[Route](main-records.md) · Uses [L-QUANTITATIVE-FIBRE](lem-quantitative-fibre.md), [L-SUFFIX-DOMINATION](lem-suffix-domination.md), [T-TWO-DIRECTED-CYCLES](thm-two-directed-cycles.md)

<a id="global-exceptional-cycles"></a>

The total number of points on the other cycles can replace
the number of cycles in a different argument. We allow arbitrary
trees. All lengths below count letters of the original automaton.

**Theorem L.** Let $0<\eta\le1$ be fixed, or allow $\eta=\eta(n)$
with $\eta^2\log n\to\infty$. On a complete synchronizing automaton
suppose some word $g$ of length at most $n^{1-\eta}$ has a cycle
$H$ such that the **total** number of points on all its other
cycles is at most $n^{1-\eta}$. Then for all sufficiently large $n$,
$$
                   \operatorname{rt}\le n^{3-\eta^2/10000}.         \tag{AB1}
$$
In particular this gives $o(n^3)$ if the two bounds on the word
length and the exceptional cyclic points are
$n\exp(-\omega(\sqrt{\log n}))$. One can take the worse of the
two bounds. On a strongly connected automaton the denominator
$10000$ in (AB1) can be replaced by $1000$.

We use a positive integer matrix on the exceptional points.
Its column sums are controlled on average by [(Q1)](lem-suffix-domination.md). The matrix
on the main cycle cancels exactly. A reference target disjoint
from every exceptional point makes the two statements compatible.

## A reference supported on the main cycle

*Proof in the strongly connected case.* Put $a=\eta^2/1000$
and suppose $S=n^3/\operatorname{rt}\le n^a$. Set $C$ equal
to the cyclic points and $L=C\setminus H$, $l=|L|$, $h=|H|$.
Use the proof of [(K1)](lem-quantitative-fibre.md), retaining all its good fibres. There
are at least $n/(2S)$ of them on one word, since the rank is
at least $n/S$ and the two discards together cost at most
$n/(2S)$ in expectation. They are disjoint and $l<n/(2S)$.
Choose a good fibre $F$ disjoint from $L$.

Put
$$
       N=\lceil n^{2-\eta/2}\rceil,\qquad r=\lceil4/\eta\rceil,
       \qquad R=10(r+2)N .
$$
Since $\eta^2\log n\to\infty$, $\log(r+2)=o(\eta\log n)$.
All lengths up to $2R$ fit in [(K1)](lem-quantitative-fibre.md).
In this window every atom of $xM_w$ for $|w|\le R$ has mass
at most $9S$ by one more route into $F$ and [(K1)](lem-quantitative-fibre.md).
Also $x(F)\ge 1-o(1)$. Take the row $y$ from $x$ by averaging
$g^{n+J}$ with $J$ the sum of uniform independent residues,
one for every cycle. The cost is at most $2n^{2-\eta}$.
The row $y$ is supported on $C$ and constant on each cycle.
We have $y(L)\le9Sl=o(n)$, so the density $\rho$ on $H$
is at least $1/2$. For $u_w=b_{w^{-1}F}|_C$ let
$m=|F\cap H|$. The row $y/\rho$ on $C$ satisfies
$$
      \left|(y/\rho)u_w-m\right|\le e,\qquad
      e=1000 S^{3/2}\sqrt{R}/n,\qquad |w|\le R/2 .                  \tag{AB2}
$$
Indeed $yu_{\varnothing}=\rho m$ by the choice of $F$.
Comparison with $x(F)$ gives $1\le m\le 8S$. As $e=o(1)$
and $y/\rho$ has density one on $H$, every such $u_w$ has at
most $m$ entries on $H$ equal to one.

## Integer cancellation with a small exceptional set

Use [(K7)](thm-two-directed-cycles.md) on $C$ with this $F$ and write $D$ for the resulting
matrix. All word matrices below act on $C$ whenever their words
preserve $C$. With the coordinates ordered as $H,L$,
$$
                  D=\begin{pmatrix}0&0\\0&D_L\end{pmatrix},
       \qquad D_L=\sum_{b\in F\cap H} M_{g^{h-b}}\big|_L .           \tag{AB3}
$$
Here $b$ is the cyclic index in $\{0,\ldots,h-1\}$.
The upper row of blocks vanishes by convolution. The lower
left block vanishes because $u_{\varnothing}$ is supported on
$H$. In particular $D_L$ is a sum of $m$ permutation matrices,
regardless of the number or the periods of the other cycles.

Suppose $l>0$. Use [(Q1)](lem-suffix-domination.md) on the full state space with $x$ and
$\mathbf1_L$ and $T=\lfloor n^{1-\eta/2}\rfloor$, appending
$g^n$ to both words. Write $v$ for the suffix with this ending,
so $|v|\le 2N$ and $Qv\subseteq C$. By the atom bound, for
every column $b$ supported on $L$,
$$
 \mathbb E\|D M_v b\|_1
          \le m\,\mathbb E\,\mathbf1_L M_v |b|
          \le (18mSl/T)\|b\|_1 .                                   \tag{AB4}
$$
The absolute value inside the product is entrywise. For [(Q1)](lem-suffix-domination.md)
extend the column by zero outside $C$. The factor in parentheses
is at most $288 n^{2a-\eta/2}$ for large $n$.

Start with the identity on $L$ and apply $r$ independent factors
$D M_v$, using (AB4) conditionally on the preceding columns.
The expected sum of the absolute entries is at most
$$
                l(288 n^{2a-\eta/2})^r=o(1).
$$
Indeed $2a\le\eta/500$ and $r\log 288=o(\log n)$.
The matrices are integral, so a realization annihilates all
columns supported on $L$ simultaneously. Appending $D$ on the
right gives
$$
                D M_{v_r} D\cdots D M_{v_1}D=0
                             \qquad\text{on }\mathbb R^C.           \tag{AB5}
$$
For $l=0$ one can use arbitrary $v_i=g^n$ since $D=0$.

Lift (AB5) by [(K10)](thm-two-directed-cycles.md). On every $(u_w,1)$ through length $n$
the output is $(0,m^{r+1}+\lambda u_w)$ for a single row
$\lambda$ independent of $w$. Each use of $D$ multiplies the
sum of absolute coefficients in the expression by inverse
tests by at most $2m$, since all tests have at most $m$ hits
on $H$. Each use of $M_{v_i}$ preserves this upper bound.
The longest resulting word has length at most
$n+2rN+(r+1)n|g|\le R/2$. Pairing with (AB2) yields
$$
                m\,|m^{r+1}+\lambda u_w|\le (2m)^{r+1}e=o(1).
$$
For the last estimate the exponent of $n$ is at most
$(r+5/2)a-\eta/4+o(\eta)$, which is less than $-\eta/5$
for large $n$. In particular $(r+1)\log 16=o(\eta\log n)$
by the assumption on $\eta$. The scalar is integral and
must vanish on all these words. Since $m\ne0$, this contradicts
the [incidence lemma](lem-incidence.md). This proves the stronger bound in the
strongly connected case. $\square$

## The sink component

If (AB1) fails, its unique sink component has size
$n'\ge n^{1-\eta^2/10000}$ by the pair bound after spending at
most $n(n-1)$ letters to enter it. The restriction of $g^n$
has rank at least $n^{1-\eta^2/10000}$ for large $n$, since
otherwise applying it and the pair bound would finish a reset
within (AB1). Hence $H$ occurs in this component, all other
cyclic points together numbering at most $n^{1-\eta}$.
Use $\eta/2$ in size $n'$, since
$n^{1-\eta}\le(n')^{1-\eta/2}$. The reset costs at most
$n^2+(n')^{3-\eta^2/4000}\le n^{3-\eta^2/10000}$ for large $n$.
This proves Theorem L. $\square$

## The exceptional cyclic points

[Theorem L](#global-exceptional-cycles) gives
$\operatorname{rt}\le n^{3-\eta^2/10000}$ for a word of length
at most $n^{1-\eta}$ with at most $n^{1-\eta}$ cyclic points off
one cycle $H$. Allow $\eta^2\log n\to\infty$. Choose one good
fibre avoiding the exceptional cyclic points $L$ and average
onto the cycles. If it has $m$ hits on $H$, every short test
has at most $m$ hits there. The cancellation [(K7)](thm-two-directed-cycles.md) kills $H$
and acts on $L$ by a sum of $m$ permutations. The mixed blocks
are zero because the reference misses $L$. By [(Q1)](lem-suffix-domination.md) the expected
absolute column sum contracts on $L$ by at least the power in
(AB4). After $\lceil4/\eta\rceil$ repetitions the expected
absolute sum over the whole matrix is below one. Integrality
gives one zero product. Lifting its action to the extra scalar
coordinate forces an exact nonzero constant reading, contradicting
the [incidence lemma](lem-incidence.md).

[Proposition LI](prop-clean-references.md#global-clean-pivots) handles several
main cycles under [(AB6)](prop-clean-references.md) and full rank of their count vectors
on tests missing $L$. Use [(L7)](thm-light-exclusion.md) on successive references, keep
one label per target, and obtain a signed sum of permutations
on $L$. The last step uses fixed dimensional integer minors
on the labels. The rank condition is a precise remaining issue
when several long cycles coexist with many exceptional cycles.

**Finite control.** [Coverage and reproduced counts](calc-count-transport.md) · [check_count_transport.py](../scripts/direct_attack/check_count_transport.py)
