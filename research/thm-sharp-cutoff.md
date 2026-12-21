---
id: T-SHARP-CUTOFF
status: proved
statement: "For every odd t≥3 there is a strongly connected synchronizing DFA with classes of sizes 2,t in which first returns of length ≤n−2 do not synchronize the two-state class."
requires: [D-ACTIONS]
---

# The return cutoff is sharp; a shorter universal repair fails

[Route](main-quotients.md) · Uses [D-ACTIONS](def-actions.md)

<a id="direct-attack-short-return-quotient-lift--2-the-return-cutoff-is-sharp-a-shorter-universal-repair-fails"></a>

For each odd `t>=3`, let C={0,1}, O={2,...,t+1}, n=t+2. Let

    a(0)=2, a(1)=3, a(2+j)=2+(j+1 mod t);
    b(0)=0, b(1)=1, b(2+j)=j mod 2.

The two-class partition C|O is a congruence. A is SC: a cycles O,
b reaches both members of C, and a exits C. The word `b a^t b`
resets A, so it synchronizes.

Every first return is either b or `a^(k+1) b`. For k<=t-2, the two
outside trajectories have indices k,k+1 without wrapping and have
different b-colors. These return maps are permutations of C. At
k=t-1, the indices t-1 and 0 both have color zero, and `a^t b`
is constant. Therefore the cutoff `n-h=d=t` yields a nonsynchronizing
reduced automaton, whereas `n-h+1=t+1` first admits a constant letter.

Thus replacing the cutoff in (1) by `n-h` is **REFUTED** at arbitrarily
large n. These are not image-extension counterexamples: C=Qb has e(C)=1.
The lower obstruction concerns the whole return alphabet, not a claim
that every individual long return word must be shortened to the same map.

The cutoff refutation has an even smaller general-class witness, proved
directly: at n=3 take a=[2,2,0], b=[1,0,0], C={0,1}, O={2}.
The partition is a congruence, the DFA is SC, and baa resets Q. The only
length-one return is the transposition b; aa is a constant return of
length two. Thus cap n-h=1 fails, while n-h+1=2 works. This n3 witness
is state-minimal for the general class statement, since h>=2 and h<n.
C is not a MINIMUM class here. For a minimum-class witness at its own
state minimum n4, take a=[2,3,2,2], b=[1,0,0,1], classes {0,1}|{2,3}.
It is SC and baab resets Q. The first returns of length at most two
are b and ab, both permutations; aab is constant at length three.
These small witnesses concern the return cutoff. Their whole-class
compression costs are 1 and 2, respectively, so they do not attain
the n-h+1 compression upper bound. The infinite odd-t family does.
These additional minima have direct paper proofs; the 53-record matrix
certificate count above refers to the separate sampled/control corpus.

Dropping the nonsplitting assumption is even more decisive. In C_3 take
`a=[1,2,0]`, `b=[0,1,0]`, and the actual image C=Qb={0,1}.
Its a-image {1,2} partially meets C, so no first return can start with a.
The b-image is C and b acts there as the identity, so the ONLY first
return is b. The all-length first-return alphabet is nonsynchronizing,
although `b a a b` resets A in four letters. Thus the assertion that
arbitrary reachable images have a synchronizing return alphabet is
**REFUTED**, even with no word-length cutoff. It is state-minimal because
a proper set of size >=2 first exists at n=3.
