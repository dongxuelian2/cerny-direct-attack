---
id: P-FIBRE-SEPARATORS
status: proved
statement: "Under the selector and antichain hypotheses take P=v⁻¹F, X=Qz and J=⌊(B−|z|−n−|v|)/(|v|+n−1)⌋≥0. Join points of X lying together in w⁻¹P for some |w|≤n. After ≤J vertex deletions W a component of size ≥2+2(J−|W|) remains. The original family contains ⌊J/3⌋+1 disjoint triples."
requires: [P-COLUMN-ELIMINATION, L-INCIDENCE]
---

# Separators in the graph of a single fibre

[Route](main-incidence.md) · Uses [P-COLUMN-ELIMINATION](prop-column-elimination.md), [L-INCIDENCE](lem-incidence.md)

<a id="global-inverse-separators"></a>

Retain the nonempty antichain through $B$, the selector $v$ and
$P=v^{-1}F$. We have $P\subsetneq Q$, since an inverse equal to
$Q$ would strictly contain $F$. Put $h_0=n+\ell$ and
$$
    J=\left\lfloor\frac{B-|z|-h_0}{b}\right\rfloor\ge0 .
$$
On $X=Qz$ form the graph $G$ joining two points in a common member
of $\mathcal H_n(X,P)$. Every edge merges in at most $h_0$ letters,
since a word $w$ sending both endpoints into $P$ can be followed by
$v$. Equations [(I1)](lem-incidence.md) for this particular family are inconsistent
by the [incidence lemma](lem-incidence.md). Every set in the family belongs to
$\mathcal H_{h_0}(X,F)$.

**Proposition III.** For each $W\subseteq X$ with $|W|\le J$,
$G-W$ has a connected component of size at least
$2+2(J-|W|)$. Moreover $G$ contains at least
$\lfloor J/3\rfloor+1$ vertex-disjoint triples, each contained in
a member of $\mathcal H_n(X,P)$.

*Proof.* Process the points of $W$ in any order. Skip absent points.
For a present point use the prefix of [Proposition II](prop-column-elimination.md) with the current
suffix and $h=h_0$. It keeps the point and excludes all its current
neighbours. Subsequent images are nested. At the end, for $Y=Qz'$
we have $Y\subseteq X$ and $|z'|\le|z|+b|W|$. Every remaining point
of $W$ is isolated in $G[Y]$.

Take a smallest certificate for $\mathcal H_n(Y,P)$. These columns
belong to $\mathcal H_{h_0}(Y,F)$, so [(I4)](prop-column-elimination.md) bounds its size from
below by $3+2(J-|W|)$. Its rank is one less. Its union belongs to
one component of $G[Y]$, by connectedness of the intersection graph.
That component has at least as many points as the rank and avoids
$W$. For the last assertion take a maximal disjoint family of the
indicated triples. If their union has size at most $J$, process it
as above. Every member of $\mathcal H_n(Y,P)$ now has size at most
two. The antichain follows by pulling a strict inclusion back by
$z'$ to a strict inclusion on $Q$. Assigning weight one to isolated
singletons and $1/2$ to the other vertices solves [(I1)](lem-incidence.md), a contradiction.
$\square$
