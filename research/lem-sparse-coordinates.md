---
id: L-SPARSE-COORDINATES
status: proved
statement: "Given graphs G of order n and any families with max_X |E(G[X])|=o(n²), one R⊆E(G) of size o(n²) contains all edges of each G[X] after deleting o(n) vertices per X uniformly. Under uniformly bounded induced degree each X has o(n) edges outside R."
requires: []
---

# Joint inverse tests across many word images

[Route](main-joint.md)

<a id="global-joint-readings"></a>

A word acts simultaneously on every state. Consequently the cost
of storing one label that occurs in many tests can differ from the
sum of the separate costs of the tests. This question of shared
labels is motivated by [Arithmetic tensor geometry, Section 1 and
the section on matrix products](https://github.com/openai/math/tree/main/preprints/Arithmetic-tensor-geometry-December-11-2026)
and [Simultaneous adelic comparison, Sections 1 and 4](https://github.com/openai/math/tree/main/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026).
We give direct arguments over an arbitrary field. The dimension
in this section counts a single linear space for all word cuts.

## A common sparse set of pair coordinates

**Lemma XVIII.** Let $G$ be a simple graph on $n$ points, and
$\mathcal X$ any family of subsets such that
$\max_{X\in\mathcal X}|E(G[X])|=o(n^2)$. There is a single
$R\subseteq E(G)$ of size $o(n^2)$ such that every $X$ admits
$W_X\subseteq X$, $|W_X|=o(n)$ uniformly, with
$$
                    E(G[X\setminus W_X])\subseteq R .                \tag{J1}
$$
If every $G[X]$ has maximum degree at most a fixed $D$, each
$G[X]$ has only $o(n)$ edges outside $R$.

*Proof.* Here is a partition argument including the dependence
on the family. Fix $0<\epsilon<1$. Use ordered edge densities
on rectangles, allowing both parts of a rectangle to coincide.
For a partition of the vertices take the average squared density
on its rectangles, weighted by their relative areas. It lies
in $[0,1]$. Call a rectangle $I\times J$ irregular if some
$S\subseteq I,T\subseteq J$ with relative sizes at least
$\epsilon$ have density differing from its density by more than
$\epsilon$. If the total relative area of irregular rectangles
exceeds $\epsilon$, refine by all the witnessing subsets at once.
The energy increases by at least $\epsilon^5$, by the mean-square
deviation from the old average on each rectangle. Starting with
one part, this terminates with at most $M(\epsilon)$ parts,
since a step with $m$ parts uses at most $2m^2$ subsets.

Include in $R$ all edges on irregular rectangles and on rectangles
of density at most $2\epsilon$, using symmetric choices. This
costs at most $3\epsilon n^2$ edges. For each $X$ discard its
points in parts of size below $\epsilon n/M(\epsilon)$ and in
parts occupied by $X$ in proportion below $\epsilon$.
This costs at most $2\epsilon n$ points. If two surviving points
give an edge outside $R$, the two corresponding portions of $X$
have density at least $\epsilon$ between them. This forces at
least $\epsilon^5 n^2/(2M(\epsilon)^2)$ edges in $G[X]$, impossible
for large $n$. Let $\epsilon$ decrease sufficiently slowly.
The bounded degree case follows by counting edges incident to
the discarded points. $\square$

For example, on a cubic sequence take $0<t<\kappa$ and the images
$Au$ for any prescribed subquadratic length budget. Use
$G=E_{\lfloor tn^2\rfloor}$ and lift edges to $A$ at a slightly
larger regular time below $\kappa$. This gives (J1) uniformly
over these images. In the setting of [(U3)](prop-priced-incidence.md) one can take
$G=E_{\lfloor H/2\rfloor}$ and **all** $Yw$ for $|w|\le H/2$.
Each vertex has at most $D$ neighbours in its image by lifting
to $Y$ at time $H$. Every fibre on $Y$ of such a $w$ also has
size at most $D+1$.

The exceptions in (J1) can carry many different edges over the
family. Take a common independent set of $\lfloor n/2\rfloor$
vertices and a complete graph on the remaining vertices. Adjoin
to the independent set the endpoints of one arbitrary edge at a
time. Every induced graph has just one edge and the union of the
induced edge sets has quadratic size. The next argument treats
exceptional coordinates using actual prefix words.
