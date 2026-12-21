---
id: T-FORWARD-ERASURE
status: proved
statement: "Under (AA13) through B on a strongly connected synchronizing DFA, |Qv|≥2, X=Qz, E⊆X and |z|+|E|(|v|+n−1)+n+|v|≤B, inverse tests of P=v⁻¹{p} on X avoiding E have an inconsistent count-one certificate over any field with one prefix of length ≤|E|(|v|+n−1) and tails of length ≤n."
requires: [R-QUADRATIC-PROTECTION, L-INCIDENCE]
---

# Deleting prescribed inputs from all tests of a certificate

[Route](main-selectors.md) · Uses [R-QUADRATIC-PROTECTION](cor-quadratic-protection.md), [L-INCIDENCE](lem-incidence.md)

<a id="global-forward-erasure"></a>

The prefix argument [(I4)](prop-column-elimination.md) removes intersecting tests after
passing to a smaller image. There is a second operation in
the other word order. It produces a relation on the original
ground set and all its tests avoid the prescribed inputs.

**Theorem LII.** Suppose $P=v^{-1}\{p\}$, $|Qv|\ge2$, and [(AA13)](cor-quadratic-protection.md) holds
through $B$ on a strongly connected synchronizing automaton.
Let $X=Qz$ and $E\subseteq X$. Suppose
$$
                |z|+|E|(|v|+n-1)+n+|v|\le B.                       \tag{AC1}
$$
Then over every field the equations
$$
          a(U)=1,\qquad U=X\cap w^{-1}P,\qquad U\cap E=\varnothing,
                    \quad |w|\le |E|(|v|+n-1)+n                   \tag{AC2}
$$
are inconsistent. One can take all words of a witnessing
certificate to have a common prefix $d$ of length at most
$|E|(|v|+n-1)$ and subsequent lengths at most $n$.

*Proof.* Successively route the current position of each member
of $E$ into $P$ within $n-1$ letters and apply $v$. Call the
resulting word $d$. At its own cut each routed input occupies $p$
in an image contained in $Qv$. By the second part of [(AA13)](cor-quadratic-protection.md) it
stays separate from all other positions present at that cut
during the rest of $d$ and any continuation of length $n+|v|$.
In particular a test $Xd\cap t^{-1}P$ with $|t|\le n$ meeting
$Ed$ is a singleton. Indeed any two distinct members would
coalesce under $tv$. The argument uses positions in $Xd$ and allows input
coincidences before the routing cuts.

By the first part of [(AA13)](cor-quadratic-protection.md) all these tests on $Xd$ are
nonempty. The [incidence lemma](lem-incidence.md) supplies a certificate there
for the target $P$, which is proper since $|Qv|\ge2$. Every test through a point of
$Ed$ is the same singleton at that point. Its coefficient
in a relation among distinct columns must vanish. Thus all
members of the certificate miss $Ed$. Pull back along the
surjection $X\to Xd$ given by $d$. The relation and its
coefficient sum are preserved, and all pulled back sets
miss $E$. This proves (AC2). $\square$

In particular in the setting of [(AA15)](thm-polynomial-relation.md) one can delete any
$n^{\xi/2}$ input points on an image with $|z|\le B/8$ and
still find an inconsistent relation using tests of length
at most $B/8$. All these relations have more than $n^{\xi/2}$
members. If $B=\Omega(n^2)$ and $|v|=O(n)$, both lower
bounds are linear. Equivalently, for any row $a$ on $X$,
over any field, the tests where $a(U)\ne1$ have transversal
number greater than the permitted deletion size. Take the
same length cutoff as in (AC2) for that deletion size.

## Rounding a row outside a prescribed exception

For example, suppose $B=\Omega(n^2)$, $|v|=O(n)$, $|z|=o(n^2)$,
and a nonnegative row $y$ on $X$ satisfies $y(U)=1+o(1)$
uniformly on tests of any prescribed subquadratic length.
Suppose outside $E$ with $|E|=o(n)$ all its positive entries
are within uniform $o(1)$ of a fixed finite set of positive
numbers. This is impossible. Use (AC2) for $E$. Each such
test has bounded size on the positive support of $y$, so
rounding those entries to the finite set changes its value
by $o(1)$. The rounded values belong to a fixed finite set
and hence equal one exactly, contradicting (AC2). In this
application the exceptional coordinates can carry arbitrary
weights.
