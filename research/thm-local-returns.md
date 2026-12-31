---
id: T-LOCAL-RETURNS
status: proved
statement: "In a synchronizing n-state DFA put J=1+⌊log₂ m⌋ and H(b,t)=min(b^(1/3)t^(2/3)J³,b^(1/4)t^(3/4)J^(5/4)). For a rank-m word of length L with words through b≥1 permuting its image or kernel classes transitively on one side, m≥2, rt=O(m(n+L)+m²H(b,n+L+bm)). Separately let rooted B permute m≥2 parts transitively with a section of cost L as in L-PART-IMPLICATIONS. If a nonempty B-closed set omits s states and one of its fibres collapses under a B-word through g≥1, rt=O(m(s²+n+mgJ)+m²H(1,n+L)). Transitive permutation letters or a rooted complete multipartite restriction with parts of size ≤2 give rt=O(n^(8/3)(log n)³)."
requires: [D-DELETION-KERNELS, L-LOCAL-RATE, L-PERMUTATION-EXTENSION, L-PERMUTATION-SWEEP, T-TRANSITIVE-RETURNS, L-PART-IMPLICATIONS, T-ROOTED-DOUBLE, C-ROOTED-RETURNS]
---

# Subcubic reset using displacements at several scales

[Map](main-deletion.md) · Uses [D-DELETION-KERNELS](def-deletion-kernels.md),
[L-LOCAL-RATE](lem-local-rate.md),
[L-PERMUTATION-EXTENSION](lem-permutation-extension.md),
[L-PERMUTATION-SWEEP](lem-permutation-sweep.md),
[T-TRANSITIVE-RETURNS](thm-transitive-returns.md),
[L-PART-IMPLICATIONS](lem-part-implications.md),
[T-ROOTED-DOUBLE](thm-rooted-double.md) and
[C-ROOTED-RETURNS](cor-rooted-returns.md)

We give the rate substitution in both proofs. One action has
returns defined on the entire label set. In the other, expensive
steps can depend on the input pair. The distance calculation
needs only paths on pairs. The extension calculation differs
between the two actions.

## Distances at the label scale

In the first case take the weighted automaton of the transitive
returns theorem. The chosen permutation generators cost $b$, and
the returns with prefixes through length $n-1$ cost $a=n-1+L$.
Set $E=ma$.

