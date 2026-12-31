# Research drafts

Start from the [research map](../main.md). Each independent research PR uses one file here, named `pr-<number>.md`. Before a PR has a number use `pr-<short-topic>.md`. Keep separate experiments for the same PR in that file.

## Reset time by question

| Draft | Scope | Review or follow-up |
|---|---|---|
| [41](pr-41.md) | Cubic delay, reference costs and returns | [First passage](pr-41.md#first-passage-below-twice-the-limiting-rank) · [Clique weights](pr-41.md#transporting-clique-weights-through-quadratic-time) |
| [42](pr-42.md) | Persistent images and trajectories | [Equal blocks](pr-42.md#8-restarting-the-same-image-on-equal-length-blocks) · [Intermediate density](pr-42.md#39-the-intermediate-integer-when-a-short-rank-is-below-three) |
| [43](pr-43.md) | Inverse sets and simultaneous observations | [Theorem 11](pr-43.md#11-counting-inverse-images-instead-of-recovering-a-vector) · [Missing separation estimate](pr-43.md#35-where-an-upper-bound-is-still-needed) |
| [44](pr-44.md) | Minimal alphabets, rooted actions and permutation orbits | [Formal results](../research/main-deletion.md) · [Unverified refinement](pr-44.md#unverified-refinement-of-the-stationary-count) · [Literature](pr-44.md#literature-and-scope) |
| [45](pr-45.md) | Two rank scales under cubic delay | [Theorems 68–69](pr-45.md#44-one-row-for-two-different-prices) · [Triples](pr-45.md#45-a-three-point-relation-on-the-same-image) · [Return hypothesis](pr-45.md#46-the-comparison-needs-only-returns-to-one-image) |
| [47](pr-47.md) | Odd inverse relations and separation graphs | [Cuts](pr-47.md#6-cutting-the-list-and-choosing-states) · [Three lists](pr-47.md#5-three-lists-in-a-synchronizing-automaton) · [Graph updates](pr-47.md#8-keeping-the-separation-requirements-as-a-graph) · [Finite gap](pr-47.md#12-a-gap-on-the-two-sides-of-a-single-cut) |

Read the [handoff](../HANDOFF.md) for current questions and the [draft index](../research/index-subcubic-drafts.md) for intermediate results. Formal results from PR 44 have individual statements and statuses in the [deletion index](../research/index-deletion.md). The remaining draft arguments are under review.

## Template

Copy the following outline into the draft.

```markdown
# Question and scope

Name the target, topic map, relevant IDs and precise hypotheses.

## Derivations and tentative claims

Separate deductions from conjectures. Record changes of notation.

## Proof in progress

Include intermediate claims, proof steps and unresolved inferences.

## Computations

Name the program, command, assumptions, tested range and expected result.
Separate exhaustive coverage from samples and interrupted runs.

## Failed routes and counterexamples

State the defeated inference and give a reproducible witness.
Identify any intermediate lemmas that survive.

## Proposed integration

List edits to existing nodes, genuinely new results and affected maps.
Identify status changes and superseded statements.
```

A draft supplies working context. Reference established results through their formal nodes. At integration, compare overlapping arguments, promote valid mathematics, retain useful negative results, update the maps and check links. Remove the integrated draft from the live tree in a subsequent commit. Its history stays on the branch. See the [node and evidence rules](../AGENTS.md).
