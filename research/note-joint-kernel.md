---
id: N-JOINT-KERNEL
status: blocked
statement: "The selector exclusion by forcing λ to vanish on ker P₀ in (J4) needs a further invariant. Linear identities on short words alone do not supply support identities."
requires: [R-JOINT-FUNCTIONAL]
---

# The kernel of the simultaneous representation

[Route](main-joint.md) · Uses [R-JOINT-FUNCTIONAL](cor-joint-functional.md)

Study the kernel of the map $P_0$ in [(J4)](cor-joint-functional.md). The lift preserves
every relation among at most $J=\Omega(n)$ short inverse columns
and carries all the simultaneous readings of [(J3)](thm-joint-dimension.md). Determine
whether these local identities force the functional $\lambda$
to vanish on the kernel. A positive result excludes the linear
selector case. Extending a finite Hankel matrix by stabilization
alone recovers all **linear** identities on short words. Equations
saying that a readout has a specified support are nonlinear.
Appending a constant coordinate to an ordinary inverse column
illustrates the issue.

Try to use second moments of an inverse column $b_U$ together
with its class $[e_U]$. At a fixed vertex $p\in Y$ only boundedly
many tests contain $p$, so their classes are linear functions
of $b_U$ on that star by [Lemma XIX](lem-erasure-relations.md). Multiplying by $b_U(p)$
gives a quadratic identity on all tests. The hard step is to
extend a useful set of these identities in $o(n^2)$ time.
The naive tensor square has quadratic dimension. [(J1)](lem-sparse-coordinates.md) gives
common sparse coordinates and the erasure argument treats
linear relations. Check exactly which bilinear relations survive
the erasures. The non-selector case in task C is also needed
for the unrestricted goal.
