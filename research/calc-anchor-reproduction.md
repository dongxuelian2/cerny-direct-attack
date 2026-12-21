---
id: C-ANCHOR-REPRODUCTION
status: computer-assisted
statement: "The saved all-parameter checks exercise the clock construction and language stabilization on finite inputs. The all-parameter conclusions follow separately by proof."
requires: [T-ANCHOR-DISTANCE, T-LANGUAGE-THRESHOLD, T-DYADIC-LANGUAGE-COUNT]
---

# Reproduction and status map for the all-parameter sprint

[Route](main-anchors.md) · Uses [T-ANCHOR-DISTANCE](thm-anchor-distance.md), [T-LANGUAGE-THRESHOLD](thm-language-threshold.md), [T-DYADIC-LANGUAGE-COUNT](thm-dyadic-language-count.md)

<a id="anchors-sprint-reproduction"></a>
<a id="anchors-sprint-reproduction--reproduction-and-status-map-for-the-all-parameter-sprint"></a>

This section focuses on the conclusions and failure mechanisms of the anchor route approach. For information on the operation entrance, see [operation instructions](../docs/RUNNING.md); the early stages of the sealing and construction processes have been removed.

<a id="anchors-sprint-reproduction--paper-results"></a>
## Paper results

| Result | Proof |
| --- | --- |
| **PROVED** all-parameter contiguous formula and capacity2 sufficiency | [Exact contiguous-anchor quotient formula](thm-anchor-distance.md#anchors-all-parameter-proof), [A general genealogy lower bound](lem-genealogy-bound.md#anchors-genealogy-lower-bound) |
| **PROVED** latest optimal clock vector, actual dyadic genealogy spine, no ineffective b in any optimum, forced prefix, unique words r2/3/4 | [Canonical latest schedules and rigidity of every optimum](lem-latest-schedule.md#anchors-genealogy-normal-form) |
| **PROVED** exact reduced optimal-language threshold M2=2, Mr=1+2^(L-1) for r>=3 | [Sharp dyadic threshold for the full optimal word language](thm-language-threshold.md#anchors-optimal-language-threshold) |
| **PROVED** strict language enlargement at r5, capacity2->3 | [Distance stabilization does not stabilize the optimal word language](fail-language-padding.md#anchors-optimal-language-boundary) |
| **PROVED** common integer-array model and bijections at dyadic regime ends; exponential counting lower bound | [A normalized integer-array model at the end of each dyadic regime](thm-dyadic-language-count.md#anchors-optimal-language-counts) |
| **PROVED** all boundary formulas, single-anchor placements, exact linear endpoint layout, three asymptotic orders at the same fixed hidden count | [Information increments, boundary regimes, and anchor placement](cor-anchor-increments.md#anchors-layout-and-information-theorems) |
| Novelty **OPEN** beyond bounded negative search evidence | [Prior work and novelty audit (2026-09-28)](note-anchor-priority.md#anchors-novelty-audit) |

The source code of the paper can be found in [anchor paper manuscript](../papers/anchors/main.tex).

<a id="anchors-sprint-reproduction--main-reproduction-python-standard-library-only"></a>
## Main reproduction (Python standard library only)

The unified execution entrance is for program >.py` via `python3 run.py script scripts/anchors/<.
`uniform_construction.py` Provides a construction that does not depend on BFS; `check_uniform.py` is verified by comparing actual set images with the result obtained through independent scheduling recursion.
`layout_experiments.py` Enumerate specific subsets and compute the quotient; `check_normal_form.py` Check the optimal path.
`check_language_stabilization.py`, `check_sharp_language.py`, and `check_language_counts.py` are responsible for checking the threshold values, implementing the reverse set operation, and counting the elements in integer arrays, respectively.

<a id="anchors-sprint-reproduction--optional-heavier-experiments"></a>
## Optional heavier experiments

The memory requirement for `sprint_frontier.py` increases as 2^r grows, and only a limited range of observations of BFS can be provided.
`symbolic_upper.py` is an optional SMT prototype requiring z3-solver. Neither UNKNOWN nor timeout supplies a lower bound.
These explorations do not constitute a premise for proving the anchor point formula.

<a id="anchors-sprint-reproduction--failed-or-relaxed-routes-retained-honestly"></a>
## Failed or relaxed routes retained honestly

* `genealogy_profiles.py`: ignores site collisions and important endpoint
  constraints; useful for testing tree heuristics, insufficient for equality.
* `reverse_greedy.py`: earliest relaxed releases match the clock optimum but
  may exceed capacity2 or miss the full endpoint. Its occupancy simulation
  is an unbounded-buffer exploration, not a capacity2 certificate.
* `capacity_two_policy.py`: the original occupancy-only greedy rule missed
  the **input** realizability inequality. It now explicitly rejects its
  first unrealizable step at r5, clock12, hidden2/input0. No theorem uses it.
* `earliest_capacity_two.py`: forcing unpaired inputs at hidden2 blocks the
  next split, first at r5. The sharp threshold theorem explains why no
  alternative capacity2 realization of that earliest word exists.
* `pair_buffer.py`: a valid forward paired-release heuristic fails to attain
  the target consistently. It is not the proved uniform upper construction.

Failures are not counterexamples to the main formula. They motivated the
latest schedule and the separate optimal-language threshold.

<a id="anchors-sprint-reproduction--remaining-mathematical-and-formal-work"></a>
## Remaining mathematical and formal work

**OPEN:** general-layout exact formulas (especially periodic/antipodal pairs),
classification of the three orders, a closed count/recurrence for the common
integer-array languages, broader automaton/feature families, complete Lean
genealogy/construction/language bridges, and deeper novelty citation tracing.
There is no unresolved paper gap in the main formula or sharp M_r theorem.

## Verification sources

- [uniform_construction.py](../scripts/anchors/uniform_construction.py)
- [check_uniform.py](../scripts/anchors/check_uniform.py)
- [layout_experiments.py](../scripts/anchors/layout_experiments.py)
- [check_normal_form.py](../scripts/anchors/check_normal_form.py)
- [check_language_stabilization.py](../scripts/anchors/check_language_stabilization.py)
- [check_sharp_language.py](../scripts/anchors/check_sharp_language.py)
- [check_language_counts.py](../scripts/anchors/check_language_counts.py)
- [sprint_frontier.py](../scripts/anchors/sprint_frontier.py)
- [symbolic_upper.py](../scripts/anchors/symbolic_upper.py)
- [genealogy_profiles.py](../scripts/anchors/genealogy_profiles.py)
- [reverse_greedy.py](../scripts/anchors/reverse_greedy.py)
- [capacity_two_policy.py](../scripts/anchors/capacity_two_policy.py)
- [earliest_capacity_two.py](../scripts/anchors/earliest_capacity_two.py)
- [pair_buffer.py](../scripts/anchors/pair_buffer.py)
