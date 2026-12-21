---
id: N-EXTENSION-ORDERS
status: blocked
statement: "On one image, (AA15) controls sizes of inconsistent short relations and (AC2) controls deletions. A compatible family of finite-valued positive solutions off the exceptional inputs with uniform o(1) test error remains missing."
requires: [T-POLYNOMIAL-RELATION, T-FORWARD-ERASURE, T-PERSISTENT-TESTS, R-JOINT-FUNCTIONAL]
---

# Compatibility between the two orders of extension

[Route](main-selectors.md) · Uses [T-POLYNOMIAL-RELATION](thm-polynomial-relation.md), [T-FORWARD-ERASURE](thm-forward-erasure.md), [T-PERSISTENT-TESTS](thm-persistent-tests.md), [R-JOINT-FUNCTIONAL](cor-joint-functional.md)

Start from [(AA13)](cor-quadratic-protection.md), [(AA15)](thm-polynomial-relation.md) and [(AC2)](thm-forward-erasure.md) on the **same image**.
Over any field, a short inconsistent relation must be large
and the error family of every proposed solution must require
many points to hit. The word action preserves all the small
relations. Search for a simultaneous constraint on the joint
readings [(J4)](cor-joint-functional.md) using these two facts. Solving a sparse system
at one cut leaves the compatibility between cuts open.

For the linear selector regime first work on [(J6)](thm-persistent-tests.md). At each
prefix of a word of length $o(n^2)$, all but $o(n)$ input points
retain their original incident tests, each with some continuation.
In [(AC2)](thm-forward-erasure.md) the prescribed inputs may be chosen after this exceptional
set is known. A sufficient result would be finite-valued positive
weights off the exceptional set with uniform $o(1)$ test error
as in the consequence of [(AC2)](thm-forward-erasure.md). Track how many exceptions each
application introduces. For the general sequence use the second
scale of [(AA13)](cor-quadratic-protection.md) to budget $n^{\xi/2}$ deletions and repetitions.
The first scale alone can give arbitrarily slow growth of the
number of affordable repetitions.
