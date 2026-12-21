---
id: T-THREE-DIRECTED-CYCLES
status: proved
statement: "For every fixed d≥1, complete synchronizing n-state automata admitting a word of length ≤d with at most three directed cycles have rt=o(n³) uniformly, without restrictions on other letters or trees."
requires: [T-MOVING-LEVELS, L-BOUNDED-REMAINDER, T-TWO-DIRECTED-CYCLES, T-LIGHT-EXCLUSION]
---

# Subcubic reset with three cycles

[Route](main-cancellation.md) · Uses [T-MOVING-LEVELS](thm-moving-levels.md), [L-BOUNDED-REMAINDER](lem-bounded-remainder.md), [T-TWO-DIRECTED-CYCLES](thm-two-directed-cycles.md), [T-LIGHT-EXCLUSION](thm-light-exclusion.md)

<a id="global-three-cycles"></a>

**Theorem XXX.** For every fixed $d\ge1$, the reset threshold is
$o(n^3)$ uniformly over complete synchronizing automata admitting
a word $g$ of length at most $d$ with at most three directed cycles.
The other letters and the trees feeding the cycles are unrestricted.

We classify cycles by the number of their points that can reach a
common state under **one** word. The number of cycles with small
such counts determines which of two matrix arguments to use.
The proof uses [(N1)](thm-moving-levels.md), the [incidence lemma](lem-incidence.md), [(K7)](thm-two-directed-cycles.md), [(L7)](thm-light-exclusion.md) and the
bounded remainder lemma.

*Proof.* As in [Theorem XXIII](thm-two-directed-cycles.md) pass to a strongly connected sequence
with reset threshold at least $\delta n^3$. Take $y,m,F,p,U=p^{-1}F$
as in [(N1)](thm-moving-levels.md) for the cycles of $g$, so $|p|=O(n)$, $|Up|\le K$,
$|U\cap C|\le K$ and $m$ stays bounded above and away from zero.
Work with test columns $u_w=b_{w^{-1}U}|_C$. Each atom of $ys$ for
$|s|=o(n^2)$ is bounded, by routing the atom into $U$ in fewer
than $n$ further steps. Choose a cycle $H$ of $y$-mass at least
$n/3$. Its length is $\Omega(n)$ and its density is at least
$1/3$. All short tests therefore have bounded count on $H$.

For a cycle $X$ define
$$
              W_X(t)=\max_{|s|\le t,\ q\in Q}
                  |\{x\in X:xs=q\}|.
$$
After subsequence extraction the cycles split into two sets of
indices $I,J$ with these properties.

* For $X\in I$, $W_X(t)=n^{o(1)}$ for every budget
  $t=n^{1+o(1)}$.
* For $X\in J$ a word of length $n^{1+o(1)}$ sends at least
  $n^\epsilon$ inputs of $X$ to a common point, with fixed
  $\epsilon>0$.

Here and below membership refers to the index of the cycle.
For each of the finitely many cycles, use the second alternative
on a further subsequence if possible. Failure to find such a
subsequence gives the first alternative, including on all further
subsequences. We have $H\in I$. Also, for $X\in I$, each
$|w|=n^{1+o(1)}$ or shorter gives
$$
          |X\cap w^{-1}U|\le K W_X(|w|+|p|)=n^{o(1)}                \tag{P1}
$$
with the right side understood as an upper bound.

## A large inverse count

Let $a_X(w)$ be the count on $X$ and consider all differences
$a_X(w)-a_X(\varnothing)$ through length $n$. On the rows from
$I$ the entries are $n^{o(1)}$. If those rows span the row space
of the full difference matrix, choose a basis of its columns
using just these rows. The vector of all cycle lengths is in the
full column span by the [incidence lemma](lem-incidence.md). The coefficients for it
on this basis are at most $n^{1+o(1)}$ in absolute value by
Cramer's rule, since the dimension is bounded and the determinant
is a nonzero integer. Every column pairs with the density row to
$O(1/n)$ by [(N1)](thm-moving-levels.md). The length vector pairs to $n$, a contradiction.
Thus $J$ is nonempty.

If $J$ consists of a single cycle $L$, that last row is independent
of the others. Take a combination of difference columns killing
the rows from $I$ with a nonzero integer entry on $L$. Signed
minors of the rows from $I$ suffice, so the coefficient norm is
$n^{o(1)}$. Pairing gives
$$
                        \beta:=y|_L\text{ per point}
                              \ \le\ n^{-1+o(1)}.                   \tag{P2}
