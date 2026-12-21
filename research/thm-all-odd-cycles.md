---
id: T-ALL-ODD-CYCLES
status: proved
statement: "In any synchronizing DFA with P_h=C_{2k+1} plus arbitrary isolates, k≥3, every (n−k−1)-set compresses within h+k+2."
requires: [T-CYCLE-EXIT, L-INTERLACING, L-SEVEN-CLOSURE]
---

# A uniform improvement on odd-cycle short-pair graphs

[Route](main-odd-cycles.md) · Uses [T-CYCLE-EXIT](thm-cycle-exit.md), [L-INTERLACING](lem-interlacing.md), [L-SEVEN-CLOSURE](lem-seven-closure.md)

<a id="problem4-odd-cycle-all-lengths-bound"></a>

In a synchronizing automaton, if any isolated vertex is added to P_h=C_(2k+1), then for every set S of size n−k−1, the following condition is satisfied:

$$
 \boxed{c(S)\le h+k+2\qquad(k\ge3).}\tag{OC-ALL}
$$

**Proof status: All k≥3 are analytic proofs.** Path classification, elimination of isolated rows within a row family, and elimination of sequences of two consecutive distances are applicable to all required cycle lengths. The common reflection and interleaving inequality cover k≥4; the last domain of the seven-cycle structure can be directly excluded by (OC-7a)–(OC-7b). The previous complete calculations from C7 to C13, as well as the subsequent implementation controls, serve as independent corroborations and are no longer dependent on minor parameters of this theorem.
It is not claimed here that a new formalization of Lean has been completed.

Proof: By assuming the contrapositive, c(S)≥h+k+3, it follows that all images of length ≤k+2 lie within the family of maximum independent sets F. Therefore, the initial row exit distance is at least k+3. From (OC-D), it can be established that equality holds in terms of distance, as well as that the same relaxed domain is maintained.
For k≥4, all the aforementioned analytic proofs have exhausted the investigation of its domain, kernel, and distance shape, resulting in contradictions in all cases.
For k=3, both the continuous domain and the aforementioned unique non-continuous domain have been excluded.

The true inverse control of C5 with respect to k=2 still holds; therefore, (OC-ALL) cannot be extended to include the length of this cycle.
(OC-ALL) Only those short-pair graphs that have the shape of an odd cycle with an isolated vertex are considered, and the extreme values of all Problem 4 parameters have not been determined; for other shapes of short-pair graphs and general parameter matching lower bounds, these issues remain unresolved.
Here, the statement “core permutation must be an isomorphism” relies on the common singular support domain; therefore, this additional conclusion should not be mistakenly applied to permutations that involve only arbitrarily k+2 preserved rows.

**Implementation control is not intended to replace proof by full parameterization.** The path generator and the old complete column generator were used to compare all singular signatures item by item on C5, C7, C9, C11, and C13, which amounted to 200, 1078, 4212, 13794, and 40560 signatures respectively, and the results were completely consistent. `odd_cycle_geometry.cpp` also used the old generator to verify the formulas for the edge arrows in the two consecutive distance arrangements and the remaining reflections, and carefully checked the small parameter branches in the seven-cycle and nine-cycle structures item by item. The 3125 transformations in C5, the 46656 transformations that include the addition of isolated vertices in C5, and the 823543 transformations in C7 all provide independent control over the literal domain.

The new common-domain distance program also thoroughly checks all specification domains of C15, C21, C29, as well as all h=1, … ,N, and finds no joint candidates in any case; a single complete execution of C29 takes approximately 36 seconds. C5 retains two necessary candidates in each of h=2,3,4,5, just as the old checker did, and among them, the Černý automaton of h=5 is a true example. These finite controls cannot prove the existence of automata with any given cycle length, nor do the necessary candidates necessarily correspond to actual automata; the conclusion about their unboundedness stems from the aforementioned analytic proof involving branch enumeration.

## Verification sources

- [odd_cycle_geometry.cpp](../scripts/problem4/odd_cycle_geometry.cpp)
