---
id: L-DELETION-GRAPH-SPAN
status: proved
statement: "Let F(B) be the nonempty simple graphs preserved by every letter of a subalphabet B on a finite state set. Over any field their edge indicators span dimension equal to the number of strong components of the B-action on E(G(B)). If Σ is minimal synchronizing then the indicators of G_a for a∉B are independent members of that span. Thus |Σ∖B| is at most this component count."
requires: [D-DELETION-KERNELS, L-DELETION-GRAPHS, T-DELETION-FOREST]
---

# The space of all graphs preserved by a restriction

[Map](main-deletion.md) · Uses [D-DELETION-KERNELS](def-deletion-kernels.md),
[L-DELETION-GRAPHS](lem-deletion-graphs.md) and
[T-DELETION-FOREST](thm-deletion-forest.md)

Each preserved graph lies inside $G(B)$, since all its edges stay
distinct under all $B$-words. A subset of $E(G(B))$ is preserved
precisely when it is forward closed in the directed action on those
edges. This includes the case $B=\varnothing$.

Every preserved graph has constant indicator on each strong component
of this action, and is zero outside $G(B)$. Conversely, for each
component take the edge set consisting of all components reachable
from it, including itself. This is a nonempty preserved graph.
Topologically order the components in the condensation graph. On
one representative per component these indicators give a triangular
matrix with diagonal ones. This proves the dimension formula, with
dimension zero for the empty kernel graph.

For a minimal synchronizing alphabet, every $G_a$ with $a\notin B$
is preserved by $B$. Order these missing labels by their shortest
witness distances. On the corresponding witness edges the matrix
of their graph indicators has diagonal ones and zeros above the
diagonal by the strict comparison in the forest theorem. This proves
independence even over the field of two elements.

For any subfamily of the missing labels the same argument counts
only the components inside the union of its graphs, since their
indicators vanish elsewhere. At equality for the whole missing set
these indicators form a basis for all preserved graphs. The
[six-state search](calc-six-minimal-alphabet.md) tests the necessary
dimension before branching further.
