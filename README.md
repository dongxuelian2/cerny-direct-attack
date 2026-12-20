# Černý conjecture and synchronizing automata

This repository studies synchronizing automata, subset compression, and the
avoid-or-compress problem. Let `n` be the number of states, `s = n − m` the
size of the initial image, `r` the size of the protected subset, and
`q = n − r`. The extrema below concern strongly connected synchronizing
finite automata, reachable images, and `1 ≤ r < s`; the binary extrema
restrict the alphabet to two letters.

## Results

- [A common rank budget over all sizes](PROOF.md#problem4-all-size-budget) measures repeated and unused dimensions across defects. Both are exactly $m-2$ in the sharp two-block family, for every choice of shortest fault words.
- [Propagation without a clique partition](PROOF.md#problem4-uncovered-propagation) bounds the next gain by the later of an omission and the last pair appearance. [A reachable family](PROOF.md#problem4-no-state-shortcut) has delay $3m-4$ and no faster state arrivals at the first larger size.
- [Time saved by later compatible sets](PROOF.md#problem4-paid-flag) gives a rank budget across defects and an integral basis from one shortest word. On the two-block family a later row saves exactly the letter lost by charging the first larger set alone.
- [The integral deadline](PROOF.md#problem4-integral-deadline) gives compression or a compatible $(s+1)$-set by $\lfloor3m/2\rfloor$ for $n\ge2m$, $m\ge2$, unless a triangle of $G_m$ contains an immediate collision pair. [Integrating cover ranks](PROOF.md#problem4-integrated-rank) bounds the fractional gain at every safe time.
- [The exact gap on odd support](PROOF.md#problem4-odd-support-gap) allows triangles. With $2m-1$ nonisolated vertices at depth $m$, the fractional gain before an integral gain is zero or one half, and compression or an integral gain follows by $\lfloor(3m+1)/2\rfloor$ for $n\ge2m$, $m\ge2$.
- [One forest for all rows and word images](PROOF.md#problem4-common-forest) counts the deficit by connected components. At the half-integral cut with a compatible gain, the last pairs in the larger set share a path of length at least two.
- [Common labels](PROOF.md#problem4-label-components) give a rank budget for all inverse cliques over a word interval. [Integral charges](PROOF.md#problem4-integral-charges) localize the fractional gap and [bound expansion](PROOF.md#problem4-transport-expansion) on every word image.
- [The rank alternative](PROOF.md#problem4-critical-cut-rank) holds through depth $m+1$ for any candidate with $m\ge6$, $n\ge2m$ and $c(S)\ge3m$. Either a larger independent set exists or the independent $s$-sets have row rank at most $2m-2$ in the indicated graph.
- [Simultaneous fibre restoration](PROOF.md#problem4-fibre-budget) couples the mass gap, ranks and missing outputs across cuts. A [family of numerical profiles](PROOF.md#problem4-scalar-obstruction) at every defect $m\ge6$ admits delay $3m$ with equal masses at every complementary cut. The required letter actions contradict the neighbourhood bound.
- [Global reset time through disjoint inverse sets](global/PROOF.md) gives two equivalent formulations of cubic delay, a description of minimizing images, and a subcubic bound under a return condition. The [remaining inequality](global/PROOF.md#target) concerns one word acting on a disjoint family of fixed-size sets.

- [First appearances and an exact finite optimization](PROOF.md#problem4-arrival-cutoff) reduce the arbitrary-alphabet maximum at each defect to bounded size. At defect six the linear conjecture reduces to pure compression of [reachable 15-sets on 21 states, or arbitrary 11-sets on 17 states](PROOF.md#problem4-arrival-hajnal).
- [Recursion across defects](PROOF.md#problem4-refill), [fractional occupancy](PROOF.md#problem4-fractional-clique) and [two-sided rank bounds](PROOF.md#problem4-two-sided-occupancy) apply in arbitrary defect. The [matching overlap](PROOF.md#problem4-matching-overlap) and [rotation](PROOF.md#problem4-rotation-entry) theorems prove the linear bound under their stated hypotheses.
- [Alex Strugacz's computation and its extension](PROOF.md#problem4-strugacz-strip) give the binary value 17 for every `m=6, n-r=18`. The arbitrary-alphabet interval there is 17–18.
- **Codimension three, paper proof:** for `n ≥ 5` and `1 ≤ r < n − 3`,
  `F_bin(n,n−3,r) = F(n,n−3,r) = min(q,9)`. For `n ≥ 6`, the upper
  compression bound follows from the short-pair classification, trajectory
  ranks, and the action of the original letters. Binary constructions give
  the matching lower bound.
- **Codimension four, computer-assisted proof:** for admissible `n,r`,
  `F_bin(n,n−4,r) = F(n,n−4,r) = min(q,11)`.
- **Codimension five, computer-assisted proof:** for admissible `n,r`,
  `F_bin(n,n−5,r) = F(n,n−5,r) = min(q,14)`.
- [Subcubic reset bounds from cycle counts](PROOF.md#subcubic-cycle-counts) use either an indegree bound or comparable flows across cuts. The [inverse theorem](PROOF.md#cycle-gap) gives a common integer conservation law under cubic delay.

The upper bounds in codimensions four and five combine mathematical reductions
with exhaustive finite computations; binary constructions give the matching
lower bounds. The general Černý conjecture and the complete exact extrema
for `m ≥ 6, q ≥ 3m` remain open.

## Proofs and paper

- [Paper source](papers/problem4/main.tex): exact results, constructions,
  and computer-assisted proofs for codimensions four and five, with the
  codimension-three compression proof in an appendix.
- [Codimension-three proof](PROOF.md#problem4-codimension-three-upper-proof):
  nine short-pair types and `c(S) ≤ 9`; the
  [rank and image lemmas](PROOF.md#problem4-paper-three-domain-ranks) give
  a paper argument.
- [Independent codimension-three lemmas](PROOF.md#problem4-defect-three-independent-lemmas):
  five-cycle exit and compact-layer core arguments; their
  [controls](docs/RUNNING.md#codimension-three-independent-controls) provide
  cross-checks.
- [Research body](PROOF.md): computational reductions, coverage, auxiliary
  lemmas, and structural results.
- [Running guide](docs/RUNNING.md): paper compilation, verification programs,
  and commands for larger computations.

## Run

Python 3.10+ and a C++17 compiler are used for the research programs.
`run.py` is the entry point; paper compilation and enumeration are separate.

```sh
python3 run.py upper
python3 run.py script scripts/problem4/check_paper_rank_reductions.py
python3 run.py script scripts/problem4/check_type6_single_exit_lemma.py
python3 run.py open-point
```

The [running guide](docs/RUNNING.md) explains the expected cost and output of
these commands. Temporary build artifacts are stored under `build/`. The code
is distributed under the MIT license.
