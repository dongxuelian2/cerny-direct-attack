# Shared lemmas and small-domain controls

[Running guide](RUNNING.md) · [Research map](../main.md)

## Analytic replacements

```sh
python3 run.py script scripts/problem4/check_paper_rank_reductions.py
python3 run.py script scripts/problem4/check_paper_family_reductions.cpp
python3 run.py script scripts/problem4/check_single_edge_obstruction.cpp
python3 run.py script scripts/problem4/check_two_exception_closure.cpp
python3 run.py script scripts/problem4/check_three_exception_closure.cpp
python3 run.py script scripts/problem4/check_three_exception_closure.cpp --coverage
python3 run.py script scripts/problem4/check_triangle_exchange.cpp
python3 run.py script scripts/problem4/check_triangle_one_deletion.cpp
python3 run.py script scripts/problem4/check_doubleton_remainder.cpp
python3 run.py script scripts/problem4/check_doubleton_flower.cpp
python3 run.py script scripts/problem4/check_doubleton_anchors.cpp
python3 run.py script scripts/problem4/commonhole_exit.cpp
python3 run.py script scripts/problem4/commonhole_exit.cpp --coverage
```

This standard-library control reconstructs the displayed images from their
holes, checks ranks and row relations by rational elimination, and applies
the literal closed-T exit words. It includes the reachable, strongly connected
synchronizing five-state example with pure compression length ten. The
[uniform proofs](../research/lem-prefix-growth.md#problem4-paper-dependency-reductions) provide
the all-parameter conclusions. The C++17 control exhausts all 870,199 maps
on six and seven states for the local balanced-bipartite and tight-clique
conditions; it does not claim that these local maps realize short-pair layers.
The single-edge control checks the equivalent graph conditions on every
simple labelled graph through six vertices. Thirty explicit synchronizing
strongly connected automata realize the prescribed P1 graphs; ordinary subset
BFS checks 1,199 independent subsets. A separate three-letter example checks
six subsets without strong connectivity. The exhaustive binary domain through
four states has no qualifying P_h and is explicitly reported as an empty
applicability domain, rather than as successful instances of the bound.
See the [general theorem and exchange structure](../research/thm-maximum-closure.md#problem4-single-edge-obstruction).
The two-exception control checks the single-edge image classification on all
simple graphs through order six and exhausts 5,998,081 local transformations
on twelve small representative graphs, including deleted isolated points.
Its private-pair control enumerates all center-edge graphs for three private
pairs and zero/one isolate. Among 1,183,488 four-row-safe local maps, every map
leaving the proposed support causes at least two row exits; the third exception
is deliberately allowed to be unsafe. These are local lemma controls rather
than global short-pair graph realizations. See the
[two-exception](../research/thm-two-exceptions.md#problem4-two-exception-closure) and
[disjoint-hole](../research/thm-disjoint-holes.md#problem4-disjoint-exchange-holes) proofs.
The three-exception control checks the single-edge classification on all
33,867 labelled graphs through six vertices, then checks complete forced-image
local domains on two hard-case cores with zero/one isolate. It retains the
orientations that would give two/three-step mergers, so those proof steps
have nonempty negative controls. Four-container transition tables independently
check the four-step budget. These maps are not prescribed-P_h realizations.
For arbitrary exception counts, it checks the Johnson triangle structure on
all small unique-maximum graphs, eight clique-family templates, and 1,068
admissible local maps forcing the kernel in a three-row far clique.
The common-hole negative control has one row exit and a two-edge maximum-set
image; it prevents reusing the five-row container classification with only
four safe rows. The [four-row obstacle](../research/fail-four-row-closure.md#problem4-common-hole-four-row-obstacle)
leads to the later two-layer resolution below.
The common-hole exit control exhausts the local domains with one row exit
on zero/one isolate (528 and 1,446 maps). It checks the entry normal forms,
the protected-pair implication and the private-pair successor classification.
A separate construction enumerates the local domains for k=2,...,5, with
zero/one isolate, and checks the general versions of these implications.
Ordinary pair BFS on actual Cerny automata checks the shortest-path closure
lemma, including a nonclosed two-pair counterexample to dropping its hypothesis.
See the [general common-hole double-exit theorem](../research/thm-common-hole.md#problem4-common-hole-double-exit).
The additional five-row control checks that an image of A in the extra row B
has at least k preimages from D, and that keeping A in D allows at most one
D exit. The two-layer proof uses the actual first image layer to exclude A
mapping to B. Thus it covers the full named P9 domain, including a fifth
P8-safe row, rather than assuming the two layers have the same safe family.
The separate `--coverage` mode rebuilds only the common-hole core's 14 named
domains and identifies the one covered domain (canonical core 2069024,
local index 6); the other 13 remain outside this theorem.
The three-exception program's `--coverage` mode rebuilds all 4,658 existing cover-four cores,
then uses the production domain generator and static filters for the selected
unique-maximum branches: 521 cores, 7,960 raw domains, and 7,519 previously
dynamic domains. It runs no dynamic solver. Of the latter, 7,499 belong to
the five-to-ten-point branch and 20 to the separate eleven-point branch.
See the [three-exception theorem](../research/thm-three-exceptions.md#problem4-three-exception-closure)
and the [general Johnson-cluster theorem](../research/lem-far-exceptions.md#problem4-exception-cluster-kernel).
For the [proof-structure compression](../research/lem-prefix-reductions.md#problem4-proof-structure-compression),
the three-exception control also checks the ECC/bootstrap/ECK case split on every
applicable labelled graph through six vertices, the four hard representatives,
and eight explicit graph templates. Each of the six routes has nonempty controls;
the ECK route always has exactly one far Johnson edge and at least three exterior
container states. The triangular-exchange control reconstructs all independent
rows on 228 literal graphs: disjoint-hole cores with three/four centers and every
center-edge graph, and common-hole cores with three through six centers, each
with zero through two isolates. It checks 228 complete four-row paths, 12 complete
edge-plus-isolate families, all 468 exterior rows, and all 36 two-row prefixes of
the three-row families. Twelve A-only families explicitly fail the exterior
boundary hypothesis. Three doubleton families with one through three isolates
check the full-support obstruction and the three-row component used by JCP.
The one-deletion control supplies the actual-prefix JCP
checks and its depth-zero negative control. These checks add no core coverage
and do not require rerunning the historical domain enumerations.
