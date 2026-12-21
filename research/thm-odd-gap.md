---
id: T-ODD-GAP
status: proved
statement: "If U_t=Q, t<c(S), α(G_t)=s and exactly 2m−1 vertices are nonisolated, the maximum clique-polytope mass γ_t is s or s+1/2, even with triangles."
requires: [L-TWO-SIDED, L-COVER-RANK]
---

# An exact fractional gap on odd support, allowing triangles

[Route](main-budgets.md) · Uses [L-TWO-SIDED](lem-two-sided.md), [L-COVER-RANK](lem-cover-rank.md)

<a id="problem4-odd-support-gap"></a>

Suppose $U_t=Q$, $t<c(S)$, $\alpha(G_t)=s$ and $G_t$ has
$2m-1$ nonisolated vertices. Then
$$
                 \boxed{\gamma_t\in\{s,s+1/2\}.}                 \tag{OG1}
$$
In the first case there is a partition into $s$ cliques. In
the second case one can successively remove independent sets
with equally many neighbours, together with their neighbours,
until the remaining graph is triangle-free. This conclusion
uses the witnesses for **all nonedges**. It applies even when
$G_t$ itself has triangles and no suffix cover is given.

Here is the underlying graph theorem. Let $D$ have no isolates,
$2k+1$ vertices, independence number $k$, and a family of independent
$k$-sets called rows witnessing every vertex and every nonedge.
Every vertex is omitted by some row since it has a neighbour.
For the application take $D=G_t[X]$ and restrict the ordinary
rows to $X$, so $k=m-1$. We prove the following alternative.

* There is a partition into $k$ cliques.
* There are disjoint edges met exactly once by every row, whose
  removal (deleting their endpoints) leaves a triangle-free graph.
  When every nonempty independent set has strictly more neighbours
  than members, $D$ itself is triangle-free in this alternative.

We first prove the alternative, then extract the mass from the
way the reduction works. Work with no isolates. As in (ID2)
every independent set has at least as many neighbours as members.
If a nonempty independent set $A$ has equality, match it to
$N(A)$. The vertices left over have independence number $k-|A|$,
since one can adjoin $A$ to any independent set there and the
matching costs at most $|A|$ positions of each row. Each row
therefore meets each matched pair once. The projected rows
witness all vertices and nonedges of the remaining graph.
It has no isolates, since a new isolate would occur in every
projected row, hence in every original row despite having an
original neighbour. Iterate, or apply induction on the order.
A partition found on the remainder extends by the matching.

Suppose now that expansion is strict. The triangle-free case
already gives the second alternative with no edges removed.
Otherwise let $x,y,z$ form a triangle, and choose a row $I$
containing $z$. Write $C=V(D)\setminus I$. If $I\setminus\{z\}$
matches into $C\setminus\{x,y\}$ we have a partition by the
triangle and $k-1$ edges. If Hall's condition fails, strict
expansion gives a nonempty $A\subseteq I\setminus\{z\}$ with
$$
                L=N(A),\qquad |L|=|A|+1,\qquad x,y\in L.         \tag{OG2}
$$
Indeed deleting two neighbours must have reduced the count
below $|A|$. Put $R=V(D)\setminus(A\cup L)$. There is a perfect
matching on $R$ from $I\setminus A$ to $C\setminus L$, by
applying strict expansion to the union of $A$ with any nonempty
subset of $I\setminus A$.

The graph on $A\cup L$ has independence number $|A|$. An
independent set misses some member of $L$ because $xy$ is an
edge. After deleting that member, strict expansion matches
$A$ to all remaining members of $L$. This proves the upper
bound and $A$ attains it. Consequently every row meets each
pair in $R$ exactly once, and projects to a maximum row on
$A\cup L$. Again the projected witnesses persist and no isolate
is possible. Apply induction on $A\cup L$, which is smaller
since $z\in R$. A partition extends by the matching on $R$.
Otherwise, adjoining that matching to the selected pairs from
induction gives disjoint pairs hit once by every row, with
triangle-free remainder.

**Why the strict case cannot hide a triangle in the paired
vertices.** Fix this last system of disjoint pairs and denote
the mate of a paired vertex $u$ by $\bar u$. Say $u$ forces
$v$ if every row containing $u$ contains $v$. For each vertex
$v$ some **unpaired** vertex forces it. Otherwise all members
of $B=\{u:u\text{ forces }v\}$ are paired. This set contains
$v$. The set of mates $\bar B$ is independent, since every row
omitting $v$ contains all these mates. Every neighbour of
$\bar u$ forces $u$, and hence forces $v$ for $u\in B$.
Thus $N(\bar B)\subseteq B$, violating strict expansion.
Now choose one unpaired forcing vertex for each vertex of a
triangle. They are distinct because each occurs in a row.
No two can co-occur, so the nonedge witnesses make them a
triangle on the remainder, a contradiction. This finishes
the induction.

To compute the mass, first peel only the equal-neighbourhood
sets until expansion becomes strict. Each peel adds exactly
$|A|$ to the clique-polytope optimum by the matching upper
bound and the extension by one on $A$, zero on $N(A)$.
At the strict stage a triangle forces a partition by the proof
above. Otherwise the half vector attains half the remaining
order by (ID2)'s edge argument. Adding back the peeled sets
and the original isolates proves (OG1).
