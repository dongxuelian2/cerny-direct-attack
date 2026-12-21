---
id: F-PAID-RETURNS
status: computer-assisted
statement: "On {0,…,4}, c=[1,4,3,0,2] and f=[4,0,3,1,3] of costs 2 and 3 have minimum reset cost 25. Adding A=[0,1,2,4,3] of cost 1 lowers it to 24. With one entry letter the six-state totals are 26 and 25."
requires: [L-ALMOST-CIRCULAR-RETURNS]
---

# The paid c/f-only square shortcut fails at the retained n6 example

[Route](main-clusters.md) · Uses [L-ALMOST-CIRCULAR-RETURNS](lem-almost-circular-returns.md)

<a id="direct-attack-two-letter-almost-circular-route--the-paid-cf-only-square-shortcut-fails-at-the-retained-n6-example"></a>

On its S={0,1,2,3,4}, the actual rows are

    c=[1,4,3,0,2], cost2; f=[4,0,3,1,3], cost3;
    A=[0,1,2,4,3], cost1.

The exact weighted reset cost using ONLY c/f is25. Prepending the entering
original a makes26, ABOVE the square25. Adding the actual A return gives
exact cost24, with entering a giving25. Thus synchronization of the two
cheap returns does not suffice for the proposed paid square certificate;
retaining other cheap original returns is essential even at six states.
This is a **REFUTED c/f-only method shortcut**, not a Cerny counterexample.
The finite weighted shortest costs are checked by complete subset Bellman
certificates, independently of discovery Dijkstra. The all-n cost theorem
for the full return monoid is still OPEN. No FORMALLY VERIFIED claim.

Completed finite independent audit:ALL872 normal-form permutations n3..7,
685 synchronizing inputs,277020 positive-cost subset Bellman edge controls
and173987 literal particle/letter controls. The entered c/f-only budget
exceeds the square in100 finite inputs, including the exact n6 obstruction.
Eight corruptions are rejected. This finite scope is COMPUTATIONALLY
VERIFIED, not an all-parameter computational or formal proof.  Native builds remain8. The all-n synchronization equivalence is
PROVED paper; the full-return paid square theorem remains OPEN.
The subsequent [Every square reset of Cerny requires a long cyclic run](thm-long-run.md#direct-attack-bounded-cerny-returns-obstruction) refutes the fixed
THREE-return square shortcut as well: on ordinary Cerny n4 it costs11
after entering, above9. Indeed, for EVERY n>=4 the entire return pool
b^j a capped by j<n-1 must exceed the square. The all-length return
monoid and the class's general original-alphabet square bound remain
OPEN. The qualitative synchronization equivalence above is unchanged.
