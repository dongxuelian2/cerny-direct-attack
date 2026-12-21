---
id: P-ADD-PASSING-POINT
status: proved
statement: "With P=v⁻¹F as in Theorem IV, ℓ=|v| and ℓ+2n≤j≤B−ℓ, if |S∩w⁻¹P|≤1 for every |w|≤j then for some |u|≤n, Suv∪{p} has size |S|+1 and passes these tests through j−ℓ−2n, where Qv∩F={p}."
requires: [L-INCIDENCE, P-PRICED-INCIDENCE]
---

# Adding a point to an incompressible set

[Route](main-incidence.md) · Uses [L-INCIDENCE](lem-incidence.md), [P-PRICED-INCIDENCE](prop-priced-incidence.md)

For a set $S$ and $h\ge0$, say that $S$ passes the tests through
$h$ if $|S\cap U|\le1$ for every $U\in\mathcal I_h(Q)$.
Call $S$ independent through $h$ if every word of length at most
$h$ acts injectively on $S$. Passing through $h+n$ implies
independence through $h$ by routing a merged state into $P$.
Independence through $h+\ell$ implies passing through $h$.

**Proposition XIII.** If $S$ passes through $j\le B-\ell$ and
$j\ge\ell+2n$, some set of size $|S|+1$ passes through
$j-\ell-2n$. More explicitly, one can take $Su v\cup\{p\}$ with
$|u|\le n$.

*Proof.* The [incidence lemma](lem-incidence.md) gives $|u|\le n$ with
$|S\cap u^{-1}P|\ne1$, necessarily zero. The word $uv$ acts
injectively on $S$, and $p\notin Suv$. If $p$ belongs to
$w^{-1}P$ for $|w|\le j-\ell-2n$, then
$$
              P\subseteq (vwv)^{-1}F\quad\Longrightarrow\quad
                          (vwv)^{-1}F=P
$$
by the antichain. Hence $Suv$ misses this test. All other tests
are passed by lifting through $uv$. $\square$

For a singleton target $P=\{p\}$ with the empty selector, the
construction has a useful description. If no word through $B$
avoids $p$ or merges $p$ with another input, then for a word $w$
of length at most $B$ the set
$$
                   U(w)=\{pt:t\text{ is a suffix of }w\}
$$
lies in $Qw$. Indeed at the complementary prefix the image contains
$p$. Each element of $U(w)$ stays separate from every other point
of $Qw$ under all continuations of length at most $B-|w|$,
by applying the prohibition at its last visit to $p$. In particular
$U(wa)=U(w)a\cup\{p\}$ for a letter $a$, and while the budget
allows it each step preserves its size or increases it by one.

A related transfer uses just one unavoidable state. If every word
of length $\le n-1$ hits $q$ and no word of length $\le B$ merges
$p$ with any other input, then no word of length $\le B-n+1$
merges $q$ with another input. Otherwise route $p$ to that other
input in at most $n-1$ letters. The image still contains $q$,
giving a prohibited merger. For a word $t$ with $n|t|\le B$,
$p$ lies on a cycle of $t$, since a transient point coalesces with
a cycle point under $t^n$. Branching into this cycle remains
possible. For example the map $0\mapsto1,\ 1\mapsto0,\ 2\mapsto0$
keeps the trajectory of $0$ separate from both other trajectories
at every power, although $0$ has two preimages.
