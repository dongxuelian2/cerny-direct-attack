---
id: F-STABILITY-WITHOUT-CONNECTIVITY
status: refuted
statement: "Without strong connectivity f=(0,0,2),g=(0,2,2) have only corank-one kernels but 01 and 12 merge while 02 never merges. The kernel 01 is unstable."
requires: [D-ACTIONS]
---

# SK1 — REFUTED, PROVED paper n3, state-minimal for a defect-one kernel

[Route](main-quotients.md) · Uses [D-ACTIONS](def-actions.md)

**SK1 — REFUTED, PROVED paper n3, state-minimal for a defect-one kernel.**
Without SC, a defect-one letter kernel need not be stable, and even when
ALL letters have corank<=1 mergeability need not be transitive. The rows
f=(0,0,2),g=(0,2,2) merge01/12 respectively, while02 is a deadlock;
01 g=02. Every n2 defect-one letter is constant, so its kernel is stable
under ANY alphabet. [Stable kernels and the canonical group quotient](thm-stability-quotient.md#direct-attack-corank-one-stability-quotient) includes the exact
complete monoid check and states the required SC condition. Stable-kernel
existence or iterative quotient rounds alone still give no short-word cost.
