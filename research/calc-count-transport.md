---
id: C-COUNT-TRANSPORT
status: computer-assisted
statement: "Exact finite examples in check_count_transport.py verify the displayed subcolumn, rotation, suffix, rounding, rank-error and protected-point identities on the enumerated inputs, including all 4,096 family and size choices for rank-at-most-two nonempty edges on four points."
requires: []
---

# Finite controls for transport, rank comparison and point selection

[Route](main-records.md)

From the repository root with assertions enabled, run

```sh
python3 run.py script scripts/direct_attack/check_count_transport.py
```

The [program](../scripts/direct_attack/check_count_transport.py) checks exact examples. These counts were reproduced together in the integration run. Each control tests a particular identity or construction. None verifies an asymptotic conclusion.

| Operation | Cases | Scope |
|---|---:|---|
| [Adjustment on parts of a column](lem-fit-counts.md) | 543,780 | Subcolumns on solution segments |
| [Target and rotation pairs](lem-first-records.md) | 657 | Repeated mergers |
| [Iteration thresholds](lem-record-iteration.md) | 2,208 | Adjacent exponents |
| [Suffix comparison (Q1)](lem-suffix-domination.md) | 90 | Exact packet mass comparisons |
| [Lifted columns](prop-clean-references.md) | 249 | (AB3) and (L7), repeated labels, overlapping periods, deficient counts and perturbed references |
| [Coupling (AD1)](lem-stable-coupling.md) | 12 | More rounds than states |
| [Common prefix (AD5)](thm-common-prefix.md) | 205 | Pullbacks of one integer certificate |
| [Signed estimates (AE7) and (AE8)](thm-integer-ratios.md) | 65,856 | Pairs of signed rank errors |
| [Half-integral rounding](lem-half-integers.md) | 664 | Simultaneous sums of singletons and pairs |
| [Limits of rounding](thm-two-group-rounding.md) | 864 | Incompatible chains of triples and pairs |
| [Minimal transversals](lem-transversal-union.md) | 4,096 | All stated family and size choices on four vertices |
| [Growth at a protected point](thm-pair-fans.md) | 3,081 | Largest independent neighbourhoods |