$$
The matrix of **counts** through length $n$ on $I$ gains one
in rank on adjoining the row of ones. Use signed minors again
to kill those count rows with nonzero integer coefficient sum.
By [(N1)](thm-moving-levels.md) the pairing of this combination with $y$ has magnitude
at least $m-o(1)$. Hence some $a_L(w)$ is at least $n^{1-o(1)}$.
Appending $p$ shows $W_L(n+|p|)\ge n^{1-o(1)}$.

## Several cycles with large inverse counts and one remaining cycle

Suppose $I$ consists of $H$ alone. This argument works for any
fixed number of cycles in $J$. For $X\in J$ of length $l_X$
choose a word $s_X$ of length $n^{1+o(1)}$ or less sending
$W_X\ge n^\epsilon$ inputs to a point. Use $0<\epsilon<1$.
Follow by a route of length less than $n$ to $H$ and by $g^n$
to get $f_X$ preserving $C$. For every short word $s$ preserving
$C$,
$$
                   |\{x\in H:xs\in X\}|\le O(l_X/W_X).             \tag{P3}
$$
Indeed apply an averaging power after $s$, then $s_X$. The target
atom has bounded mass, and each indicated input reaches it with
probability at least $W_X/l_X$.

At each step use an independent averaging power followed by
$f_X$ with $X$ uniform in $J$. Starting on any cycle of $J$,
take $O(n^{1-\epsilon}\log(2n))$ steps to make the probability
of never reaching $H$ at most $n^{-3}$. The length is at most
$n^{2-\epsilon+o(1)}$. After first entrance to $H$, if another
step remains the next rotation is uniform on $H$. Equation (P3)
applies to the **whole** remaining word after that rotation.
Thus for each $X\in J$ the chance of finishing in $X$ is at most
$n^{-3}+O(l_X/(nW_X))$. Summing over starting points and using
(P3) for inputs in $H$, one realization $v$ satisfies
$$
                 |\{x\in C:xv\in X\}|=O(l_X n^{-\epsilon})
                               \qquad (X\in J).                     \tag{P4}
$$
Use Markov's inequality simultaneously for the bounded number
of cycles.

Let $D$ be [(K7)](thm-two-directed-cycles.md) with the reference $u_\varnothing$ and cycle
$H$. Its scalar multiplier $m_H=|H\cap U|$ is positive for
large $n$, since the densities on $J$ are $O(1/W_X)$ by the
atom bound and $|C\cap U|\le K$. Set $L=C\setminus H$ in this
paragraph. On inputs supported in $L$ the matrix $T=D M_v$
has output in $L$. Its absolute entry sum in the columns from
$X\in J$ is $O(l_X n^{-\epsilon})$, since every column of $D$
has bounded absolute sum and (P4) counts the ones of $M_v$
in that block. Thus for an independent averaging exponent $j$
and every column $b$ on $L$,
$$
                  \mathbb E\|T M_{g^j} b\|_1
                              \le O(n^{-\epsilon})\|b\|_1 .
$$
As in [(K9)](thm-two-directed-cycles.md), take a fixed number $r>1/\epsilon$ of factors.
The expected absolute entry sum of the product on $L$ is
$o(1)$, so a single integral product is zero. Append $D$ on
the right to kill the entire space. Its lift on $(u_w,1)$
has zero column and scalar $m_H^{r+1}+\lambda u_w$ for some
fixed row $\lambda$. By [(K10)](thm-two-directed-cycles.md) the coefficient norm is bounded
because each short test has bounded count on $H$. The total
length is $o(n^2)$. Pairing with $y$ in [(N1)](thm-moving-levels.md) forces this scalar
to vanish exactly for every $|w|\le n$, contradicting the
[incidence lemma](lem-incidence.md).

## Two remaining cycles and one large inverse count

