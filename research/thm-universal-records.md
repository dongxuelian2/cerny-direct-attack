---
id: T-UNIVERSAL-RECORDS
status: proved
statement: "On a strongly connected complete DFA with mass-n x≥0 and xw(F)≤M through H for a common family, D=⌈log₂(n+1)⌉, 1≤T≤n and DT(n−1)≤H, a word |d|≤DT(n−1) satisfies |Qd∩w⁻¹F|≤4MnD/T simultaneously through H−DT(n−1) for all those targets."
requires: [L-SUFFIX-DOMINATION]
---

# Sparse inverse sets on one image without a cycle assumption

[Route](main-records.md) · Uses [L-SUFFIX-DOMINATION](lem-suffix-domination.md)

<a id="global-universal-records"></a>

The first-visit argument admits a version for arbitrary transition
matrices. At each cut a new row determines the positions to mark.
One may include many targets and also every singleton as a target.

**Theorem XLIV.** Let a strongly connected complete automaton on
$n\ge2$ states have a nonnegative row $x$ of mass $n$, a nonempty
family $\mathcal F$ of sets of states and constants $H,M$ with
$$
                    xM_w b_F\le M
          \qquad(F\in\mathcal F,\ |w|\le H).                       \tag{AA1}
$$
Here $b_F$ denotes an indicator column. Set
$D=\lceil\log_2(n+1)\rceil$. For any integer $1\le T\le n$
with $D T(n-1)\le H$, there are a word $d$ of length at most
$DT(n-1)$ and a row $y$ in the convex hull of the $xM_s$ with
$|s|\le DT(n-1)$ such that
$$
         y(q)\ \ge\ \frac{T}{4nD}\qquad(q\in Qd).                   \tag{AA2}
$$
For every $|w|\le H-DT(n-1)$ and $F\in\mathcal F$ this gives
$$
          |Qd\cap w^{-1}F|\le 4MnD/T.                              \tag{AA3}
$$
In fact the starting points admit a partition into groups, each
merging at a specified cut of $d$, such that at most $4MnD/T$
groups reach $F$ under $dw$. Distinct groups may merge later.

*Proof.* At the beginning of a step let $r$ count with multiplicity
the current positions of the as yet unmarked starting points. As
long as $|r|>0$, use [(Q1)](lem-suffix-domination.md) with the two rows $x,r$. Write
$y_i=\mathbb E x M_u$ for its long-word average and put
$$
                 H_i=\{q:y_i(q)\ge T/(4n)\}.
$$
Then
$$
    \mathbb E (r M_v)(Q\setminus H_i)
      \le (2|r|/T)y_i(Q\setminus H_i)\le |r|/2 .
$$
Choose a realization $v_i$ of this suffix leaving at most half
the points unmarked, appending it to the current word. Mark every
remaining input now in $H_i$, grouping the newly marked inputs at
each common position. After $j\le D$ steps all inputs are marked,
since $n2^{-D}<1$. Take $d=v_1\cdots v_j$ and
$$
                  y=\frac1j\sum_{i=1}^j y_i M_{v_{i+1}\cdots v_j}.
$$
Each summand is an average within the length bound. Each group
contributes at least $T/(4nj)$ at its final position, since its
position at the marking cut has this much mass after scaling by
$1/j$. Contributions add even when final positions agree. This
proves (AA2), and (AA1) applied to the average proves (AA3) and
the group assertion. $\square$

For a sequence with $\operatorname{rt}\ge\delta n^3$, use
[Proposition I](prop-inverse-mass.md#global-inverse-mass). It gives (AA1) for a family
of $\Omega(n)$ disjoint targets of bounded size, $M=O_\delta(1)$
and $H=\lfloor\tau n^2\rfloor$ with $0<\tau\le1$. After subtracting
$n$ from $H$, add every singleton to the upper bound (AA1) by
routing its point into a fixed target. Taking
$T=\lfloor\tau n/(4D)\rfloor$ gives one image of size $\Omega(n)$
in at most $\tau n^2/4$ letters on which
$$
 \max_{\substack{|w|\le\tau n^2/2\\F\in\mathcal F\ \text{or}\ |F|=1}}
            |Qd\cap w^{-1}F|=O_\delta(\log^2(2n)).                  \tag{AA4}
$$
Its size follows either from the rank lower bound or by hitting
every original target. For the original targets the same $y$
also has the two-sided accuracy of [Proposition I](prop-inverse-mass.md) with word length
increased by at most $DT(n-1)$. One can trade accuracy for sparsity
by changing $T$. For example $T=\lfloor n^{1-\xi}/D\rfloor$,
$0<\xi<1$, gives discrepancy $O_\delta(n^{-\xi/2})$ through
$n^{2-\xi}$ letters and lower mass
$\Omega(n^{-\xi}/\log^2(2n))$ at every point of $Qd$.

## A common sparse image without cycle hypotheses

[Theorem XLIV](#global-universal-records) gives an alternative
to finding a fixed region $H$. In [(Q1)](lem-suffix-domination.md) take $r$ to count the current
unmarked positions and use a fresh $y_i=\mathbb E x M_u$ at each
step. Mark at positions where $y_i(q)\ge T/(4n)$. One realization
of the suffix leaves at most half the inputs unmarked. After
$D=\lceil\log_2(n+1)\rceil$ steps the average of the $y_i$ carried
along the remaining suffixes has mass at least $T/(4nD)$ at every
point of the final image. Each marked group contributes this much
separately. For $T$ of order $n/\log n$ this gives $O(\log^2 n)$
hits on the image for every singleton and for every retained target
of [Proposition I](prop-inverse-mass.md) simultaneously, over a remaining quadratic window.
The cost and coverage tradeoff is explicit in (AA2)–(AA4).
