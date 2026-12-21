---
id: T-CYCLE-DENSITIES
status: proved
statement: "For strongly connected cubic delay with a bounded-length word of fixed cycle count and (N1), the attainable cycle density exponents a_i of (Q2) satisfy ∑a_i≥1 and at least two are zero. Each row basis of count differences through n on fixed indices also has exponent sum ≥1."
requires: [T-MOVING-LEVELS, L-SUFFIX-DOMINATION, T-THREE-DIRECTED-CYCLES]
---

# How much mass can reach each cycle?

[Route](main-phases.md) · Uses [T-MOVING-LEVELS](thm-moving-levels.md), [L-SUFFIX-DOMINATION](lem-suffix-domination.md), [T-THREE-DIRECTED-CYCLES](thm-three-directed-cycles.md)

<a id="global-density-split"></a>

Keep the setup of [Theorem XXVI](thm-moving-levels.md) with fixed $k$, a word $g$ of
bounded length, cycles $X_i$ of lengths $l_i$, and [(N1)](thm-moving-levels.md).
Use $C$ for the cyclic points, $U=U_F$ for one target and
$u_w=b_{w^{-1}U}|_C$. Write
$$
              R_i(t)=\max_{|w|\le t} \frac{yw(X_i)}{l_i}.
$$
These numbers lie between $1/n$ and a constant for $n\le t\le n^2$.
For the lower bound route an atom of mass at least one into
$X_i$. For the upper bound use [(N1)](thm-moving-levels.md) after routing any atom
into $U$. Pass to limits of $-\log R_i(cn^2)/\log n$ for every
$i$ and every positive rational $c\le1$. Each limit is
nonincreasing in $c$. Let $a_i$ be its limit as $c$ decreases
to zero, and put
$$
                   I_0=\{i:a_i=0\},\qquad J_0=\{i:a_i>0\}.
$$
The row $y$ has mass $n$ on $C$, so $I_0$ is nonempty after
passing to a subsequence fixing an index of mass at least $n/k$.
The sets here measure attainable densities over quadratic windows.
The sets $I,J$ of [Theorem XXX](thm-three-directed-cycles.md) use one-point inverse counts
over shorter windows.

For each $\eta>0$ choose a fixed $c>0$ small enough that for
large $n$ and all $i$,
$$
            R_i(c n^2)\ge n^{-a_i-\eta},\qquad
            R_i(2c n^2)\le n^{-a_i+\eta}.                           \tag{Q2}
$$
Follow a word attaining the first maximum by an averaging power
of $g$. The result on $X_i$ is uniform with that density. Thus
for all $|w|\le c n^2/2$ we have
$$
                   |X_i\cap w^{-1}U|\le O(n^{a_i+\eta}),           \tag{Q3}
$$
by [(N1)](thm-moving-levels.md). The same bound holds for the number of inputs from
$X_i$ sent to a single prescribed state, by one extra route.
All exponents $a_i+o(1)$ in upper bounds below mean that each
fixed positive tolerance can be used for all sufficiently
large $n$. In particular (Q3) has that form over every
specified $o(n^2)$ window.

**Theorem XXXII.** Under positive cubic delay the following
necessary conditions hold.
$$
                  \sum_i a_i\ge1,\qquad |I_0|\ge2 .                 \tag{Q4}
$$
More precisely, for any row basis of the matrix of cycle-count
differences on tests of length at most $n$, the sum of $a_i$ on
its indices is at least one, on any subsequence with that basis
of indices fixed.

*Proof of the sum bound.* Choose a column basis of the same
matrix and solve for the vector of lengths on that square
minor. By the [incidence lemma](lem-incidence.md) this expresses the full length
vector. Cramer's rule and (Q3) bound the coefficients by
$O(n^{1+\sum_{i\in B} a_i+o(1)})$ on a row basis $B$.
Pairing with the density row gives $n$ on the length vector
and $O(1/n)$ per difference by [(N1)](thm-moving-levels.md), proving the assertion.
In fact expanding the replaced column gives the more precise
necessary inequality
$$
     \max_{j\in B}\left(\frac{\log l_j}{\log n}
                         +\sum_{i\in B\setminus\{j\}}a_i\right)
                              \ge 2-o(1).                           \tag{Q5}
$$

## A simultaneous estimate for the exceptional cycles

For any fixed $0<\theta<1$ and any nonnegative input row $z$,
there is a word $v$ of length $O(n^{2-\theta})$ preserving $C$
such that
$$
      zv(X_i)\le |z|\,l_i\,n^{-1+\theta-a_i+o(1)}
                              \qquad(1\le i\le k).                  \tag{Q6}
