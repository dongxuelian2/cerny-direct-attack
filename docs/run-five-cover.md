# Layer-ten cover cases, petals and backward frames

[Running guide](RUNNING.md) · [Research map](../main.md)

The cover-four branch at layer ten has a separate complete **static** generator:

```sh
python3 run.py script scripts/problem4/low_cover_five_cores.cpp --control
python3 run.py script scripts/problem4/low_cover_five_cores.cpp 5 11 4
python3 run.py script scripts/problem4/low_cover_five_domains.cpp --control
python3 run.py script scripts/problem4/low_cover_five_domains.cpp 0 4143
```

The latter command also checks saturated reachable unions, exit-preimage
cliques and transversal partitions. These are necessary conditions, not a
complete dynamic exclusion. For the remaining double-common-neighbor branch:

```sh
python3 run.py script scripts/problem4/five_low_cover_positive.cpp
CERNY_PAIR_SAT_LIBRARY="$PWD/build/tools/cadical-3.0.1/build/libcadical.so" \
  python3 run.py script scripts/problem4/five_double_neighbor_actions.cpp 0 747 8 --control --distances
```

The shared library path is local and optional; without it the existing pair
interval solver and its scalar cross-check are used. The full interval
`0 747` covers this conditional branch only. Both letter generation orders
share kernel partitions and target sets. No square-safety filter is applied:
the early and late pair layers differ by one. See the exact scope in
[the double-neighbor exclusion](../research/calc-double-neighbour.md#problem4-five-double-neighbor-exclusion).
Append `--entry-filter` to prune incoming-state sets with the proved
[joint entrance budget](../research/lem-joint-entry.md#problem4-joint-short-word-entry). Omitting
it reproduces the complete exclusion without this additional condition.

The one-point-petal theorem has a literal small-automaton control and an
all-parameter binary equality construction:

```sh
python3 run.py script scripts/problem4/check_sunflower_exit.cpp
python3 run.py script scripts/problem4/check_full_common_displacement.cpp
python3 run.py script scripts/problem4/five_low_support_actions.cpp 10 8 --remaining-sunflowers
CERNY_PAIR_SAT_LIBRARY="$PWD/build/tools/cadical-3.0.1/build/libcadical.so" \
  python3 run.py script scripts/problem4/five_low_support_actions.cpp 6 8 --control --distances
```

The first command also checks the exact first-cardinality-face construction
under simultaneous bounds on original-letter kernel fibers and rank defects.
It verifies the actual retraction, reaching and reset words, as well as every
short safe image and an attaining avoidance word. Its finite parameter domain
is printed explicitly; the all-parameter claim uses the
[paper proof](../research/thm-bounded-face.md#problem4-bounded-kernel-first-face).

The support driver's arguments are maximum named support and worker count.
Without `--distances` it only counts static domains and checks the paper's
fourteen-edge bound for sunflower domains. It rebuilds the 1000088 domains
remaining before the new paper filter, reports all 121 sunflower exclusions,
and reports 999967 domains outside that paper filter. All 1000088 domains have now been dynamically excluded in the disjoint early-core intervals 5–6, 7, and 8–10. `--remaining-sunflowers` selects only
the 42 sunflower domains with more than six named points. The final command
completely checks all 79 six-point domains with both letter-generation orders;
it does not run the larger domains. See the
[general theorem and precise scope](../research/thm-petal-exit.md#problem4-sunflower-kernel-exit).

For complete intervals of early nonisolated core size, while retaining all
later named supports through ten:

```sh
CERNY_PAIR_SAT_LIBRARY="$PWD/build/tools/cadical-3.0.1/build/libcadical.so" \
  python3 run.py script scripts/problem4/five_low_support_actions.cpp 10 8 --core-bound 6 --distances --control --parallel-domains
```

`--core-min N --core-bound M` selects the inclusive early-core interval;
the first positional argument independently bounds the later named support.
`--parallel-domains` partitions domains between workers, using one letter
generation worker per domain, and prints progress instead of each domain's
internal counters. It retains both full generation orders with `--control`.
The completed runs cover 4231, 180339, and 815518 domains respectively, all with zero joint vectors; together with the other cover branch they prove the [global fifteen bound](../research/thm-five-fifteen.md#problem4-five-global-fifteen).
The early-layer filter includes the kernel-pair budget, the joint entrance
condition, and their combined first/last-layer budget with the kernel-pair
excess over rank defect. Executables already running when a refinement is
added retain their earlier filters; they are not counted as runs of the
stronger version. Scope and completed coverage are in
[the proof](../research/lem-kernel-budget.md#problem4-short-pair-kernel-budget).

`check_full_common_displacement.cpp` checks the separate sharp family for
multiple unprotected points, under the full common-displacement hypothesis.
It applies every conjugate as an original word, verifies the constructive
reset, and expands all short safe images. Its parameter domain is printed;
it does not enumerate all automata or remove the hypothesis from the theorem.

It enumerates nonempty neighborhood multisets on a fixed four-vertex cover,
then canonicalizes accepted graphs. The paper excludes twelve-vertex support
before this run; the later paper argument also excludes all 81 eleven-vertex
classes and bounds total named support by ten. Its 4224 static classes and the
bounds on later maximum families do
not establish a dynamic exclusion or a fifteen-step global upper bound.
The last command completely expands the remaining ten-named-state closed
later families, including the K5 control domain. Its first two positional
arguments select a non-overlapping interval of early graph IDs. It prints
counts only; the resulting 1048490 static domains are not automata.
The control compares ordinary subset selection, both canonicalization schemes,
and literal maximum families with two and three common isolated states.

The bounded-word reverse-frame control independently compares literal forward
images with shared-identity predecessor data. It checks the alphabet-selection
lemma, pair and row distances, quotient connectivity, and both positive and
negative safety outcomes. This is a small implementation control for a paper
reduction, not an enumeration of the historical codimension-five domain.

```sh
python3 run.py script scripts/problem4/check_backward_word_frame.cpp
```
