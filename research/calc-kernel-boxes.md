---
id: C-KERNEL-BOXES
status: computer-assisted
statement: "Exact rational subdivision verifies the (T15) enclosure in 3,626 terminal boxes with ≤5 removals, the (W4) enclosure in 2,239 with ≤8 removals, both initial iterations and all five time doublings."
requires: []
---

# Rational comparisons for the kernel and doubling arguments

[Route](main-kernel.md)

From the repository root, keep Python assertions enabled.

```sh
python3 run.py script scripts/direct_attack/check_kernel_bound.py
```

The [checker](../scripts/direct_attack/check_kernel_bound.py) uses exact fractions. It bisects unresolved boxes along the widest scaled coordinate. It checks the two removal budgets and the final doubling comparisons. This covers the finite arithmetic used in [Theorem VIII](thm-one-ninth.md) and [Theorem XVII](thm-five-doublings.md). The analytic estimates giving the parameter domain and the exchange of limits must be justified separately in the proofs.

```text
Verified 3626 rational boxes with at most 5 removals each.
Verified 2239 rational boxes with at most 8 removals each.
Verified both initial bounds and 5 time doublings.
```
