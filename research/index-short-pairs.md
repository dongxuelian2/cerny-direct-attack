# Safe rows, Johnson adjacency and short-pair graphs · Node index

[Proof routes](main-short-pairs.md) · [All topics](../main.md)

## The layers and their vertices

- [D-SHORT-PAIRS](def-short-pairs.md) · Short-pair layers and the cover convention (proved)

## Prefix and support lemmas

- [L-PREFIX-GROWTH](lem-prefix-growth.md) · Growth of actual prefixes (proved)
- [L-PREFIX-CAPACITY](lem-prefix-capacity.md) · Exit capacity of actual prefixes (proved)
- [L-PREFIX-TARGET](lem-prefix-target.md) · A single target at the entrance (proved)
- [L-JOHNSON-MAP](lem-johnson-map.md) · Preservation of Johnson adjacency (JMAP) (proved)
- [L-ROW-SEPARATION](lem-row-separation.md) · Fibre separation for protected rows (proved)
- [L-RESET-SUPPORT](lem-reset-support.md) · Propagating support in a protected reset (proved)
- [L-SUPPORT](lem-support.md) · Closure of support (SUP) (proved)
- [L-JOHNSON-PREFIX](lem-johnson-prefix.md) · A prefix support test for the external Johnson boundary (proved)
- [T-JOHNSON-BOUNDARY](thm-johnson-boundary.md) · Saving one step by separating the external Johnson boundary (proved)
- [L-JOHNSON-COMPONENT](lem-johnson-component.md) · Connectivity and component closure under actual prefixes (proved)
- [L-PREFIX-REDUCTIONS](lem-prefix-reductions.md) · Which local arguments follow from the general lemmas? (proved)
- [F-NONEDGE-ORBITS](fail-nonedge-orbits.md) · Nonedge preservation without realizability (refuted)
- [C-PREFIX-CONTROLS](calc-prefix-controls.md) · Independent controls for the prefix and support arguments (computer-assisted)
- [L-TRAJECTORY-RANK](lem-trajectory-rank.md) · Trajectory spaces from a fixed initial set and a common entrance (proved)
- [L-INTERSECTION-CAPACITY](lem-intersection-capacity.md) · Image capacity of the intersection under full support (proved)

## Maximum rows and exceptions

- [T-MAXIMUM-CLOSURE](thm-maximum-closure.md) · Compression by closure of the maximum independent sets (proved)
- [L-ONE-EXCHANGE](lem-one-exchange.md) · Structure of the one-exchange graph of near-maximum independent sets (proved)
- [T-MULTIPARTITE](thm-multipartite.md) · Near-maximum compression for complete multipartite cores (proved)
- [T-BALANCED-BIPARTITE](thm-balanced-bipartite.md) · Excluding balanced complete bipartite short-pair graphs (proved)
- [T-UNIQUE-MAXIMUM](thm-unique-maximum.md) · Exit bounds near a unique maximum independent set (proved)
- [T-TWO-EXCEPTIONS](thm-two-exceptions.md) · Two exceptional rows at a unique maximum (proved)
- [L-EXCEPTION-CONTAINERS](lem-exception-containers.md) · Containers with few edges for any number of exceptions (proved)
- [L-SUPPORT-CLOSURE](lem-support-closure.md) · Pointwise closure of the support (proved)
- [T-THREE-EXCEPTIONS](thm-three-exceptions.md) · Four-step kernel constraints for three exceptions (proved)
- [L-FAR-EXCEPTIONS](lem-far-exceptions.md) · Single exchanges and cliques of distant exceptions (proved)
- [T-DISJOINT-HOLES](thm-disjoint-holes.md) · Disjoint exchange holes and arbitrarily many private stars (proved)

## Common holes and stars

- [F-FOUR-ROW-CLOSURE](fail-four-row-closure.md) · The four-row obstruction with a common hole (refuted)
- [L-PAIR-GEODESIC](lem-pair-geodesic.md) · Shortest-path closure in the short-pair graph (proved)
- [L-LEAF-ANCHOR](lem-leaf-anchor.md) · The leaf anchor (proved)
- [T-COMMON-HOLE](thm-common-hole.md) · Two exits for arbitrarily many common holes (proved)
- [L-COMMON-HOLE-TWO-LAYERS](lem-common-hole-two-layers.md) · A complete common-hole family two layers later (proved)
- [L-PAIR-CAPACITY](lem-pair-capacity.md) · Co-occurrence in safe rows and short-pair layer capacity (proved)
- [R-COMMON-HOLE-CAPACITY](cor-common-hole-capacity.md) · When common-hole independence forces completeness (proved)
- [T-TWO-DELETIONS](thm-two-deletions.md) · Two deletion rows retaining the common point without a corank restriction (proved)
- [L-STAR-GEODESICS](lem-star-geodesics.md) · Three-point constraints and geodesics of private edges (proved)
- [L-STAR-KERNEL](lem-star-kernel.md) · A forced private kernel at a different leaf (proved)
- [T-STAR-DELETIONS](thm-star-deletions.md) · Isolate deletion or a missing matching exception (proved)
- [T-STAR-BOUNDARY](thm-star-boundary.md) · Excluding the three-row boundary (proved)
- [T-STAR-THREE-ROWS](thm-star-three-rows.md) · The three-row domain with A as the only deletion row (proved)
- [T-PRIVATE-DELETION](thm-private-deletion.md) · One private deletion and two exceptions (proved)
- [T-COMMON-HOLE-CORE](thm-common-hole-core.md) · The seven-layer core with a common hole (proved)

