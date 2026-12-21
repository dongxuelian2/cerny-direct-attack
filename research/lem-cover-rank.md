---
id: L-COVER-RANK
status: proved
statement: "For any v-vertex graph with fractional clique-cover optimum D and an extreme optimum supported on ρ columns, the optimal packing face has affine dimension ≤v−ρ. If no integral cover costs D, then ρ−D≥5/2."
requires: [L-FRACTIONAL-CLIQUES]
---

# A sharp rank cost for fractional clique covers

[Route](main-arrivals.md) · Uses [L-FRACTIONAL-CLIQUES](lem-fractional-cliques.md)

<a id="problem4-cover-rank-gap"></a>

For a graph on $v$ vertices let $D$ be the maximum mass in its
clique polytope, equivalently the minimum cost of a fractional
clique cover by finite linear programming duality. Let $b$ be
the affine dimension of the maximizing face. Choose an extreme
optimal cover and let $\rho$ count its positive columns. Then
$$
                    b\le v-\rho,\qquad \rho\ge D.                 \tag{RG1}
$$
If the graph has **no integral cover of cost $D$**, then
$$
              \rho-D\ge \tfrac52,\qquad b\le v-D-\tfrac52.       \tag{RG2}
$$
More precisely, $\rho-D<3$ under this hypothesis forces exactly
five fractional columns, all of weight $1/2$, with every remaining
positive column of weight one.

**Proof.** Each positive weight is at most one. The positive
columns are linearly independent even after restriction to vertices
covered with total weight exactly one. Otherwise a small perturbation
of either sign on the support preserves all cover constraints,
contradicting extremality. Every positive column gives a tight
clique equation on the whole maximizing face. This proves (RG1).

Suppose $\rho-D<3$ and keep the unit columns. Every vertex they
miss belongs to at least two fractional columns. If there are at
most three fractional columns all such vertices form a clique,
since any two share a column. Covering them with that clique
would give an integral optimum (or a cheaper cover). Hence there
are at least four fractional columns.

Any four of them must have total weight at least two. Otherwise
round every other positive column up to one. All vertices still
uncovered then receive at least one unit of original weight from
these four. Any two therefore share a column, and one clique
finishes the cover at cost at most $\rho-3<D$. It follows that
a tight vertex meeting fractional columns meets exactly two.
Indeed three fractional weights summing to at most one, together
with any fourth fractional weight, would have total below two.

The tight equations on fractional columns consequently read
$y_i+y_j=1$. They have full column rank as proved above, and
the constant half vector solves them. Each connected component
of this equation graph contains an odd cycle, since alternating
signs on a bipartite component give a kernel vector. There are
four or five fractional columns since each contributes $1/2$
to $\rho-D$. Four give an integral cover of the same cost:
keep one of the four cliques at unit weight, and vertices missed
by it and the original unit columns form a clique using at least
two of the other three labels. This leaves precisely five.

The five-cycle attains equality: use all five edges at half
weight and put half a unit on every vertex. Both costs are
$5/2$, and the tight edge equations have rank five.
For integral $D$ with an integrality gap, (RG2) costs at least
three whole dimensions. For $D\notin\frac12\mathbb Z$ the
inequality $\rho-D\ge3$ holds as well.

**Consequences for arbitrary defect.** For $t<c(S)$,
$b_t\le |U_t|-\lceil\gamma_t\rceil$. Since $\gamma_0=s$
and $b_0=0$, strict prefix growth implies
$$
                 c(S)>m+1\ \Longrightarrow\ \gamma_{m+1}>s.
                                                                    \tag{RG3}
$$
Dually $\beta_h=s$ implies $c(S)\le h+m+1$, improving to
$h+m-2$ if the graph lacks a partition into $s$ cliques.
Indeed any integral cover can be trimmed to a partition, and
$\chi_S$ is feasible until compression. Apply (RG1) or (RG2)
and the dimension bound at equal mass in (BR3), with $t=0$.
Thus every instance with $c(S)\ge3m$ for $m\ge2$ must satisfy
$$
                         \beta_{2m-2}\ge\gamma_{m+1}>s.            \tag{RG4}
$$
A plateau at a common nonintegral mass $M>s$ in (BR3) costs at
most $n-\lceil M+5/2\rceil-b_t+1$ further letters. This saves
at least three letters relative to the budget $m+1$.

The two-block family illustrates why the strict gain in (RG3)
is useful even if (RF2) applies only much later. Write $k=m-1$
in that family. Already by time $k+2$ all pairs in
$P\cup Y\cup\{z\}$ have appeared. The word $a^k$ supplies all
of $P\cup Y$, the next rotation supplies $z$ with $P$ and
$y_2,\ldots,y_k$, and $a^{k+1}b$ supplies $y_1,z$.
Hence $\gamma_{m+1}\ge s+1$, while the first restoration takes
$2m-1$ letters. Here the early compatible set itself has
compression time $2k+1$ by (LC5). Charging that full time gives
$3m$, exactly one letter above the optimum. This locates a
one-letter loss even for this stronger choice of induction step.
The [later compatible set argument](thm-paid-flag.md#problem4-paid-flag)
recovers exactly that letter on this family.
