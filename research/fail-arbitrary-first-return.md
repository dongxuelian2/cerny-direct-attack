---
id: F-ARBITRARY-FIRST-RETURN
status: refuted
statement: "In C₃ the proper reachable pair Qb={0,1} has only the identity first-return transformation even though baab resets the DFA."
requires: [T-SHORT-CLASS-RETURNS]
---

# Q3 — REFUTED, state minimum n3

[Route](main-quotients.md) · Uses [T-SHORT-CLASS-RETURNS](thm-short-class-returns.md)

**Q3 — REFUTED, state minimum n3.** Arbitrary reachable images need not
have a synchronizing first-return alphabet, even allowing ALL word lengths.
C3 with a=[1,2,0],b=[0,1,0],C=Qb={0,1} has only the identity return b:
a already gives a partial return. The full DFA resets by baab in four
letters. A proper set of size >=2 first exists at n3. This defeats the
attempt to apply the new quotient reduction directly to arbitrary images;
it does not refute e<=2n or Cerny.
