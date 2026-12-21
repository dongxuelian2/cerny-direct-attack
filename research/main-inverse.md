# Disjoint inverse sets and cubic delay

[All topics](../main.md)

## Target

Replace the global subcubic problem by simultaneous avoidance of many disjoint blocks. For a family $\mathcal F$ let $D_{\mathcal F}(w)$ count its members missed entirely by $Qw$.

## Current Result

Under positive cubic delay a [finite slope](thm-cubic-slope.md) allows a [fixed price](cor-cubic-price.md) at the subcubic minimum density $\alpha$. The same word supplies an independent image and a partition into unavoidable fibres through a fixed quadratic window. This gives [a strict separation at linear length](cor-separated-densities.md).

[The packing equivalence](thm-packing.md) identifies subsequential cubic delay with a linear family of disjoint fixed-size blocks for which $D_{\mathcal F}(w)\le C|w|/n^2$ for **every** word. Therefore [unbounded normalized efficiency](goal-packing.md) uniformly over each fixed block size would prove the target. [T-WEIGHTED-PACKING](thm-weighted-packing.md) gives a weighted fibre formulation under strong connectivity.

## Proof Routes

- **Minimal obstruction.** [Minimize block size](lem-minimal-packing.md) → [compose minimizing words](lem-minimizing-composition.md). These use the subcubic word budget.
- **Weighted tests.** [One law and mass row](thm-weighted-packing.md) → [a single realized partition on a prescribed window](lem-single-partition.md) → [inverse antichain](lem-inverse-antichain.md). Use [diameter avoidance](lem-diameter-avoidance.md) before composing tests.
- **Independent positive route.** [T-RANDOM-RETURNS](thm-random-returns.md) proves subcubic reset from laws on returns of length $d$ with $d\log n=o(n^2)$ and uniformly vanishing omission probability on the stable image.

## Obstructions

[Lift and increment tests](lem-packing-tests.md) constrain what can be deduced from repeated copies and one-step growth. A word of length $o(n^3)$ can exceed the entire quadratic window. An average discrepancy for each fixed word cannot be maximized fibre by fibre.

## Next Steps

Seek [a common avoiding word](note-common-avoidance.md) across many inverse blocks. First test the least possible block size, then ask if the actual inverse diameters permit shorter intervals in [T-INTERVAL-AVOIDANCE](thm-interval-avoidance.md). See [inverse incidence](main-incidence.md) for short selectors and [one labelled system](main-joint.md) for shared prefixes and suffixes. [Protection](main-selectors.md) also works without a linear selector.