In the second case take the weighted paths of the two-point
theorem with $b=1$, $a=L+3(n-1)$ and $E=m(s^2+n+mg\log m)$.
The [section argument](lem-part-implications.md#from-a-section-to-paths-on-pairs)
ensures all pair costs are finite at this price. Once the
paths exist, the routing and single-fibre collapse in that
theorem apply unchanged. Its size restriction was used only
to construct the section. The set $T$ contains the sink of
$B$ by closure and rootedness.

Write $\mu$ for the minimum cost to equality, $D=\max\mu$ and
$C=a+bm$. In both cases the first reset construction gives
$$
 \operatorname{rt}=O(E+mD).                              \tag{1}
$$
A shortest path from cost $D$ visits costs decreasing to zero
in steps of at most $\max(a,b)$. Select costs from zero upwards,
taking the first one at least $64bm$ above the last selection.
The number $K$ satisfies $D\le K(64bm+\max(a,b))$.

The array $\mu/b$ is symmetric, drops by at most one for each
chosen permutation generator, and has $K$ values separated by
at least $64m$. Apply the local rate lemma on $m$ labels with
$$
 p=m/K=O(mC/D),\quad J=1+\lfloor\log_2 m\rfloor,\quad
 F=\min(p^2J^8,p^3J^4+p^2J^6).
$$
For every row there is a word through $m$ generators giving
squared displacement per generator at least $c/F$ times the
squared range. For centered rows this is at least $c/(mF)$
times the squared norm.

## Cost of strict extension

In the first case the nonzero change in the transitive returns
proof uses a single return of cost $a$. The centered rate and
the integer sign argument give a further $O(mF\log m)$
permutation generators at cost $b$ each for strict extension.
Indeed the word budget $m$ in that argument adds only $O(m)$
generators per extension. The lift costs one extra copy of $w$
in total. Hence
$$
 \operatorname{rt}=O(E+bm^2FJ).                         \tag{2}
$$

In the second case use the full range rate first. By the sweep
lemma, after routing to $T$ the simultaneous collapse costs
$O(m+m(g+F)\log m)$. The total length of a minimum word is thus
$O(s^2+m+m(g+F)\log m)$. Use this word once per extension as in
the two-point theorem. The centered rate supplies the subsequent
sign change in $O(mF\log m)$ generators at unit price. This
proves (2) for this case as well.

## Balancing

Take $R$ to be the positive part of $\operatorname{rt}-c_0 E$
for a sufficiently large absolute constant $c_0$.
For the bound $F\le p^2J^8$, equations (1) and (2) give
$$
 R=O(mD),\qquad R=O(bm^4 C^2 J^9/D^2).
$$
Here $D>0$ since $m\ge2$. Multiplying the second estimate
by two copies of the first gives
$$
 R=O(m^2 b^{1/3}C^{2/3}J^3).
$$
For the alternative $F\le p^3J^4+p^2J^6$ one gets
$$
 R=O(mD),\qquad
 R=O\!\left(
   \frac{b m^5 C^3 J^5}{D^3}+
   \frac{b m^4 C^2 J^7}{D^2}
 \right).
$$
If the first term is larger, multiply its bound by three copies
of $O(mD)$ and take the fourth root. Otherwise take two copies
and a cube root with the second term. This gives
$$
 R=O\!\left(m^2 b^{1/4} C^{3/4} J^{5/4}
          +m^2 b^{1/3} C^{2/3} J^{7/3}\right).
$$
The ratio of the second expression to the first is at most
$(J^{13}/m)^{1/12}$, bounded absolutely since $C\ge bm$.
In the second case $C=O(a)$ since $m\le n$ and $b=1$.
This proves both bounds.

## Consequences

* For transitive permutation letters take the empty word, $m=n$
  and $b=1$. The bound is $O(n^{8/3}(\log n)^3)$ with
  arbitrary singular letters. The
  [diameter estimate](thm-transitive-subcubic.md) is also available.
* A rooted $B$ with complete multipartite kernel graph and parts
  of size at most two has $g=1$, $s=0$ and $L\le2n$ in the second case.
  The same bound follows even when the shortest minimum word has
  [quadratic length](ex-rooted-sweep.md). If only the parts inside
  its sink have size at most two, add $O(m(n-|K|)^2)$ as in the
  two-point theorem.
* For bounded $b$ the first case is subcubic for
  $L=o(n^{3/2}/(\log n)^{9/2})$. For $L=O(n)$ it suffices
  that $b=o(n^{1/3}/(\log n)^3)$. The second case is
  subcubic for $s=o(n)$, $g=o(n/\log n)$ and
  $L=o(n^{3/2}/(\log n)^{9/2})$. This covers the two-point
  criterion with $L=2(g+n-1)+\ell$ and also the
  [conflict graph criterion](thm-part-conflicts.md) for larger parts.
* In particular, under $\operatorname{rt}\ge\varepsilon n^3$,
  every minimum word of every rooted multipartite restriction
  of minimum rank at least two has length
  $\Omega_\varepsilon(n^{3/2}/(\log n)^{9/2})$ by the first case
  on its kernel classes. For a general rooted restriction and a
  minimum word of rank at least two the [sink access argument](cor-rooted-returns.md)
  uses $b=L+d+1$, with $d$ the maximum distance from its image
  to any sink point. Then $a+bm=O(bn)$, so
  $L+d+1=\Omega_\varepsilon(n^{1/3}/(\log n)^3)$.

All powers and logarithms in the proof concern the number of
labels and the costs of original words. Neither the group order
nor a positive length for an inverse permutation enters the lift.
