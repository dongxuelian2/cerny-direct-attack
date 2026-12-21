---
id: L-SUFFIX-DOMINATION
status: proved
statement: "In a strongly connected DFA, for nonnegative y,z of masses n,B>0 and 1≤T≤n, a law on u of length ≤T(n−1) and a random suffix v of length ≤(T−1)(n−1) satisfy E zv≤B E yu/[n(1−(1−1/n)^T)]≤(2B/T) E yu coordinatewise."
requires: [D-ACTIONS]
---

# Comparing two initial rows by a distribution of suffixes

[Route](main-phases.md) · Uses [D-ACTIONS](def-actions.md)

<a id="global-suffix-domination"></a>

The following comparison works on any strongly connected complete
automaton. It needs neither synchronization nor a cycle assumption.

**Lemma XXXI.** Let $y,z$ be nonnegative rows, with $|y|=n$
and $0<|z|=B$. For $1\le T\le n$ there are laws on words $v,u$
of lengths at most $(T-1)(n-1)$ and $T(n-1)$, respectively, with
the coordinatewise inequality
$$
        \mathbb E\,zv\ \le\
         \frac{B}{\,n(1-(1-1/n)^T)\,}\mathbb E\,yu
                       \ \le\ \frac{2B}{T}\mathbb E\,yu .           \tag{Q1}
$$
One can let $v$ be a random suffix of $u$. The laws work for
every nonnegative test column simultaneously.

*Proof.* Start with the unused row $y$. At step $i$ take a
point of largest unused mass. Remove mass
$b_i=(1-1/n)^{i-1}$ there, which is possible since the
remaining total before the removal is $n b_i$. For every target
$q$ choose a word of length at most $n-1$ sending the point
to $q$. Let $P_i$ be the average of the associated transition
matrices with target probabilities $z(q)/B$. Apply $P_i$ to
the unused row after removal. The next unused row is defined
by this deterministic average, so all $P_i$ are fixed before
sampling any word.

Transporting the removed parts as well gives
$$
           yP_1\cdots P_T\ \ge\
                 \sum_{i=1}^T(b_i/B)\,zP_{i+1}\cdots P_T .
$$
Choose the $T$ words independently and choose the suffix after
step $i$ with probability proportional to $b_i$. Summing the
geometric progression proves (Q1), using
$1-(1-1/n)^T\ge T/(2n)$ in the stated range. $\square$

For example, if $y$ satisfies [(N1)](thm-moving-levels.md), for $T=o(n)$ and all
$|w|\le n$ we have
$$
            \mathbb E\,zvw(U_F)
                \le (2B/T)\big(m+O((Tn+D+1)/n^2)\big).
$$
For $B=o(n)$ take $B=o(T)$ as well. The expectation is then
$o(1)$ uniformly over all the tests. For a finite list of
nonnegative columns $b_i$ an individual word $v$ can be selected
with $zv b_i$ at most the number of columns times their respective
bounds, by minimizing the sum of ratios and treating zero bounds
as exact equalities. In particular the statement for laws and the
statement for individual words have different dependence on the
number of tests.

**Finite control.** [Coverage and reproduced counts](calc-count-transport.md) · [check_count_transport.py](../scripts/direct_attack/check_count_transport.py)
