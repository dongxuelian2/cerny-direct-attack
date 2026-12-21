---
id: F-TERMINAL-DEPTH
status: computer-assisted
statement: "A six-state strongly connected synchronizing binary DFA can have rt=19 with state 5 isolated in the graph of pairs merged within six letters. Connectivity first occurs at depth seven."
requires: [D-ACTIONS]
---

# T3 — REFUTED at a smaller finite n6; no state-minimum claim

[Route](main-quotients.md) · Uses [D-ACTIONS](def-actions.md)

**T3 — REFUTED at a smaller finite n6; no state-minimum claim.**
The graph of pairs merged by original words of length<=n need not be
connected in an SC synchronizing DFA. A binary rank6/5 witness has state5
isolated through length6, connectivity7 and rt19<25. The existing n9
Figure3 data already refuted this universal n cutoff; the new ordinary
word/set checker supplies a smaller retained witness, not a new general
method obstruction or all-n threshold. See [Forward kernel congruence and terminal merge graphs have different boundaries](lem-forward-kernels.md#direct-attack-original-kernel-graph-boundary).
