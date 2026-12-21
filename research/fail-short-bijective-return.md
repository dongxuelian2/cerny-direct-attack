---
id: F-SHORT-BIJECTIVE-RETURN
status: proved
statement: "For two congruence classes of equal odd size h=2t+1 with t≥1, there are strongly connected synchronizing binary DFAs requiring a return length cutoff of h+1 to synchronize a class. The graph of bijective class transitions lacks strong connectivity."
requires: [T-RETURN-MONOID]
---

# Q4 — REFUTED, infinitely many equal two-class examples

[Route](main-quotients.md) · Uses [T-RETURN-MONOID](thm-return-monoid.md)

**Q4 — REFUTED, infinitely many equal two-class examples.** The
synchronizing return cutoff need not be <=2m-1 without a strongly
connected graph of bijective class edges. For m2,h=2t+1 the
Fine--Wilf color construction in [Short return monoids with bijective transport between equal classes](thm-return-monoid.md#direct-attack-bijective-fiber-return-monoid)
requires cutoff h+1=n-h+1. It is a strongly connected synchronizing
binary DFA and the class sizes are equal. Thus equality of class
sizes alone does not give a cutoff depending only on m.
