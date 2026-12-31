---
id: T-MINIMAL-ALPHABET
status: proved
statement: "For a minimal alphabet on n≥2 states, rooted B⊊Σ, T=Σ∖B and U=∑_{a∈T}D(B_a), one has |T|−1+min_{a∈T}dim D(B_a)≤dim U≤n−dim W(B). Here W is the minimum-image span and D the minimum-kernel class-difference span. If the sink of Σ has h states then |T|≤h−dim W(B). Consequently n≤M(n)≤2n−2 for n≥3 and M(2)=1."
requires: [D-DELETION-KERNELS, L-ROOTED-CLIQUES]
---

# A linear bound for irreducibly synchronizing alphabets

[Map](main-deletion.md) · Uses [D-DELETION-KERNELS](def-deletion-kernels.md)
and [L-ROOTED-CLIQUES](lem-rooted-cliques.md)

Write $M_b$ for the row transition matrix of $b$. The two subspaces in
the statement separate the constraints on several deletions from the
cost of finding one rooted subalphabet.

## Removing one summand at a time

For $a\in T$ put $D_a=D(B_a)$. Its dimension is at least $r_a-1\ge1$
by using the classes of one minimum partition. For $b\ne a$ one has
$M_bD_a\subseteq D_a$. In fact the inverse images of all the classes
of a minimum kernel under $b$ form another minimum kernel, by prefixing
its word by $b$. The rooted inclusion gives

$$
 U_X=\sum_{a\in X}D_a\ \subseteq\ W(B)^\perp\qquad (X\subseteq T).
$$

In particular the constant column $\mathbf1$ lies outside $U_X$, since
any minimum image is nonempty.

For every nonempty $X\subseteq T$ some $a\in X$ satisfies
$U_{X\setminus\{a\}}\subsetneq U_X$. Otherwise, for each $b\in X$ write
$U_X$ using just the other summands. This gives $M_bU_X\subseteq U_X$.
The same holds automatically for $b\notin X$. Apply a full reset ending
at $q$ to a class difference from any summand, choosing the first class
to contain $q$ and a different class for the second. The resulting
column is $\mathbf1$, a contradiction.

Continue to a single summand. Each removal reduces dimension by at
least one. This proves

$$
 |T|+\min_{a\in T}(r_a-2)
 \le |T|-1+\min_{a\in T}\dim D_a
 \le \dim U_T\le n-\dim W(B).                         \tag{1}
$$

The proof of the first dimension comparison works for any such $X$
whose sum excludes $\mathbf1$, even without a rooted complement.

## A bound in terms of the final sink

Every $W(C)$ is invariant on the right under $C$, since postcomposition
takes minimum images to minimum images. For rooted $B\subseteq C\subsetneq
\Sigma$ the space $W(C)$ contains no coordinate row. Indeed each of its
elements has equal sums over the classes of any one minimum partition
of $C$, which has at least two classes. If every letter preserved
$W(C)$, a full reset applied to a minimum-image row would give a
nonzero multiple of a coordinate row. Thus some $a\notin C$ takes
$W(C)$ outside itself. For this choice,

$$
 W(C)\subsetneq W(C\cup\{a\}),
$$

by nestedness and invariance of the larger space. Repeating this choice
uses all remaining letters by minimality. The final space has dimension
$h$, since the reset targets are exactly the states of the sink. This
proves $|T|\le h-\dim W(B)$. Strict increase is asserted for the
**chosen order**.

## Unrestricted size and examples

Choose one target in the sink of the full alphabet and one outgoing
arc decreasing distance to it at each other state. Their labels form
a rooted $B$ with $|B|\le n-1$. The resulting estimate
$|\Sigma|\le n+h-2\le2n-2$ also holds for $B=\Sigma$.
In particular the growth is linear. The
[tree argument](thm-minimal-strict.md) further excludes $2n-2$ at
every order $n\ge3$. The [stationary cuts](thm-cut-alphabet.md)
give $6M(n)\le11n-13$ in the same range.

For $n\ge3$ take the transpositions $(0\,i)$, $1\le i<n$, and the map
$1\mapsto0$ fixing every other state. The transpositions generate the
symmetric group. They can move any chosen pair to $\{0,1\}$ for a
merger, so the alphabet synchronizes. Removing the singular letter
leaves permutations. Removing $(0\,1)$ leaves a closed set
$Q\setminus\{1\}$ of size at least two on which all letters are
permutations. Removing $(0\,i)$ for $i>1$ fixes $i$ and preserves its
complement. This gives $n$ indispensable letters even with strong
connectivity. On two points synchronization requires a constant and
one suffices.

The lower example also explains the role of the
[partition hypothesis](thm-deletion-forest.md). After deleting $(0\,1)$,
the graph is a clique on $Q\setminus\{1\}$ and one isolated vertex.
Indeed the remaining transpositions move any other point to $0$ while
fixing $1$, then the singular letter merges that pair. Thus the
complete multipartite bound has a genuine exceptional case.

## Consequences

A rooted subalphabet of size $k$ gives $|\Sigma|\le k+h-1$.
For example a single letter with one functional cycle gives
$|\Sigma|\le h$. If $B$ consists of permutations acting transitively
on $Q$, every missing letter's deletion rank divides $n$.
For prime $n$ each such deletion consists
entirely of permutations, so there can be at most one letter outside
$B$. The [transitive case](thm-transitive-alphabet.md) gives a
sharp bound of $n$ for $n\ge3$ with no primality assumption.
More generally one can apply (1) with any rooted complement.

For a proper congruence class of size $s\ge2$ in a strongly connected
synchronizing DFA, the
[short first-return theorem](thm-short-class-returns.md) supplies a
synchronizing alphabet of actual first returns, each of length at most
$n-s+1$. Restricting this alphabet to minimality cuts the required
number of distinct return transformations to at most $2s-2$ here.
The [strict bound](thm-minimal-strict.md) gives $2s-3$ for $s\ge3$,
and for $s=2$ a single return suffices.
The [stationary bound](thm-cut-alphabet.md) gives at most
$\lfloor(11s-13)/6\rfloor$ returns for $s\ge3$.
The original word costs are unchanged.