Now $I=\{H,B\}$ and $J=\{L\}$. If the count rows on $H,B$
through length $n$ are dependent, the row on $B$ equals
$|B|/|H|$ times the row on $H$. Indeed the span contains the
size vector. The relation holds for all words by stabilization
of the span of $M_w b_U$. Thus both counts through length
$n$ are bounded. The minors in (P2) are now bounded as well,
so $\beta=O(1/n)$. Replace the two densities on $H,B$ by
one density $y(H\cup B)/|H|$ on $H$ and zero on $B$.
The resulting row agrees with $y$ on all tests. It has one
positive limiting density after subsequence extraction and a
remainder of bounded total mass on $L$. [Lemma XXVIII](lem-bounded-remainder.md) applies
with $|Up|\le K$, a contradiction.

It remains to handle independent count rows. Pass to a limit
$\xi=\lim \log|B|/\log n$. We construct a single word $v$
preserving $C$ with
$$
         |v|\le n^{1+o(1)},\qquad
          |\{x\in L:xv\in L\}|/|L|\le n^{-\sigma}                  \tag{P5}
$$
for some fixed $\sigma>0$.

As proved after (P2), a word of length $O(n)$ sends at least
$n^{1-o(1)}$ points of $L$ to one point. Route this point to
$H$ and follow by $g^n$, obtaining $f_L$. If $\xi>0$, use
independent rotations and $f_L$ until the chance of never
reaching $H\cup B$ at the end of a step is at most $n^{-3}$,
using $n^{o(1)}$ steps. For every suffix $s$ of a realization
preserving $C$ and either $X=H$ or $B$, there are at most
$n^{o(1)}$ inputs in $X$ sent by $s$ into $L$. Indeed rotate
after $s$ and apply the word with the large inverse on $L$.
A fraction $n^{-o(1)}$ of those inputs reaches the same point
in expectation, while (P1)'s bound on $W_X$ applies to every
realization. After first entrance to $H\cup B$ the next rotation
therefore gives probability at most $n^{-\xi+o(1)}$ of finishing
in $L$. If $\xi=0$, make a word $f_B$ of length $O(n)$ sending
one point of $B$ to $H$ and ending in $g^n$. Choose between
$f_L,f_B$ uniformly at each step after rotation. Now the chance
of reaching $H$ from either other cycle is at least $n^{-o(1)}$
per step. Use $n^{o(1)}$ steps for first entrance to $H$ and
the same suffix bound there, giving $n^{-1+o(1)}$ for the
return probability apart from the $n^{-3}$ failure probability.
In either case the expectation over starting points gives (P5).

Apply [(L7)](thm-light-exclusion.md) twice to eliminate $H,B$ in that order, with pivots
from the length-$n$ tests. Their count rows are independent.
Write the output on $(u_w,1)$ as
$$
              (T u_w,t_w),\qquad t_w=M+\lambda u_w,\quad
                            M\in\mathbb Z\setminus\{0\}.
$$
All columns $T u_w$ vanish off $L$ in $C$. By (P1) both
steps use coefficients of total absolute value $n^{o(1)}$
and words of length $O(n)$. In particular all $t_w$ and
entries of $T u_w$ are integers bounded by $n^{o(1)}$ in
magnitude. For $X=H,B$ put
$$
                       a_X'(w)=\mathbf1_X M_v T u_w.
$$
These integers are also bounded by $n^{o(1)}$ by (P1)
applied to the expanded expression with prefix $v$.

