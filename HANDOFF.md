# Subcubic reset time · Research handoff

Read [the subcubic map](research/main-subcubic.md) first. For the unrestricted target $R_n=o(n^3)$ the main missing estimate is the number of exceptional entries in a nearly integral row. The [pair-orbit map](research/main-pair-orbits.md) and [rank profile](research/main-rank-ratios.md) give the two sides of that comparison. The target remains open.

## Rank comparisons at arbitrary diameter

[Finite rank loss](research/thm-finite-rank-loss.md) and the [quadratic gap](research/thm-quadratic-rank-gap.md) constrain how quickly the minimum subcubic density can be reached. The [cubic slope](research/thm-cubic-slope.md) gives a [fixed price](research/cor-cubic-price.md) and a [strict gap at linear length](research/cor-separated-densities.md). If the subquadratic minimum density is already $\alpha$, all but $o(n)$ points of a minimizing image are individually protected on a common quadratic interval. The exceptional points can still support mergers.

## Pair orbits and individual selection

[Two prefixes](research/thm-one-remaining-output.md) give a linear budget when a prescribed first image leaves only one output for the companions. [Compulsory residues](research/lem-residue-mergers.md) force a real rank loss. [Separate budgets](research/thm-residue-selection.md) pay for these losses on a longer window than the one used for separation. For three outputs [one separated signature](research/lem-separate-signature.md) and [possible single hits](research/thm-singleton-partners.md) give [a nearly linear cost](research/thm-three-residues.md) for small errors. [Half-integral covers](research/thm-two-remaining-outputs.md) handle an unweighted hit. For more outputs see [Theorem LXXIII](research/thm-prescribed-coordinate.md).

## The next research tasks

1. [Compare the exponents](research/note-orbit-gap.md). Compare the separate lifetimes of the three outputs. At four outputs a pair may supply a compulsory sum even after individual signatures have been separated.
2. [Reach arbitrary diameter](research/note-uniform-partitions.md). A prefix averaged independently of the partition need not optimize any individual target.
3. [Use both word orders](research/note-extension-orders.md). Keep the same image for a lower bound on the size of a relation and a certificate avoiding prescribed inputs.
4. [Remove the integer-generator hypothesis](research/note-adaptive-averaging.md) or [force the extra invariant](research/note-joint-kernel.md) in the common reading representation.
5. Parallel approaches study [time outside the communicating pairs](research/note-external-pairs.md), [incidence separators](research/note-incidence-separator.md), [several surviving hits](research/note-multiple-hits.md) and [cost per simultaneous merger](research/note-tuple-rate.md).

## Notation

[Three rank scales](research/def-reset-scales.md) · [Stable images](research/def-reset-profile.md) · [Merger thresholds](research/lem-tuple-gaps.md) · [Cycle exponents](research/def-count-exponent.md). All lengths count original letters. The symbol $R(p)$ in the rank-profile route denotes normalized rank, distinct from $R_n$, the maximum reset threshold.

## Integer ratios and the length of a constant interval

[Integer rank ratios](research/thm-integer-ratios.md) and [signed rank loss](research/thm-rank-loss.md) give [linear discrepancy](research/thm-linear-discrepancy.md). [Simultaneous thinning](research/thm-simultaneous-thinning.md) converts a common law to an image with bounded counts. [Fibre capacity](research/thm-capacity-quantization.md) and [the output bound](research/thm-output-capacity.md) control the number of surviving outputs. [Residue windows](research/thm-residue-windows.md) exclude six followed by three for $\limsup\log_n\Delta<1/10$. See [the resulting coefficients](research/thm-diameter-coefficients.md).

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
python3 run.py script scripts/direct_attack/check_capacity_selection.py
python3 run.py script scripts/direct_attack/check_rank_product.py
python3 run.py script scripts/direct_attack/check_half_cover.py
```

The new checks cover [capacity and selection](research/calc-capacity-selection.md), [rank products](research/calc-rank-product.md) and [half-integral covers](research/calc-half-cover.md). See [the rational box totals](research/calc-kernel-boxes.md), [the finite test domains](research/calc-count-transport.md) and [the running guide](docs/RUNNING.md). For mathematical review prioritize (M1) to (M2), the antichain use in (I4), smoothing in (T10), the shared suffix in (T4) and the order of limits in (T18).

- Many individual $o(n)$ exceptions can have a linear union. Use a fixed finite family or prove uniformity.
- Pair merge time can increase after a word acts on both states. Different pairs may require different words.
- A cycle point can have extra predecessors. Under $0\mapsto1$, $1\mapsto0$, $2\mapsto0$ the point $0$ has two. See [Proposition XIII](research/prop-add-passing-point.md) for the valid transfer.
- Repeating a subquadratic word a linear number of times can exceed a quadratic budget. The linear certificate lower bound from [(I4)](research/prop-column-elimination.md) requires a linear selector.

The [integration record](docs/integration.md) links the source commits. See [the earlier cycle work](research/main-cycles.md), [the stable-image obstructions](research/main-subcubic.md), [Gu](https://doi.org/10.5281/zenodo.25196201) and [Szykuła](https://arxiv.org/abs/2608.24245).