$$
Indeed use [(Q1)](lem-suffix-domination.md) with $T=\lfloor n^{1-\theta}\rfloor$ and append
$g^n$ to both laws. Apply (Q2) to $ug^n$ and choose one suffix
for the fixed number of columns. Constants can be absorbed into
the exponent tolerance.

*Proof of the second part of (Q4).* Suppose $I_0$ consists
of a single cycle $H$. Then $|H|=\Omega(n)$, and $U$ contains
at least one point of $H$, since $|U\cap C|=O(1)$ and all
other densities of $y$ tend to zero. Take
$\theta=\min_{i\in J_0} a_i/3$, $z=\mathbf1_C$ in (Q6).
This gives [(P4)](thm-three-directed-cycles.md) with $\epsilon=\theta$. The integer product
argument following [(P4)](thm-three-directed-cycles.md) applies directly. Its coefficients
are bounded since the density on $H$ is bounded below.
This proves the second assertion. $\square$

## Transport and repeated cancellation

The [suffix comparison](lem-suffix-domination.md#global-suffix-domination) works
on **every** strongly connected complete automaton. For any two
nonnegative rows $|y|=n$, $|z|=B$ and $1\le T\le n$, it gives
coupled words $v,u$ of length at most $T(n-1)$ with $v$ a suffix
of $u$ and
$$
                        \mathbb E zv\le(2B/T)\mathbb E yu
$$
coordinate by coordinate. At step $i$ remove mass
$(1-1/n)^{i-1}$ from a largest remaining atom, route it to
the law $z/B$ and transport the remaining row by the same
averaged transition. At the end, each removed part contributes
a copy of $z$ moved by a suffix, with its known scalar multiplier.
A single suffix works for a fixed finite list of nonnegative
tests at the cost of the list size. For all tests simultaneously
the comparison holds in expectation.

For a bounded number of cycles, use [the density split](#global-density-split).
Let $l_i=|X_i|$ and define $a_i$ by the limiting exponent of
the maximum density $yw(X_i)/l_i$ attainable in $c n^2$
letters, first letting $n$ increase and then $c$ decrease to
zero. The density scale is $n^{-a_i}$ with $0\le a_i\le1$.
Set $I_0=\{i:a_i=0\}$, $J_0=\{i:a_i>0\}$, $a_*=\min_{J_0}a_i$,
$H=\bigcup_{I_0}X_i$, $L=\bigcup_{J_0}X_i$.
These sets use a different time scale from $I,J$ in [Theorem XXX](thm-three-directed-cycles.md).

* On every specified subquadratic window, the number of hits
  on $X_i$ of any inverse test is at most $n^{a_i+o(1)}$.
  Route mass to the cycle and average it over rotations before
  applying the test. The suffix comparison gives (Q6), one
  $C$-preserving word $v$ of length $O(n^{2-\theta})$ with
  $|z|v(X_i)\le \|z\|_1 l_i n^{-1+\theta-a_i+o(1)}$ for every
  $i$. Here $|z|$ means the entrywise absolute value for a signed
  row. The word can depend on that row.
* Theorem XXXII forces $\sum_{i\in B}a_i\ge1$ on every row
  basis $B$ of the matrix of count differences, and $|I_0|\ge2$.
  [Theorem XXXIII](thm-weighted-cancellation.md#global-weighted-cancellation)
  excludes full rank on $I_0$ on tests with a power saving in
  every $J_0$ count. It also excludes full rank through $n$
  if $\sum_{J_0} l_i n^{-a_i}\le n^{1/2-\eta}$ for fixed
  $\eta>0$.
* [Theorem XXXV](thm-phase-mass.md) forces
  $y(L)\ge n^\eta$ for some $\eta>0$, hence $|J_0|\ge2$.
  With subpower residual mass, (Q6) moves it, up to polynomially
  small error, to cycles of length $n^{1-o(1)}$ in $H$.
  Group periods whose gcd has exponent one. A shift by a random
  multiple of the group lcm isolates the reading of that group.
  Integer combinations of the fixed densities that are
  polynomially small are imposed as exact relations by Lemma
  XXXIV. For each group only $n^{o(1)}$ residues survive this
  step. Positivity allows truncation before summing over the
  period. Equation [(R7)](thm-phase-mass.md) then makes the exact mean a linear
  combination of the count rows, contradicting incidence.
