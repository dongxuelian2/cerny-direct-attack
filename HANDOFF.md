# Subcubic reset time · Research handoff

Read [the subcubic map](research/main-subcubic.md) first. For the unrestricted target $R_n=o(n^3)$ the main missing estimate is the number of exceptional entries in a nearly integral row. The [pair-orbit map](research/main-pair-orbits.md) and [rank profile](research/main-rank-ratios.md) give the two sides of that comparison. The target remains open.

## Pair orbits and individual selection

Start at [Theorem LXVII](research/thm-pair-fans.md) and [Theorem LXXIII](research/thm-prescribed-coordinate.md). On a hypothetical strongly connected cubic sequence, [Theorem XLIX](research/thm-polynomial-relation.md) gives a protected point in $Qv$ with $|v|\le n^{2-\xi}$ and horizon $B=n^{2-o(1)}$. For a fixed number of outputs, [(AG13)](research/cor-quadratic-exceptions.md) requires $n^{\xi/2-o(1)}$ exceptions when $t$ is empty. For small diameter the first rank plateau ending at $q_0$ gives an upper exponent approaching $2-q_0$. The inequality $2-q_0\ge\xi/2$ can still hold.

## The next research tasks

1. [Compare the exponents](research/note-orbit-gap.md). Can several companions be spread together? Include the equality case and check separation after the common suffix.
2. [Reach arbitrary diameter](research/note-uniform-partitions.md). A prefix averaged independently of the partition need not optimize any individual target.
3. [Use both word orders](research/note-extension-orders.md). Keep the same image for a lower bound on the size of a relation and a certificate avoiding prescribed inputs.
4. [Remove the integer-generator hypothesis](research/note-adaptive-averaging.md) or [force the extra invariant](research/note-joint-kernel.md) in the common reading representation.
5. Parallel approaches study [time outside the communicating pairs](research/note-external-pairs.md), [incidence separators](research/note-incidence-separator.md), [several surviving hits](research/note-multiple-hits.md) and [cost per simultaneous merger](research/note-tuple-rate.md).

## Notation

[Three rank scales](research/def-reset-scales.md) · [Stable images](research/def-reset-profile.md) · [Merger thresholds](research/lem-tuple-gaps.md) · [Cycle exponents](research/def-count-exponent.md). All lengths count original letters. The symbol $R(p)$ in the rank-profile route denotes normalized rank, distinct from $R_n$, the maximum reset threshold.

## Integer ratios and the length of a constant interval

[Theorem LIX](research/thm-integer-ratios.md) constrains rank ratios at continuity points. [Width at most one](research/cor-width-one.md) → [exclude the first three ratios at early exponents](research/thm-fourth-hit.md). With $\Delta=n^{o(1)}$, [a strict drop before quadratic time](research/cor-early-rank-drop.md) makes $R(1+)/\alpha$ composite.

## Two consequences of protection of an output

[Small relations](research/thm-polynomial-relation.md) have coefficient sum zero over every field. [Forward erasure](research/thm-forward-erasure.md) permits a common prefix for inconsistent equations avoiding a prescribed set. Budget their word lengths separately.

## The proof for arbitrary fixed cycle count

The [Theorem XLI draft](research/thm-few-cycles.md) applies to one word of length at most $n^{1-\eta}$, arbitrary trees and periods, and fixed $k$ or $k^2\log(2k)=o(\log\log n)$. It uses [an average of words in an integer cone](research/thm-integer-cone.md). The direct inputs are [incidence](research/lem-incidence.md), [the short target estimate (K1)](research/lem-quantitative-fibre.md) and [the suffix comparison (Q1)](research/lem-suffix-domination.md). The [route map](research/main-records.md) separates the draft from the [one-main-cycle theorem](research/thm-exceptional-cycles.md) and [bounds for special periods](research/main-phases.md).

## A test for a single row

[Marked groups](research/thm-universal-records.md) give sparse inverse sets on one image. The [single-row argument](research/thm-row-obstruction.md) asks whether one can restore a simple nonnegative row after averaging. Control changes on parts of each count, including during the first iteration.

## The current proof

For the cubic coefficient, [Theorem VIII](research/thm-one-ninth.md) gives $<1/9$. The latest [proof draft of Theorem XVII](research/thm-five-doublings.md) proposes $\limsup R_n/n^3<111/1000$. Start at [the kernel map](research/main-kernel.md). The [earlier review](docs/reset-review.md) preserves the mixing, reachable-pair and analytic envelope calculations. The [manuscript](papers/reset-bound/main.tex) still treats (M8).

## Verification and safeguards

Run from the repository root with assertions enabled.

```sh
python3 run.py script scripts/direct_attack/check_skew_reset_bound.py
python3 run.py script scripts/direct_attack/check_mixing_bound.py
python3 run.py script scripts/direct_attack/check_kernel_bound.py
python3 run.py script scripts/direct_attack/check_count_transport.py
```

All four programs were rerun. See [the rational box totals](research/calc-kernel-boxes.md), [the finite test domains](research/calc-count-transport.md) and [the running guide](docs/RUNNING.md). For mathematical review prioritize (M1) to (M2), the antichain use in (I4), smoothing in (T10), the shared suffix in (T4) and the order of limits in (T18).

- Many individual $o(n)$ exceptions can have a linear union. Use a fixed finite family or prove uniformity.
- Pair merge time can increase after a word acts on both states. Different pairs may require different words.
- A cycle point can have extra predecessors. Under $0\mapsto1$, $1\mapsto0$, $2\mapsto0$ the point $0$ has two. See [Proposition XIII](research/prop-add-passing-point.md) for the valid transfer.
- Repeating a subquadratic word a linear number of times can exceed a quadratic budget. The linear certificate lower bound from [(I4)](research/prop-column-elimination.md) requires a linear selector.

The [integration record](docs/integration.md) links the source commits. See [the earlier cycle work](research/main-cycles.md), [the stable-image obstructions](research/main-subcubic.md), [Gu](https://doi.org/10.5281/zenodo.25196201) and [Szykuła](https://arxiv.org/abs/2608.24245).
