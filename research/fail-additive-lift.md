---
id: F-ADDITIVE-LIFT
status: refuted
statement: "A strongly connected four-state DFA with classes of size two has rt=3 but quotient threshold 1, refuting the additive lift rt≤rt(quotient)+(max class size−1)²."
requires: [D-ACTIONS]
---

# A stronger additive lift fails at the smallest possible state size

[Route](main-quotients.md) · Uses [D-ACTIONS](def-actions.md)

<a id="direct-attack-quotient-fiber-lift--a-stronger-additive-lift-fails-at-the-smallest-possible-state-size"></a>

**REFUTED:** the tempting assertion

    rt(A) <= rt(A/theta) + (max_i |C_i|-1)^2

even for strongly connected synchronizing A. At n=4 take

    a=[2,3,0,1], b=[1,0,0,0],
    C_0={0,1}, C_1={2,3}.

The quotient has a swapping letter a and a constant letter b, so its reset
threshold is 1. On Q, b yields {0,1}; a sends this set to {2,3}; then b
merges it. The word bab resets in three letters. No word of length at most
two resets: a preserves Q, b gives {0,1}, and both a and b preserve its
cardinality at the next step. Thus rt(A)=3>1+(2-1)^2=2. A is strongly
connected: from 0, b reaches 1, a reaches 2, and ba reaches 3.
The residual set must *move to another fiber* before it can merge.

This is state-minimal over arbitrary alphabets within the stated SC class.
At n=2 there is no proper nontrivial congruence. At n=3 such a congruence
has classes of sizes 2 and 1. The quotient is a strongly connected
two-state synchronizing DFA and therefore has a one-letter reset. If it
lands in the singleton class, it resets A. If it lands in the doubleton,
strong connectivity of the two-state quotient gives a one-letter move to
the singleton class, so A resets in at most two letters. That is the
proposed additive bound for max class size two. A complete unary/binary/
ternary n=3 scan independently checks 3714 qualifying ordered alphabet/
congruence designations with no violation; the all-alphabet minimum rests
on the preceding short proof.

The counterexample does not challenge (1): here M=2, so its valid bound
is rt(A)<=1+2=3, attained exactly. This shows why the proof counts
non-singleton subsets in *every* congruence class.

## Quotient cutoffs Q1 and Q2

**Q1 — REFUTED, arbitrary-alphabet SC state minimum n=4.** The proposed
additive quotient lift rt(A)<=rt(A/theta)+(b-1)^2, where b is the largest
congruence class, fails for a=[2,3,0,1], b=[1,0,0,0] and classes
{0,1}|{2,3}: rt(A)=3, rt(A/theta)=1, b=2. The valid all-class subset
count gives 1+M(theta)=3. At n<=3 the proposed lift holds for every
strongly connected synchronizing DFA by the singleton-class argument in
[A bounded-fiber quotient lift](lem-bounded-fiber-lift.md#direct-attack-quotient-fiber-lift); all alphabets up to three letters are also scanned.
This is not a counterexample to Cerny's square.

**Q2 — REFUTED, infinitely many states.** Replacing n-h+1 by n-h in
the short first-return alphabet theorem fails for the binary family in
[Short first returns, compression of a block, and a stronger quotient lift](thm-short-class-returns.md#direct-attack-short-return-quotient-lift), with h2 and every odd n>=5. Every shorter
return acts as a permutation; a constant return first appears at n-h+1.
This also attains the proved whole-class compression bound exactly.
The general-class cutoff statement already fails at its state minimum n3:
a=[2,2,0],b=[1,0,0],C={0,1}, with sole length-one return b and constant
return aa. Here the minimum class has size one. Requiring C to be a
minimum class still fails at its state minimum n4, with
a=[2,3,2,2],b=[1,0,0,1] and classes {0,1}|{2,3}: b and ab are
permutations, aab is constant. Direct SC/reset/return proofs are in
[Short first returns, compression of a block, and a stronger quotient lift](thm-short-class-returns.md#direct-attack-short-return-quotient-lift); no added 53-corpus certificate is claimed.
