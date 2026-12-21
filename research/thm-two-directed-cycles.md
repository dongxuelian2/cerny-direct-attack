---
id: T-TWO-DIRECTED-CYCLES
status: proved
statement: "For complete synchronizing n-state DFAs with a word of length ≤d, d≥1, whose transformation has at most two directed cycles counting fixed points, rt=O(n³(d³ log²(2n)/n)^(1/29)) with absolute constant, arbitrary trees and arbitrary other letters."
requires: [L-QUANTITATIVE-FIBRE, L-INCIDENCE]
---

# Subcubic reset with two cycles and arbitrary other letters

[Route](main-cancellation.md) · Uses [L-QUANTITATIVE-FIBRE](lem-quantitative-fibre.md), [L-INCIDENCE](lem-incidence.md)

<a id="global-cyclic-cancellation"></a>

We use two ways of reading an integer linear combination of tests.
The incidence column is transformed by a matrix. The sum of the
coefficients is transformed by the same construction with one
additional scalar coordinate. A product will kill the entire
matrix while keeping a nonzero multiplier on the scalar.
The last step uses the [incidence lemma](lem-incidence.md).

**Theorem XXIII.** Suppose a complete synchronizing automaton on
$n\ge2$ states admits a word $g$ with $|g|\le d$, $d\ge1$, whose
transformation has at most two directed cycles, including fixed
points. Then
$$
     \operatorname{rt}\ =\
        O\!\left(n^3\left(\frac{d^3\log^2(2n)}{n}\right)^{1/29}\right).
                                                                         \tag{K0}
$$
The constant is absolute. In particular the bound is subcubic
for $d=o((n/\log^2(2n))^{1/3})$. All trees feeding the cycles,
all finite alphabets and all letter ranks and indegrees are allowed.

