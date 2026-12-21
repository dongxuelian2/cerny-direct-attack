---
id: Q-FULL-HISTORY
status: conjectured
statement: "In a synchronizing DFA every globally shortest reset w should satisfy |w|≤(n−1)(d−1), where d is the real rank of all inverse suffix indicators including the singleton and Q."
requires: [L-BOOLEAN-CAPACITY, T-HISTORY-FEASIBILITY]
---

# A rank bound for all shortest full histories

[Route](main-history.md) · Uses [L-BOOLEAN-CAPACITY](lem-boolean-capacity.md), [T-HISTORY-FEASIBILITY](thm-history-feasibility.md)

<a id="direct-attack-failed-conjectures"></a>
<a id="direct-attack-failed-conjectures--adversarial-conjecture-ledger"></a>

Statuses refer to the precise statements below, not to neighboring conjectures.

**FH1 — OPEN general ALL-shortest full-history cost/rank bound.**
For raw rank d including singleton/Q/ALL literal intermediates, the
claim |w|<=(n-1)(d-1) is now PROVED paper when d<=3, and d4/n>=5,
by [Boolean capacity of a shortest full inverse history](lem-boolean-capacity.md#direct-attack-full-history-boolean-capacity). Every other range remains OPEN;
the existential version is a separate weaker statement. Boolean-space
sharpness is not a DFA counterexample. The98648-neighbor negative
pressure archive is EXPLORATORY, not a universal or independently
audited computation. Prior positive-linear-stage dimension conjectures
remain REFUTED and are not restored by this conditional cost bound.
