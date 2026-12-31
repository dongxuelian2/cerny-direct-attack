# Synchronizing automata · Research map

Choose one mathematical target below, read its **Current Result** and **Next Steps**, then open just the linked statements you need. [Conventions](research/def-actions.md) fix right actions, original letter costs and rank. Symbols such as $m$, $d$ and $G$ are local to each route.

A node's four-line interface records its ID, status, statement and direct prerequisites. Use **proved** statements under their stated hypotheses and **computer-assisted** statements within their certified mathematical and computational scope. Read a proof for a revision, a specific conflict, a changed premise or a dedicated review. The [working rules](AGENTS.md) cover the other statuses.

## Global reset time

The [two-scale comparison in PR 45](drafts/pr-45.md#44-one-row-for-two-different-prices)
uses simultaneous tests on one row to exclude a rank ratio of two
under the [return hypothesis](drafts/pr-45.md#46-the-comparison-needs-only-returns-to-one-image)
and a bound on the linear rank density. The unrestricted problem remains open.

For the latest work in review, start with the [research handoff](HANDOFF.md)
and the [state space formulation](drafts/pr-43.md).
The [inverse image count](drafts/pr-43.md#11-counting-inverse-images-instead-of-recovering-a-vector)
gives uniform $o(n^3)$ when every letter has rank at least $n-2$.
The separate [cycle prediction argument](drafts/pr-43.md#8-a-subcubic-theorem-from-prediction-on-cycles)
gives a subcubic bound when every letter has rank at least $n-1$.
The [finite proof](drafts/pr-43.md#10-a-rate-from-finite-rank-intervals)
gives $O(n^3\log\log n/\log n)$ in that case.
The [kernel argument](drafts/pr-43.md#9-a-representation-for-several-tails)
also treats several missing states.
The [insertion estimate](drafts/pr-43.md#13-inserting-a-word-between-two-random-words)
controls conditional product laws for unrestricted letters.
For [one bit](drafts/pr-43.md#14-one-binary-observation-along-all-the-cuts)
the cost is linear in the length of the insertion.
The [moving set comparison](drafts/pr-43.md#15-charging-additions-along-a-moving-set)
also counts additions that survive a terminal word.
Under cubic delay, [doubling the minimum degree](drafts/pr-43.md#16-doubling-the-minimum-degree-by-fixing-the-whole-suffix)
turns one compulsory pair on a linear image into a
uniform $O(n\log n)$ single-point omission bound on
all linear images.
The [mass version of the conflict argument](drafts/pr-43.md#17-excluding-two-covering-sets-by-a-mass-bound)
forces at least three representatives of each calibrated
test on every linear image, even after counting by the
fibres of another linear word.
The [two-token walk](drafts/pr-43.md#20-any-fixed-number-of-alternatives-by-moving-either-of-two-tokens)
gives any fixed number of separated alternatives in linear
length after prescribing the first output of a sufficiently
distant pair. The [law on words](drafts/pr-43.md#208-several-forbidden-fibres-with-one-prescribed-output)
allows simultaneous exclusions at any fixed number of inputs.
The [binary tree argument](drafts/pr-43.md#21-splitting-a-reading-and-counting-only-surviving-paths)
turns a one-sided mass estimate into an omission bound.
The [rows carrying a prescribed point](drafts/pr-43.md#22-carrying-a-prescribed-state-in-the-row)
give simultaneous estimates for all words arriving at one state.
The [circulation argument](drafts/pr-43.md#23-exact-counts-on-two-lists-by-rounding-a-circulation)
gives exact integer counts on two lists of inverse sets.
The [recovery argument](drafts/pr-43.md#24-recovering-all-state-readings-from-one-test)
uses a weighted sum of squares to compare individual states.
An [identity submatrix](drafts/pr-43.md#244-an-identity-submatrix-over-every-field)
gives exact recovery on most of an independent set.
The [conditional mean bound](drafts/pr-43.md#25-how-much-information-protected-readings-can-carry)
limits how many separated patterns of protected readings
can occur.
[One common continuation](drafts/pr-43.md#26-one-continuation-before-the-prepend-is-known)
keeps linearly many outputs present after all prepends
of prescribed linear length, with any fixed positive
quadratic budget for the suffix.
The [parity argument](drafts/pr-43.md#27-revealing-a-random-insertion-by-counting-odd-blocks)
splits linearly many pairs across small blocks in one
word when all endpoints remain distinct through a
quadratic horizon.
On a longer interval of small rank loss,
[a random sign on each edge](drafts/pr-43.md#28-moving-almost-every-pair-off-a-sparse-graph)
allows a word to move almost all of a matching off
any sparse graph. [Local recovery](drafts/pr-43.md#29-counting-the-possible-images-by-local-recovery)
then bounds the number of possible images after a
common return.
For [different requests at different inputs](drafts/pr-43.md#30-different-requests-at-different-inputs)
one word law gives a success probability bound in
every row, allowing companions that have already merged.
[Counting the inputs that merge](drafts/pr-43.md#31-counting-on-the-whole-state-set-by-keeping-the-merged-inputs)
gives a record with $o(n)$ bits for the whole family of
subcubic images of $Z$, with a separate short probe at each state.
[Counting the reversed pairs](drafts/pr-43.md#32-predicting-a-second-output-after-seeing-the-first)
extends the separation of the alternatives to a quadratic interval.
For one random word and all pairs of a linear set, observing the
first output leaves every bounded list of predictions for the
second with success probability tending to zero.
[Two further inputs](drafts/pr-43.md#33-two-other-inputs-and-two-long-forbidden-fibres)
can each avoid a different forbidden fibre in a single
word of length $O(n\log n)$ with one prescribed output,
even for fibres defined by words of quadratic length.
[The reset time of a random subset](drafts/pr-43.md#34-the-cost-of-resetting-a-random-subset)
gives a separate approach. One sample controls extra reset
times along the entire path, with a positive definite matrix
of interactions among the inputs.
The [fixed image argument](drafts/pr-42.md#8-restarting-the-same-image-on-equal-length-blocks)
is a separate counting route.
The [earlier draft on cubic obstructions](drafts/pr-41.md) supplies
the reference cost estimate for the new rank comparison.
The table below lists the baseline research nodes.

The [Černý conjecture](research/conj-cerny.md) asks for $\operatorname{rt}\le(n-1)^2$. It remains open. For arbitrary finite alphabets, [Theorem VIII](research/thm-one-ninth.md) gives $\limsup R_n/n^3<1/9$ (computer-assisted). The latest [draft of Theorem XVII](research/thm-five-doublings.md) gives $<111/1000$, with [the arithmetic verified](research/calc-kernel-boxes.md) and the analytic argument awaiting independent review. The uniform $o(n^3)$ problem also remains open.

| Question | Start here | Next distinction |
|---|---|---|
| Improve the cubic coefficient | [Stable images and mixing](research/main-reset.md) → [kernel averaging](research/main-kernel.md) | Compare two time budgets after controlling the degrees of word images. |
| Prove a subcubic bound | [Merge graphs](research/main-subcubic.md) | Force [early positive density](research/goal-fast-onset.md) or supply many cheap edges. |
| Restrict to indispensable letters | [Deletion kernel graphs](research/main-deletion.md) | [Stationary cuts](research/thm-cut-alphabet.md) give $6M(n)\le11n-13$ for $n\ge3$. [Point stabilizers](research/thm-pair-stabilizers.md) give a separate reset criterion. |
| Use a rooted deletion of high minimum rank | [Moving minimum cliques](research/thm-rooted-subcubic.md) | Minimum rank $n-o(n/\log n)$ suffices for subcubic reset, or $n-o(n)$ for [complete multipartite graphs](research/thm-rooted-parts.md). |
| Use short transitive returns | [Images or kernel classes](research/thm-transitive-returns.md) | [Rooted subalphabets](research/cor-rooted-returns.md) with each letter at minimum rank give subcubic reset at every rank. |
| Use a deletion with small parts | [Pairwise representatives](research/thm-rooted-double.md) | A rooted complete multipartite deletion with parts of size at most two gives subcubic reset even if a minimum word needs quadratic length. |
| Use transitive permutation letters | [Local transports and displacement](research/thm-local-returns.md) | Uniform $O(n^{8/3}(\log n)^3)$ with arbitrary singular letters. |
| Allow exceptions to transitivity | [Two partial entries](research/thm-orbit-residual.md) | One permutation orbit omitting $o(n^{2/3}/(\log n)^{20/3})$ states suffices for subcubic reset. |
| Compare all state diameters | [Finite rank loss](research/thm-finite-rank-loss.md) and [the cubic slope](research/thm-cubic-slope.md) | Test the [quadratic rank gap](research/thm-quadratic-rank-gap.md) and [separation of densities](research/cor-separated-densities.md). |
| Treat a target with three outputs | [Separating signatures](research/lem-separate-signature.md) → [residues](research/thm-three-residues.md) | Keep the same first image while changing one label. |
| Resume the current obstruction | [Pair orbits](research/main-pair-orbits.md) and [rank ratios](research/main-rank-ratios.md) | Compare [fibre capacity](research/thm-output-capacity.md) with the [cost of residues](research/thm-residue-selection.md). |
| Bound the coefficient for small diameter | [Three diameter ranges](research/thm-diameter-coefficients.md) | The first remaining profile for $\Delta=n^{o(1)}$ starts with [eight followed by four](research/note-orbit-gap.md) at the smallest allowed initial ratio. |
| Isolate a prescribed output | [Protection and erasure](research/main-selectors.md) | Match the two word orders on the same image. |
| Use a short selector | [Incidence and communication](research/main-incidence.md) and [joint tests](research/main-joint.md) | Track the same input labels across cuts. |
| Bypass individual rank drops | [Disjoint inverse sets](research/main-inverse.md) | Find one word missing many blocks. |
| Exploit a permutation with few cycles | [Cycle counts and flows](research/main-cycles.md) | Check the indegree or common flow hypothesis. |
| Exploit a short word with trees | [Two or three cycles](research/main-cancellation.md), [long periods](research/main-phases.md), [sparse counts](research/main-records.md) | Check the exceptional support or the integer cone in the fixed-count draft. |
| Control total cost by rank | [Compression barriers](research/main-compression.md) and [prefix costs](research/main-prefix.md) | Rankwise worst cases need compatible trajectories. |

## Problem 4 · Avoid or compress

For a reachable $S=Qv$ and $\varnothing\ne A\subsetneq S$ in a strongly connected synchronizing DFA, put $m=n-|S|$ and $q=n-|A|$. [The main route](research/main-problem4.md) gives both the binary and arbitrary-alphabet maxima. Through $m=5$ both are $\min(q,B_m)$ with $B_m=1,3,6,9,11,14$ respectively. For $m\ge6$ both are $q$ through $3m-1$. The unresolved range starts at $q=3m$.

| Objective | Read together |
|---|---|
| Exact values | [Codimensions zero to three](research/main-low-defect.md) (analytic), [four](research/main-four.md) and [five](research/main-five.md) (computer-assisted) |
| Attack $m=6$ | [Finite reductions](research/main-arrivals.md) and [ranks across sizes](research/main-budgets.md). The general interval is [17 through 24, capped by $q$](research/thm-six-interval.md). |
| Replace finite cases by lemmas | [Safe rows](research/main-short-pairs.md), [transversals and exits](research/main-transversals.md), [odd cycles](research/main-odd-cycles.md) and [large covers](research/main-cover.md) |
| Transfer a near-equality argument | [Mark contraction](research/main-protection.md), [entrance flags](research/main-entrances.md) and [local tests](research/main-binary-flags.md) |

## Other routes to the square

- [Reachable-image extension](research/main-extension.md) has quadratic local obstructions. The [best compatible policy](research/main-policy.md) and [full inverse history](research/main-history.md) questions remain separate.
- [Congruence lifts](research/main-quotients.md) constrain a state-minimal counterexample. [Residual-core reductions](research/main-rv26.md) lead to [reducible rank-two heads](research/main-e2.md). [Rank-two letters](research/main-rank-two.md) impose a different restriction.
- For actual letter hypotheses choose [permutations and units](research/main-permutations.md), [moving roots](research/main-roots.md), [one-cluster actions](research/main-clusters.md) or [stationary averages](research/main-stationarity.md).

## Separate extremal questions

[Anchor quotients](research/main-anchors.md) have an exact contiguous-window formula. [Shortest word languages](research/main-anchor-language.md) have a different stabilization threshold. [Figure 3](research/main-marked.md) concerns merging one specified state.

[Paper and code entry points](README.md) · [Computation guide](docs/RUNNING.md) · [PR integration record](docs/integration.md) · [Draft workflow](drafts/README.md)