Apply $yv$ to the output column. The inputs from $L$ contribute
at most $\beta |L|n^{-\sigma+o(1)}\le n^{-\sigma+o(1)}$
in absolute value by (P2) and (P5). The discrepancy on the
expanded expression is $n^{-1+o(1)}$ by [(N1)](thm-moving-levels.md). Writing $\rho_X$
for the density on $X$, we get, for some $\sigma'>0$,
$$
              \left|\sum_{X=H,B}(\rho_X/m) a_X'(w)-t_w\right|
                        \le n^{-\sigma'}\qquad (|w|\le n).          \tag{P6}
$$
This system has an exact real solution in place of the two
ratios. Otherwise the integer matrix with the two rows $a_X'$
gains rank on adjoining $t$. A nonzero minor witnessing this
has absolute value at least one. Subtract the indicated real
combination from its last row. Expansion on that row bounds
the determinant by $n^{-\sigma'+o(1)}$, a contradiction.
The exact solution gives a single row assigning $M$ to every
$u_w$ through length $n$ after subtracting $\lambda$.
This is impossible by the [incidence lemma](lem-incidence.md) and exhausts the
cases. $\square$

## From linear discrepancy to three cycles

The key new estimate is [Theorem XXVI](thm-moving-levels.md#global-moving-caps).
On a putative cubic sequence, partition the cyclic points of a
bounded word into its fixed number of cycles. Averaging costs
$O(n)$ original letters. There is one row $y$ of mass $n$
constant on each cycle and there are linearly many disjoint
targets $U=p^{-1}F$ of common mass $m\asymp1$. The word $p$
has length $O(n)$, $|F|=O(1)$, and uniformly
$$
                  |yw(U)-m|\le K(|w|+n)/n^2 .
$$
In particular the error through length $n$ is $O(1/n)$.

1. Optimize the truncation levels $\theta_j$ jointly with $y$.
   The objective [(N2)](thm-moving-levels.md) averages the sum of masses truncated at
   each level less $B_j\theta_j$, with $B_j=jn/J$. Slopes
   from a common law of active affine pieces give both the
   first-order conditions on $y$ and the quantile conditions
   on the levels. The latter force positive mass on a linear
   number of small fibres.
2. The bounded number of cycle counts on each small fibre
   forces a jump in the expected mass histogram. Two prescribed
   quantiles strictly inside this jump have the same level but
   their slopes differ on a positive fraction of the fibres.
   The two tangent remainders together dominate an absolute
   value. A basis of maximum determinant costs one factor $n$
   and makes the estimates simultaneous for all words.
3. [Lemma XXVIII](lem-bounded-remainder.md#global-bounded-remainder) works
   with arbitrary automata. A calibrated row cannot consist
   of a fixed finite set of positive weights up to $o(1)$
   plus bounded residual mass, if $U$ can be sent to boundedly
   many points in $O(n)$ letters. Maximize the squared norm of
   the transported residual with a length penalty. In every
   subsequent test only boundedly many residual atoms matter.
   Each positive limiting atom occurs in an exact nonnegative
   sum from a finite list. Induction gives finite rounding
   and the incidence contradiction. For a single output
   [Lemma XXIX](lem-single-remainder.md#global-selector-remainder) works with
   any $o(n)$ residual mass. [Theorem XXVII](thm-vanishing-cycles.md) forces at least
   two densities to tend to zero.
4. [Lemma XXIV](lem-light-reading.md#global-light-reading) and
   [Theorem XXV](thm-light-exclusion.md#global-light-cancellation) treat
   the earlier square-root discrepancy with a single light
   cycle and linear-size heavy cycles. Three transports give
   finite readings on the light cycle. Independent count rows
   allow successive eliminations [(L7)](thm-light-exclusion.md). Bounded common divisors
   give a separate shift recurrence. The operation [(L7)](thm-light-exclusion.md) is
   also used in the three-cycle theorem.

[Theorem XXX](#global-three-cycles) splits the cycles
by $W_X(t)$, the largest number of inputs in $X$ sent to a
single point by one word of length at most $t$. On a further
subsequence $I$ consists of cycles with $W_X=n^{o(1)}$ at
**every** $n^{1+o(1)}$ budget. The cycles in $J$ have a common
positive power lower bound at some such budget. A cycle $H$
carrying at least $n/3$ mass belongs to $I$. The count-difference
span eliminates $J=\varnothing$.

- If $I=\{H\}$, random rotations and routes from the large
  fibres of cycles in $J$ send almost all inputs to $H$.
  The initial uniform row on $H$ controls leakage for the
  entire suffix after first entrance. Equation (P4) makes
  the entry sum contract by a power of $n$ on every remaining
  block. Boundedly many integral factors kill the whole
  matrix. This case works for any fixed number of other cycles.
- If $I=\{H,B\}$ and $J=\{L\}$, the linear discrepancy forces
  the density of $L$ below $n^{-1+o(1)}$ and some word of
  length $O(n)$ captures $n^{1-o(1)}$ inputs of $L$ at one point.
  Dependent counts on $H,B$ are proportional on all words.
  Absorb their densities on $H$ and use [Lemma XXVIII](lem-bounded-remainder.md).
  Otherwise [(L7)](thm-light-exclusion.md) kills $H,B$ with coefficient norm $n^{o(1)}$.
  A transport of length $n^{1+o(1)}$ makes the surviving
  $L$ mass polynomially small. A two-variable approximate
  system with small integer entries becomes exactly consistent
  by minors in (P6), contradicting the [incidence lemma](lem-incidence.md).
