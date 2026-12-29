---
id: C-STATIONARY-CUTS
status: computer-assisted
statement: "At orders three and four, over all strongly connected minimal alphabets of size n using equal weights and weights proportional to the first n terms of (2,7,11,19) in lexicographic map order, 600 of 720 stationary letter polytopes have positive dimension. The checks find 612 facets with moving cuts after first preferring balanced component indicators. All 5781 spanning trees of the 173 connected edge subgraphs in binary cubes of dimensions one through three using every direction with both sides connected satisfy the cell bounds of L-CUT-CELLS."
requires: [D-DELETION-KERNELS, L-DELETION-GRAPHS, L-STATIONARY-CUTS, L-STATIONARY-FACES, L-CUT-CELLS]
---

# Independent finite tests for the stationary cuts

[Map](main-deletion.md) · Uses [D-DELETION-KERNELS](def-deletion-kernels.md),
[L-DELETION-GRAPHS](lem-deletion-graphs.md),
[L-STATIONARY-CUTS](lem-stationary-cuts.md),
[L-STATIONARY-FACES](lem-stationary-faces.md)
and [L-CUT-CELLS](lem-cut-cells.md)

Run the [exact checks](../scripts/direct_attack/check_stationary_cuts.py)
from the repository root with assertions enabled.

~~~sh
python run.py script scripts/direct_attack/check_stationary_cuts.py
~~~

## Letter polytopes

The program intersects preserved-graph masks in increasing
lexicographic order. It tests all sets of sizes two through $n$
at $n=3,4$ using the [witness pruning](calc-minimal-alphabets.md).
Maps preserving every graph cannot be essential, and those
preserving none already synchronize alone. The counts by size
are $72,12$ and $11424,21024,492$. At size $n$ it selects
every strongly connected case, checks each deletion by pair
closure and uses weights proportional to the all-ones vector
and to the first $n$ entries of $(2,7,11,19)$ in map order.

For each of these 720 systems, solve for the stationary
probability row $\pi$ by rational elimination. On a support
$I$, a strictly positive solution to the stationary equations
on the letter probabilities gives a vertex exactly when the
columns $(\pi M_a)^\top$ for $a\in I$ are independent. A
dependence permits perturbation in both directions, and
in the independent case any convex decomposition must use
that same support or a subset, where the solution is unique.

The union of the vertex supports omitting a given coordinate
gives every index that can be positive on its zero face.
The inclusion-minimal nonempty zero sets obtained this way
correspond to facets. Their codimensions are also computed
from the ranks on the remaining supports. The program checks
disjointness, the absence of arcs between strong components,
the dimension inequalities on every subfamily of invariant
spaces and the membership bits of all letters. For a disconnected
support it tests every component with connected complement,
taking a balanced one first if possible.

Of 720 systems, 600 have positive dimension. The facet counts
on those systems are as follows.

| support or component test | facets |
|---|---:|
| strongly connected | 144 |
| disconnected with a balanced choice | 732 |
| disconnected with changes of mass | 612 |

A separate test at $5\le n\le9$ takes the transposition star
and the unit $1\to0$ with weights all one or $1,2,\ldots,n$
in star order followed by the unit. The ten systems have
column rank two and $n-1$ facets, including the one where
the unit and $(0\,1)$ vanish together.

For simultaneous vanishing, enumerate the supports of all
faces by unions of vertex supports. Test every requested
proper subset of facets and find a smallest set of facets
meeting all infeasible requests. Check its size against
$2s$. Additional controls take products of simplices with
factor vertex counts $(2,2),(2,3),(3,4),(2,2,2),(2,2,2,2)$,
and zero, one or two successive pyramids over each. For each
pair of facet coordinates add a redundant coordinate equal
to their sum. In all 15 systems the minimum number protected
equals the number of factors. For example, two opposite
facets of a square cannot vanish together, and one protected
facet from each opposite pair is needed.

## Graph and leaf tests

Take every nonempty edge subset of each binary cube of
dimension one through three, using just the endpoints as
vertices. Require connectivity and, for every coordinate,
two nonempty connected sides. This includes graphs missing
some cube edges between realized vertices. Over the resulting
173 graphs the program checks every one of 5781 spanning
trees. The marked components contain cycles, every repeated
direction is internal to those components, and the tests
include 238 occurrences of unmarked vertices.

The [block](lem-cut-blocks.md) and [projection](lem-cut-budget.md)
tests use synthetic rooted alphabets, independently of
alphabet minimality. The leaf is $\{0,1\}$ with attachment
point $0$, the complement $Y=\{2,\ldots,n-1\}$ one cell.
Take $n=4,5$. A base consists of three maps.

* Swap $0,1$ and act arbitrarily within $Y$.
* Fix $0$, send $1$ to either leaf point and use the increasing
  cycle or constant $2$ on $Y$, also allowing $(3,2,2)$ as
  the output row on $Y$ for $n=5$.
* Fix $1$, send $0$ into $Y$ and act from $Y$ into $Y\cup\{0\}$.
  At order five require some entrance into the leaf.

Count ordered choices, allowing repetitions. Of 18270 bases,
88, 40 and 835 have minimum rank at least two and a constant
leaf count of zero, one and two respectively. All others
synchronize. On each nonsynchronizing base add every attachment
map as in the third item, now allowing $0$ to stay and imposing
no entrance requirement, and every identification of the two
leaf points at either endpoint with arbitrary action within $Y$.
Forward subset search supplies all minimum images. The checks
find 259075 synchronizing extensions and 2068 strict tests
of a minimum-image row under a nonsynchronizing extension,
including 24 where a swap corrects the projection. They also
test the one-point count when the extension is strongly
connected and identifies the two leaf points.

These domains test individual steps of the
[general proof](thm-cut-alphabet.md). The real alphabets here
have $m=n$. The synthetic controls impose only the specified
local conditions. Neither domain assumes the existence of a
minimal alphabet with $m>n$.