The [earlier two-cycle estimate](thm-two-cycles.md#cycle-two)
used a maximum indegree bound to control the first change of count.
Here a large inverse set on the lighter cycle supplies a word for
moving mass out of that cycle.

## Proof of Theorem XXIII

## The two counts

*Proof of Theorem XXIII.* It suffices to work in the unique sink
component. Reaching it costs at most $n(n-1)$, the restricted word
still has at most two cycles, and the bound in (K0) increases with
$n$. If the bound fails there is a strongly connected sequence with
$n\to\infty$ on which, writing $S=n^3/\operatorname{rt}\ge1$,
$$
                   S^{29}d^3\log^2(2n)=o(n).                         \tag{K2}
$$
Apply [(K1)](lem-quantitative-fibre.md). For the rest of this proof call a length short if
it is $o(\gamma^{-2})$. The estimates hold uniformly up to
any specified short budget.

Write $C$ for the cyclic points. Apply $g^n$ to $x$ and average
over further powers of $g$ to get a row constant on each cycle.
Explicitly take independent integers uniform from zero to one
less than each cycle length and add them for the additional
exponent. The cost is at most $2nd$ original letters. The largest
density $\rho$ is at least one and at most $8S+1$, since any atom
of $xg^n$ can be routed into $F$ in less than $n$ further steps.
Divide the averaged row by $\rho$ and call the result $y$. For
short words $s,t$ we have
$$
        |ys(F)-yt(F)|=O(\gamma\sqrt{nd+|s|+|t|}) .                   \tag{K3}
$$
This holds for mixtures of words with lengths bounded by the
respective budgets as well.

The span of the columns $b_{w^{-1}F}-b_F$ through length $n$
contains the all-ones column, by the stabilization argument of
the [incidence lemma](lem-incidence.md#global-inverse-circuits) and resets ending
inside and outside $F$. For one cycle (K3) gives a constant count
on that cycle through length $n$ by integrality, contradicting
the span assertion.

Label the two cycles $H,L$ with sizes $h,l$ so
$$
              y=\mathbf1_H+\beta\mathbf1_L,\qquad 0\le\beta\le1 .
$$
Rows of ones on a set are extended by zero. Identify the cycles
with $\mathbb Z/h$ and $\mathbb Z/l$ in the order of $g$. For
$U=w^{-1}F$ put
$$
       A_U=U\cap H,\quad B_U=U\cap L,\quad
       a_U=|A_U|,\quad j_U=|B_U|,\quad m=a_F,\quad j_0=j_F .
$$
In particular $a_U\le K=8S+1$ for every short test by (K3).
The differences $(a_U-m,j_U-j_0)$ through length $n$ span a
space containing $(h,l)$. In dimension one every nonzero such
difference has entries of the same strict sign, contrary to
(K3). Also $\beta>0$ for large $n$ since otherwise all first
counts agree. Choose two differences with nonzero determinant.
Adding $\beta$ times the second row to the first gives entries
$O(\gamma\sqrt{nd})$ there, while the second row has entries
$O(S/\beta)$. The determinant is a nonzero integer. Hence
$$
             \beta=O(S^{5/2}\sqrt{d/n}),\qquad
             h=\Omega(n/S),\qquad R:=\beta l=O(S^{5/2}\sqrt{nd}).
                                                                         \tag{K4}
$$
Here $h+\beta l=n/\rho$ and $S\beta=o(1)$ by (K2).

A first count differing from $m$ exists, and it must be smaller
since $\beta j_0=o(1)$ and (K3) has error $o(1)$. Thus $m\ge1$
and some $U_*=w_*^{-1}F$ satisfies
$$
               |w_*|\le n,\qquad j_{U_*}\ge1/(2\beta),\quad R\ge1/2 .
$$

## Sending most of the lighter cycle to the heavier one

For a word $s$ sending $C$ into $C$ put
$$
       p_s=|\{x\in H:xs\in L\}|,\qquad
       q_s=|\{x\in L:xs\in H\}|.
$$
These are input counts. Apply $s$, average again over powers of
$g$, and test against $U_*$. The difference from $y(U_*)$ is
$(p_s-\beta q_s)(j_{U_*}/l-a_{U_*}/h)$. The second factor is
at least $1/(3R)$ for large $n$ since $SR/h=O(S^2\beta)=o(1)$.
Consequently for every short $s$ preserving $C$,
$$
            |p_s-\beta q_s|=O(R\gamma\sqrt{nd+|s|}),\qquad
            p_s=O(R).                                                \tag{K5}
$$

Some point of $F$ receives at least $j_{U_*}/|F|$ inputs from $L$
under $w_*$. Follow $w_*$ by a route of length less than $n$
sending that point into $H$, then by $g^n$ to return all inputs
to $C$. The resulting word $f$ has length $O(nd)$ and
$q_f\ge1/(16S\beta)$.

Use $\lceil(2l/q_f)\log n\rceil$ independent steps, each an
averaging power of $g$ followed by $f$. Their total length is
$$
        O(nd S R\log(2n))=O(S^{7/2}(nd)^{3/2}\log(2n)).
$$
This is short by (K2). Starting at any point of $L$, the chance
of never reaching $H$ at the end of a step is at most $n^{-2}$.
Condition on the first step that ends in $H$ and the point
reached. If steps remain, the next rotation gives a uniform point
of $H$, independently of the subsequent word $s$, which starts
with $f$. By (K5) the probability to finish in $L$ is then
$O(R/h)$. Thus one realization $v$ satisfies
$$
           (l-q_v)/l=O(R/h),\qquad p_v=O(R).                         \tag{K6}
$$
The first estimate uses the expected fraction starting in $L$
and ending in $L$, with $n^{-2}=O(R/h)$. The second holds for
every realization.

## An integer operator cancelling a cycle

From now on use columns restricted to $C=H\cup L$. For
$U=w^{-1}F$ write $u_w=\mathbf1_{U\cap C}^{\mathsf T}$ and
$u_0=\mathbf1_{F\cap C}^{\mathsf T}$. For a word $s$ preserving
$C$ let $M_s$ now denote its transition matrix on $C$, so that
$M_s u_w=u_{sw}$. Define the integer operator
$$
      D z=\sum_{a\in A_F}M_{g^{h-a}}z
               -\sum_{x\in H} z(x) M_{g^{h-x}}u_0 .                 \tag{K7}
$$
The exponents use the representatives $0,\ldots,h-1$ in $H$.
The restriction of $D z$ to $H$ is zero for every $z$. At $r\in H$
both terms sum $z(x)$ over $a+x=r$ modulo $h$, with $a\in A_F$.

For $z$ supported on $L$ we can therefore view $D M_v z$ as
an operator $T$ from $L$ to $L$. Write $\|T\|_{\rm ent}$ for
the sum of absolute values of all matrix entries. Equation (K7)
gives
$$
       \|T\|_{\rm ent}\le m(l-q_v)+j_0 p_v,\qquad
       \|T\|_{\rm ent}/l=O(S^2\beta).                                \tag{K8}
$$
Indeed the first term uses $m$ permutations on $L$ and the
$L$-to-$L$ block of $M_v$ has $l-q_v$ ones. The second uses the
$p_v$ entries mapping $H$ into $L$, each multiplied by a column
with $j_0$ ones on $L$. Use (K6), $R/h=O(S\beta)$ and
$p_v/l=O(\beta)$ for the last estimate.

For any fixed column $b$ on $L$, a uniform shift $J$ on this
cycle gives
$$
       \mathbb E\|T M_{g^J} b\|_1
            \le (\|T\|_{\rm ent}/l)\|b\|_1 .
$$
Here the shift is restricted to $L$. Sum over columns and use
three independent shifts $J_1,J_2,J_3$. The expected entry sum
of $T M_{g^{J_3}} T M_{g^{J_2}} T M_{g^{J_1}}$ is at most
$O(n(S^2\beta)^3)=O(S^{27/2}d^{3/2}/\sqrt n)=o(1)$ by (K2), starting with the identity on $L$.
All matrices are integral, so a single choice makes this product
zero. On $C$ this gives the identity
$$
      D M_{v g^{J_3}}D M_{v g^{J_2}}D M_{v g^{J_1}}D=0 .             \tag{K9}
$$
These shifts work simultaneously for every input column.

## Tracking the sum of coefficients

Lift a linear combination $\sum_w c_w u_w$ to
$(z,t)=(\sum_w c_w u_w,\sum_w c_w)$. Prepending $s$ acts by
$(M_s z,t)$. Formula (K7) acts by
$$
            (z,t)\longmapsto
               (D z,\,m t-\sum_{x\in H}z(x)).                       \tag{K10}
$$
Indeed each term of the second sum in (K7) is itself a multiple
of an inverse test. Apply the lifted product (K9) to
$(u_w,1)$ for $|w|\le n$. The result is
$(0,m^4+\lambda u_w)$ for one row $\lambda$ independent of $w$.

This result has an expression by tests of short words with
integral coefficients of total absolute value $O(S^4)$. To check
the bound, start at one and use the displayed expression in (K7)
at each stage. If the old coefficient norm is $B$, then
$\sum_{x\in H}|z(x)|\le KB$ since each test has at most $K$
ones there. The new norm is at most $(m+K)B$. Prepending one
word costs no increase in this norm. The total word length used
for any term is at most $3|v|+O(nd)$.

Each such test has $y$-value within
$O(\gamma\sqrt{|v|+nd})$ of $y(F)\ge m\ge1$ by (K3).
The final column has $y$-value zero by (K9), so
$$
 |m^4+\lambda u_w|
       =O(S^4\gamma\sqrt{|v|+nd})
       =O\!\left((S^{29}d^3\log^2(2n)/n)^{1/4}\right)=o(1).
$$
Integrality forces $\lambda u_w=-m^4$ for every $|w|\le n$,
contradicting the [incidence lemma](lem-incidence.md) after extending $\lambda$
by zero off $C$. $\square$

## Integer cancellation in the two-cycle proof

[Theorem XXIII](#global-cyclic-cancellation) gives
$$
     \operatorname{rt}=O\!\left(n^3(d^3\log^2(2n)/n)^{1/29}\right)
$$
if one word $g$ of length at most $d$ has at most two cycles.
This includes nonpermutations. Only the [incidence lemma](lem-incidence.md) and the
optimization and design argument of [Proposition I](prop-inverse-mass.md) precede the
proof. The inspiration from
[simultaneous adelic comparison](https://github.com/openai/math/tree/main/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026)
is to use real estimates and integrality on the same operator.
The actual proof is elementary.

1. Write $S=n^3/\operatorname{rt}$. Failure of the bound gives
   $S^{29}d^3\log^2(2n)=o(n)$. Use [(K1)](lem-quantitative-fibre.md) to extract a target $F$
   of size and mass at most $8S$, with discrepancy at most
   $200S^{3/2}\sqrt{|w|}/n$ over the indicated window. Apply
   $g^n$, average over powers of $g$, normalize and obtain the
   row $\mathbf1_H+\beta\mathbf1_L$ on cycles of sizes $h,l$.
   All words below are measured in original letters.
2. The two count differences through length $n$ span a space
   containing $(h,l)$. An integer determinant makes
   $\beta=O(S^{5/2}\sqrt{d/n})$. A test with changed $H$ count
   then has at least $1/(2\beta)$ hits on $L$. Average after
   any short word preserving the cycles and use that same test
   to bound the number of $H$ inputs reaching $L$ by $O(\beta l)$.
3. Send the largest part of those hits at a common target to
   $H$. Alternate this word with independent rotations. After
   the first entry to $H$, the next rotation and the bound of
   step 2 apply to the entire remaining word, avoiding an
   accumulated leakage error. Some realization $v$ leaves only
   an $O(\beta l/h)$ fraction of the $L$ inputs in $L$.
4. For each test $u_w$ restricted to the cyclic points track
   $(u_w,1)$. The operator $D$ in (K7) cancels $H$ exactly by
   cyclic convolution. Its lift multiplies the extra scalar by
   $m=|F\cap H|\ge1$ and subtracts the old column sum on $H$.
   On the remaining coordinates $D M_v$ has absolute entry sum
   at most $O(S^2\beta l)$. Three independent shifts between
   copies reduce the expected absolute sum of the whole integer
   matrix to less than one. Fix shifts giving the zero matrix.
5. Including the initial $D$, the output is
   $(0,m^4+\lambda u_w)$ with the **same row** for all $|w|\le n$.
   Its expression has coefficient norm $O(S^4)$, since each
   short test contains at most $8S+1$ heavy points. The discrepancy
   times this norm tends to zero. Hence the scalar is exactly
   zero. This would give a row with constant nonzero value on
   all the length-$n$ tests, contrary to the [incidence lemma](lem-incidence.md).
