---
id: T-PAID-FLAG
status: proved
statement: "In the compatible-set filtration with first exit q>0 from the r-dimensional constraint space F, c(S)≤t+h+q and r−q=(dim W₀−1)+∑_{1≤i<q}(p_i+z_i)+(r−dim W_{q−1}). All summands are nonnegative."
requires: [T-REFILL, L-TWO-SIDED]
---

# How much time can later compatible sets save?

[Route](main-budgets.md) · Uses [T-REFILL](thm-refill.md), [L-TWO-SIDED](lem-two-sided.md)

<a id="problem4-paid-flag"></a>

The [recursion](thm-refill.md#problem4-refill) loses $t-3g$ letters when
a set of size $D=s+g$ first becomes compatible at time $t$ and
we charge the full smaller-defect estimate. Even on the
[two-block family](fail-three-step.md#problem4-linear-conjecture-induction-obstruction)
the particular first set can cost one letter too many. We
give an additive rank account for **all** later sets and a
description over the integers of what can prevent a saving.
The first set and the later ones need not be images of one
another. No assumption on triangle size or on the optimality
of a cover is required.

## One space for new sets and propagated sets

Fix $g\ge1$, $D=s+g\le n$, $k=n-D=m-g$. Use any nonempty
collection of $D$-sets $Y$, each with a time $t_Y$ by which
all of its pairs have actually appeared from $S$. One may
use the earliest time $\max_{x\ne y\in Y}p(x,y)$ with uncapped
appearances, or any certified later time. Write $t=\min t_Y$.
Let $F$ be a proper linear subspace of row space containing
the indicators of **all** independent $D$-sets of $P_h$, and
put $r=\dim F$. For example, for a partition $\Pi$ into $D$
cliques in $P_h$ one can use the space of equal block sums,
of dimension $k+1$. Alternatively take the span of the
independent $D$-sets themselves, including the zero space
if there are none. In applications use $D\ge2$.

Let $W_i$ be the span of
$$
          \chi_Y D_w,\qquad t_Y+|w|\le t+i ,
$$
where $D_w$ denotes the original transition matrix. These are
count vectors even after collisions. Set $W_{-1}=0$ and define
$$
 q=\min\{i\ge0: W_i\not\subseteq F\}.
$$
This time is finite. Any nonzero starting indicator, followed
by reset words ending at the different states, spans the whole
row space. The matrices act on the right.

The following bounds use ordinary linear ranks over the reals.
For $1\le i<q$ write
$$
 \begin{aligned}
 U_i&=W_{i-1}+\sum_f W_{i-1}D_f,\\
 p_i&=\dim U_i-\dim W_{i-1}-1,\qquad
 z_i=\dim W_i-\dim U_i ,
 \end{aligned}
$$
summing over the letters. Both numbers are nonnegative.
Indeed $U_i=W_{i-1}$ would imply invariance, impossible in
$F$ by the reset argument. The term $z_i$ counts **fresh
directions** supplied by sets arriving at this step, even
after including every one-letter extension of the previous
space. For $q>0$ we have the identity and bound
$$
\begin{aligned}
 c(S)&\le t+h+q,\\
 r-q&=(\dim W_0-1)+\sum_{i=1}^{q-1}(p_i+z_i)
                     +(r-\dim W_{q-1}).                       \tag{PF1}
\end{aligned}
$$
A generating row outside $F$ either has a collision or its
support contains a pair merging within $h$. Use the actual
witness of the responsible pair in $Y$ and append the word
and, if necessary, the merger. The identity telescopes. For
$q=0$ the first bound still applies.

For a partition, the exact saving required to deduce
$c(S)\le3m-1$ from the first bound is
$$
        (k+1)-q\ \ge\ t+h-2m-g+2.                              \tag{PF2}
$$
Thus a new set arriving one step before the end can do as
much as a second independent starting row. The useful
quantity is its rank **after** all the old continuations have
been included. For instance one can stop at any $i$ with
$W_i\subseteq F$ and use $q\le i+1+r-\dim W_i$.

## A two-sided account and the words carrying the saving

For any $F$ above take the column space $F^\perp$ of its
equations, and put
$$
 N_l=\operatorname{span}\{D_v u:|v|\le l,\ u\in F^\perp\}.
$$
Assume $q>0$. For $0\le i<q$ write
$$
 a_i=\dim W_i-\dim W_{i-1},\quad
 b_i=\dim N_{q-i}-\dim N_{q-i-1},\quad
 d_i=\operatorname{rank}(W_i\times N_{q-i}\longrightarrow
                            \mathbb R)
$$
for the ranks local to this argument, using the evaluation
pairing. Then
$$
 \boxed{\begin{aligned}
  r-q &\ge \sum_{j=0}^i(a_j-1)+
           \sum_{j=i}^{q-1}(b_j-1)-(d_i-1),\\
  r-q &\ge \sum_{j=0}^{q-1}(d_j-1).
 \end{aligned}}                                                \tag{PF3}
$$
Indeed $W_i$ annihilates $N_{q-i-1}$ and $W_{i-1}$ annihilates
$N_{q-i}$. An exit right at $q$ might be supplied by a new
set with a late starting time. Consequently **$d_i$ can be
zero** before that starting time. For this reason the second
inequality alone can lose information. Always
$d_i\le\min(a_i,b_i)$, and
$\dim W_i-d_i+\dim N_{q-i}\le n$, which gives the first
inequality after subtraction of the baseline. The second
also follows by $d_i\le a_i$. The first inequality adds the
forward and backward savings with the actual intersection
charge at the cut. When an earliest exit starts at $t$,
each $d_i\ge1$ by cutting that word, so all the individual
excess ranks in the second bound are then nonnegative.

There is a direct interpretation of the last observation.
Use only words starting at $t$ for the moment. Mark a column
$u$ in a basis of $F^\perp$ on the right. The table of first
exit values $\chi_Y D_w u$ at length $q$, flattened after
$i$ letters, has rank at most $d_i$. Rank one lets us
interchange prefixes and marked suffixes of any two nonzero
entries and keep both nonzero. Thus at most $r-q$ cuts can
fail such free splicing when these words exist. This is the
linear version of [the cut argument](lem-shortest-cuts.md#problem4-shortest-cuts)
on the smaller-defect sets. Its total dimension is $r$, which
can be linear in the defect even when the original pair
bound (CUT2) has quadratic dimension.
