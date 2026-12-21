---
id: T-NO-CONGRUENCE-TWENTY-TWO
status: proved
statement: "A state-minimal counterexample to the Černý bound on 22 states has no nontrivial proper congruence."
requires: [L-PROFILE-SAVINGS]
---

# Every n22 congruence is excluded from a state-minimal counterexample

[Route](main-quotients.md) · Uses [L-PROFILE-SAVINGS](lem-profile-savings.md)

<a id="direct-attack-terminal-kernel-frankl--4-every-n22-congruence-is-excluded-from-a-state-minimal-counterexample"></a>

The previous all-n class floor and all n<22 exclusions remain valid.
At n=22 the four NONUNIFORM two-class gaps now have strict bounds:

| profile | bound (5) | square |
|---|---:|---:|
| (7,15) | 423 | 441 |
| (8,14) | 435 | 441 |
| (9,13) | 436 | 441 |
| (10,12) | 439 | 441 |

The triple profile (7,7,8) is already strictly covered. The sole
remaining uniform profile (11,11) is excluded by (6), at equality
441. Equality is sufficient to exclude a counterexample, whose
reset threshold would have to be STRICTLY larger than the square.
Therefore a state-minimal Cerny counterexample has NO nontrivial
congruence at n<=22. This is not a proof of Cerny for all n<=22
automata. Simple automata remain untouched.

If (11,11) has at least TWO distinct within-class pairs merged by
letters, for k=2,...,10 two distinct wedges give total rank at least
two (d_D>=3), so each tail rank saves one and the bound is 432.
This extra saving is not required for the n22 exclusion. No exclusion
of every h7 congruence is asserted; larger nonuniform gaps remain.

<a id="direct-attack-terminal-kernel-frankl--5-computational-audit-boundary-and-the-next-obstacle"></a>
## 5. Computational audit boundary and the next obstacle

check_terminal_kernel_frankl.py verifies renewing-sequence maxima on
all kernel partitions through six states, independently by a clique
coverage dynamic program; it checks the explicit kernel-wedge basis,
exact pair distances and compression bounds on saved DFA certificates,
and the new profile arithmetic. The completed audit covers 277 kernel
partitions, 870 exact sequence instances, 87448 coverage-DP vertices,
64 saved DFA inputs and 54655 reachable nonsingleton images. In 53189
of those images the static bound improves the old fiber-Frankl value.
These are finite checks; (1)--(7) are justified by the paper proofs.
The checker also audits uniform-profile inequalities, including
the sole equality case. Its report gives the exact arithmetic count.

The exterior argument adapts the established skew set-pair proof:
[Frankl 1982](https://doi.org/10.1016/0195-6698(82)90003-4).
Priority of this terminal-kernel formulation has not been established.
It does not turn individual short-pair witnesses into a compatible
reset chain: (4) still pays the worst remaining rank costs, which
remain cubic for growing classes. The stronger class-reset proposal,
the general quotient lift, and the unrestricted square are OPEN.

## Verification sources

- [check_terminal_kernel_frankl.py](../scripts/direct_attack/check_terminal_kernel_frankl.py)
