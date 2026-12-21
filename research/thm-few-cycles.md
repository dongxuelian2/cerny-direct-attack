---
id: T-FEW-CYCLES
status: draft
statement: "For fixed 0<η≤1, fixed k or k² log(2k)=o(log log n), and ν from (Z1), a word of length ≤n^(1−η) with ≤k directed cycles in a complete synchronizing DFA would imply rt≤n^(3−ν/1000) for all sufficiently large n. Trees, periods and other letters are unrestricted."
requires: [T-INTEGER-CONE, D-COUNT-EXPONENT]
---

# A power saving for every fixed number of cycles

[Route](main-records.md) · Uses [T-INTEGER-CONE](thm-integer-cone.md), [D-COUNT-EXPONENT](def-count-exponent.md)

**Review status.** This is the fixed-cycle proof draft identified in the source handoff. The proof of the more general [integer-cone estimate](thm-integer-cone.md) uses [common records](lem-first-records.md) and [iteration](lem-record-iteration.md).

<a id="global-few-cycle-power"></a>

**Theorem XLI.** Fix $0<\eta\le1$. For a positive integer $k$ put
$$
  B=100(k+1),\qquad A=B^{k+5},\qquad
  \nu=\frac{\eta}{4A^{k+1}} .                                      \tag{Z1}
$$
For all sufficiently large $n$, if a complete synchronizing
automaton admits a word of length at most $n^{1-\eta}$ with at
most $k$ directed cycles, then
$$
                  \operatorname{rt}\le n^{3-\nu/1000}.             \tag{Z2}
$$
All cycle lengths, trees, other letters and finite alphabets
are allowed. The conclusion holds also along sequences with
$k^2\log(2k)=o(\log\log n)$, using [(Z1)](def-count-exponent.md) at the current $k$.
In this range (Z2) gives $o(n^3)$.

We prove a more general result about averages of transition
matrices. The only earlier ingredients needed are the
[incidence lemma](lem-incidence.md#global-inverse-circuits),
[the single target estimate (K1)](lem-quantitative-fibre.md)
and [the suffix comparison (Q1)](lem-suffix-domination.md#global-suffix-domination).

## Application of [Theorem XLII](thm-integer-cone.md)

## Returning to cycles and the sink component

*Proof of Theorem XLI.* The unique sink component has size
$n'\le n$ and can be reached from the whole automaton in at
most $n(n-1)$ letters. If (Z2) fails, its own reset threshold
is at least $n^{3-\nu/1000}-n^2$. The pair bound therefore gives
$n'\ge n^{1-\nu/1000}$ for large $n$. The same growth
assumption on $k$ holds in size $n'$. The given word restricts
to a transformation whose cycles are among the original ones.
Use the cycle indicators as the $b_i$, padding by zero rows if
needed. Take $p=g^{n'+j}$ with $j$ a sum of independent uniform
residues, one per cycle. Each state reaches its cycle and then
has uniform distribution on it. Each row of $P$ belongs to
the required cone. The word cost is at most
$2n'n^{1-\eta}\le (n')^{2-\eta/2}$ for large $n$, by [(Z1)](def-count-exponent.md).
[Theorem XLII](thm-integer-cone.md) gives a reset of length below
$n^2+(n')^{3-\nu/100}\le n^{3-\nu/1000}$ for large $n$.
This proves (Z2). $\square$

## Proof strategy for arbitrary fixed cycle count

[Theorem XLII](thm-integer-cone.md) assumes a law on
words of length at most $n^{2-\eta/2}$ such that every row of
its expected transition matrix $P$ is a nonnegative combination
of $k$ nonnegative integral rows $b_i$ with entries at most
$n^{\nu/100}$. Here $B=100(k+1)$, $A=B^{k+5}$ and
$\nu=\eta/(4A^{k+1})$. A word with at most $k$ cycles supplies
this law by a power taking all points onto cycles followed by
the sum of independent uniform residues for all periods.
The $b_i$ can then be the cycle indicators. Passing to the
sink component gives exponent $\nu/1000$ in (Z2).

1. Under failure of the desired bound, [estimate (K1)](lem-quantitative-fibre.md)
   gives a mass $n$ row $x$ and a target $F$ with nearly
   constant readings on all words through $5N_0$, with
   $N_0=\lceil n^{2-\nu}\rceil$. Write
   $u_w=M_w\mathbf1_F^{\mathsf T}$ and $c_i(w)=b_i u_w$.
   Choose a gap $(n^{p_0},n^b]$ among the $k$ maxima of
   $c_i(w)$ through $N_0$. Let $H$ be the union of supports
   of the small rows. Every test reads few points of $H$.
   Every $xM_sP$ for $|s|\le N=\lceil n^{2-\theta}\rceil$,
   $\theta=Bp_0$, places little mass outside $H$ by pairing
   with the maximizing columns for the other rows.
2. [Recording first visits](lem-first-records.md#global-record-transport)
   gives a word $v_0$ during which every starting point visits
   $H$ at a marking time. Apply [(Q1)](lem-suffix-domination.md) to the current unmarked
   points and append the law of $P$. One suffix reduces their
   number by a factor at most $n^{-b/2}$. At each marking time
   record the full vector of $b_i$ counts of each group
   newly arriving together. The groups partition the inputs.
   Carry the records all the way to the end of $v_0$. Formula
   [(Z10)](lem-first-records.md) bounds the number read by any continuation, counting
   records separately even after a later merger.
3. A further use of [(Q1)](lem-suffix-domination.md), starting from $(\sum b_i)M_{v_0}$,
   gives one law of suffixes $v$ ending in an independent draw
   for $P$. For every fixed continuation $w$, [(Z11)](lem-first-records.md) bounds
   the mean total count of $v_0vw$ by $n^{\theta+\nu/20}$.
   This statement is about the same law for all $w$.
4. [Lemma XLIII](lem-fit-counts.md#global-count-adjustment) is the
   arithmetic step. Fit $\beta\cdot c=1$ exactly on small
   counts by integer minors and projection onto a nonnegative
   solution polytope. Every coordinate positive in some solution
   has a witness of size at least $1/(k!K^k)$. This controls
   that coordinate of every count in the augmented span.
   On the remaining coordinates the correction has one sign.
   As a result [(Z5)](lem-fit-counts.md) bounds the change on **every part of a
   count**, even when the full count has large coordinates.
5. [The iteration](lem-record-iteration.md#global-record-iteration) assigns
   each record $p$ the corrected mass $\beta^*\cdot p$ if its
   change is small and its original mass otherwise. Every test
   below the threshold becomes exact. On a larger test the
   change is bounded by the number of records read times the
   cutoff. Averaging multiplies this error by the probability
   of a large test. The final independent $P$ returns the
   corrected row to the original cone. Equation [(Z14)](lem-record-iteration.md) is the
   main inequality.
6. The first round uses the gap in the maxima, and the later
   rounds use two consecutive thresholds with equal augmented
   count span. The error decreases by a factor at most
   $n^{-\theta}$ per later round. At error $n^{-k-4}$ the
   integer minors force an exact constant reading through
   length $n$. This contradicts the
   [incidence lemma](lem-incidence.md#global-inverse-circuits).
