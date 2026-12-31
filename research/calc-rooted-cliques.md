---
id: C-ROOTED-CLIQUES
status: computer-assisted
statement: "On 2,3,4 labelled states respectively, 2,68,4176 rooted alphabets of one or two distinct transformations have minimum rank ≥2 and a point in every minimum image. Among these, 0,15,1200 have multiple minimum images. In the two-copy examples of E-ROOTED-COPIES at (m,d)=(60,4),(90,12),(120,17), the maximum pair merging lengths are 87,164,267 respectively."
requires: [D-DELETION-KERNELS, E-ROOTED-COPIES]
---

# Checks on moving cliques and weighted extensions

[Map](main-deletion.md) · Uses [D-DELETION-KERNELS](def-deletion-kernels.md)
and [E-ROOTED-COPIES](ex-rooted-copies.md)

Run the [integer controls](../scripts/direct_attack/check_rooted_cliques.py)
with assertions enabled.

~~~sh
python run.py script scripts/direct_attack/check_rooted_cliques.py
~~~

The analytic proofs use no finite results from this program.

## Small alphabets

Take every unordered set of one or two different maps among the
$n^n$ labelled transformations. Test rootedness by common
reachability. Find all images and minimum word lengths by forward
breadth-first search from the full state set. Retain rooted sets
with minimum rank at least two, then those with nonempty
intersection $C$ of minimum images. Check containment in the sink,
the lower bound on $|C|$ and the [cost of reaching minimum rank](lem-rooted-extension.md)
when $C$ is nonempty.

| $n$ | rooted | rank at least two among rooted | also $C\ne\varnothing$ | also multiple images | two steps | strict extra loss |
|---:|---:|---:|---:|---:|---:|---:|
| 2 | 9 | 2 | 2 | 0 | 5 | 0 |
| 3 | 347 | 68 | 68 | 15 | 408 | 48 |
| 4 | 30610 | 4818 | 4176 | 1200 | 35628 | 5976 |

On each minimum image $I$ of each retained alphabet with $C\ne\varnothing$,
take every row $8(e_x-e_y)$ for $x<y$ in $I$. Use every ordered
pair of letters with repetition as two successive choices in the
[energy calculation](lem-rooted-contraction.md). Compare the mean
to the actual matrix product, check each support and norm before
redistribution, and check the energy inequality after it. Scaling
by eight keeps every intermediate mean integral. The last column
counts strict inequality in (1) on the second step.

## Two copies

For each displayed example verify the exact minimum image family,
the ranks, the graph of the first two letters, the two other deletion
failures, synchronization and the distance of the specified opposite
pair. A reverse breadth-first search on unordered pairs gives the
distances. The reset column is the length of a checked word, with no
optimality claim. The column headed $h$ gives the directed state
diameter of the first two letters.

| $m,d$ | maximum distance | opposite pair | reset | $h$ | $m_i$ | omitted triples | disagreements by orientation |
|---|---:|---:|---:|---:|---|---:|---:|
| 60, 4 | 87 | 77 | 697 | 15 | 7, 20, 31, 18 | 14707 | 7819, 7743 |
| 90, 12 | 164 | 152 | 1585 | 20 | 7, 22, 38, 16 | 70440 | 17226, 19307 |
| 120, 17 | 267 | 252 | 2833 | 25 | 7, 26, 37, 16 | 167836 | 31601, 34238 |

For $u,z$ in the common set, retain first directed shortest words
in letter order $a,b$. The coordinatewise maximum of sorted rows
over the two images has threshold counts exactly $H_u(t)$ of
[the bands proof](lem-rooted-bands.md). Compare corresponding entries
for every source to check (1) for all integer thresholds using $h$
in place of $n$. Let $D_C$ be the largest distance on common pairs.
Individually test thresholds $1,\lfloor D_C/3\rfloor,\lfloor2D_C/3\rfloor,D_C$.
Check each inner and outer count, each domain and the $3m_i$
disagreement bound for every transport. The tests are local, so
spacing between these four thresholds is immaterial. Omitted triples
count choices of $u,z,x$ for which one of the two maps is undefined
in the common set. The disagreement counts are unequal.

The program separately checks the full distance matrix and the
two counts in the [five-state counterexample](fail-rooted-counts.md)
and the [fractional gain](lem-permutation-clearing.md#a-fractional-gain-with-no-extra-point-in-the-orbit)
at $m=300$. It prints `Partial transport and fractional growth examples passed.`
It also reports 96, 258 and 258 strict extra losses on the two-copy
examples using one noncommon point and one of the first three
common points in each initial image.