## Two-point and triangular cores

- [T-MISSING-EDGE](thm-missing-edge.md) · A two-point maximum part with its missing edge merging at step eight (proved)
- [T-ISOLATE-DELETION](thm-isolate-deletion.md) · Closure for a single isolated-vertex deletion (proved)
- [L-DOUBLE-ENTRY](lem-double-entry.md) · Entry into the two-point core with both endpoints retained (proved)
- [L-DOUBLE-ANCHORS](lem-double-anchors.md) · Two actual second-layer anchors and compatibility across letters (proved)
- [T-DOUBLE-CORE](thm-double-core.md) · Eleven letters for the core obtained by deleting an edge of K₅ (proved)
- [D-TRIANGLE-HOLES](def-triangle-holes.md) · Five late-layer shapes for triangular exchange holes (proved)
- [T-TRIANGLE-STAR](thm-triangle-star.md) · Isolated-vertex deletion forces a Johnson star with empty external boundary (proved)
- [T-TRIANGLE-PATH](thm-triangle-path.md) · Two actual layers and letter squares on the four-row Johnson path (proved)
- [T-TRIANGLE-CAPACITY](thm-triangle-capacity.md) · Johnson components, fixed entrances and capacity with one deletion row (proved)
- [C-TRIANGLE-DOMAINS](calc-triangle-domains.md) · Finite checks for triangular exchange holes (computer-assisted)
- [L-TIGHT-CLIQUES](lem-tight-cliques.md) · Excluding clique components in tight layers (proved)
- [C-STRUCTURAL-CONTROLS](calc-structural-controls.md) · Independent controls and remaining computational dependencies (computer-assisted)

## Layer, kernel and rank budgets

- [L-PEELING](lem-peeling.md) · Short-pair peeling and a verified K4 exclusion (proved)
- [L-ITERATED-RANK](lem-iterated-rank.md) · Iterated rank loss and stable powers of short words (proved)
- [L-LOW-COVER](lem-low-cover.md) · Support and equality graphs at low cover number (proved)
- [L-SUPPORT-DEFICIT](lem-support-deficit.md) · Maximum sets controlled by the deficit from equality in the support bound (proved)
- [L-STAR-EXIT](lem-star-exit.md) · Four exit sets for the private-leaf equality core (proved)
- [L-GLOBAL-LAYERS](lem-global-layers.md) · Shared budgets for the first and last short-pair layers (proved)
- [T-SAFE-WORD-RANK](thm-safe-word-rank.md) · Rank budgets for safe words from codimension three to four (proved)
- [L-PENULTIMATE](lem-penultimate.md) · Filtering penultimate ranks on tight seven-edge cores (proved)

## Early pairs and common blocks

- [L-CLOSED-MERGERS](lem-closed-mergers.md) · A closed merging block (proved)
- [T-P5-DICHOTOMY](thm-p5-dichotomy.md) · A complete short-pair dichotomy at codimension four (proved)
- [L-COLLAPSED-COVER](lem-collapsed-cover.md) · A three-state short-pair cover cannot collapse into an isolated point (proved)
- [L-SINGLETON-PROFILE](lem-singleton-profile.md) · Complete current singleton-C profile cuts (proved)
- [L-COMMON-BLOCK](lem-common-block.md) · A common collapsing block traps the pair closure (proved)
- [L-COVER-FLOOR](lem-cover-floor.md) · A compression-bound floor for short-pair covers (proved)
- [L-SHORT-SPAN](lem-short-span.md) · Short-pair span pruning for Problem 4 (proved)
- [L-TIGHT-PAIRS](lem-tight-pairs.md) · Necessary short-pair structure for tight compression (proved)
- [L-P3-TWO-COVER](lem-p3-two-cover.md) · P3 graphs under a two-state P5 cover (proved)
- [L-TWO-COVER-KERNEL](lem-two-cover-kernel.md) · Two-cover obstruction for a one-count immediate kernel (proved)
- [L-UNIQUE-FIELDS](lem-unique-fields.md) · Unique-kernel restrictions on third entrance fields (proved)
- [L-UNIQUE-IMMEDIATE](lem-unique-immediate.md) · Unique immediate pair under a two-state P5 cover (proved)
