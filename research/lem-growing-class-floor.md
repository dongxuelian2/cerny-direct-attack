---
id: L-GROWING-CLASS-FLOOR
status: proved
statement: "For every nontrivial congruence with m classes and minimum size h in a state-minimal counterexample, m(m−1)+(n−h+1)(h−1)²>(n−1)² and h≥⌈(3+√(4n−3))/2⌉."
requires: [L-SHORT-RETURN-LIFT]
---

# A growing class-size restriction in ANY state-minimal counterexample

[Route](main-quotients.md) · Uses [L-SHORT-RETURN-LIFT](lem-short-return-lift.md)

<a id="direct-attack-short-return-quotient-lift--5-a-growing-class-size-restriction-in-any-state-minimal-counterexample"></a>

For a state-minimal counterexample, (5) is valid for every h<n by
minimality of A, even if h is arbitrarily large: B is an actual smaller
synchronizing DFA over a finite alphabet. Therefore EVERY nontrivial
congruence, with m classes and minimum class size h, must satisfy

    m(m-1)+(n-h+1)(h-1)^2 > (n-1)^2.                       (8)

There is a useful all-n corollary, independent of the number of classes:

    n <= h^2-3h+3,  and h>=7.                              (9)

Equivalently, every class has size at least

    max{7, ceil((3+sqrt(4n-3))/2)}.

Thus any nontrivial congruence has fewer than about sqrt(n) classes,
and EVERY class has size at least sqrt(n)+3/2+o(1). These restrictions
do not assert that a hypothetical counterexample has a congruence.

Proof of (9). Sizes h<=5 were excluded above; h=6 is excluded by the
subsequent [Sharp profile-sensitive compression of a minimum congruence class](thm-minimum-class.md#direct-attack-profile-class-compression). For h>=4, suppose
`n>=n0=h^2-3h+4`. Since m<=n/h, the gap between the square and the
right side of (5) is at least

    D_h(n)=(n-1)^2-(n/h)(n/h-1)-(n-h+1)(h-1)^2.

At n0 this equals `3h-16+28/h-16/h^2`. It is positive for h>=4:
at h=4 it is 2, and its derivative in h is
`3-28/h^2+32/h^3>0`. Its derivative with respect to n at n0 is
`h^2-4h+3+7/h-8/h^2>0` for h>=4, and that derivative increases with n.
Hence D_h(n)>0 for all n>=n0, contradicting (8). Since n is integral,
(9) follows. This is a general conditional reduction for a minimal
counterexample, not a guessed growth law inferred from enumeration.

The exact profile condition (8) is stronger than its n-only corollary.
For example it excludes h=6,m>=4 directly; the additional fiber bound
handles the leftover m=3 cases. The profiles (6,14) and (6,15) are
inconclusive for (5)/(7) alone, but are repaired by the later theorem.
Combining (5) and (7) also excludes every nontrivial congruence when n<20
in a state-minimal counterexample: once h<=5 is removed, the only
profiles to check are twenty two-class profiles with sizes >=6 and
the two three-class profiles (6,6,6), (6,6,7). Their integer bounds are
strict. This is a necessary condition on counterexamples, not a claim
that all automata below twenty states satisfy Cerny.

<a id="direct-attack-short-return-quotient-lift--6-verification-attribution-and-the-remaining-bottleneck"></a>
## 6. Verification, attribution, and the remaining bottleneck

The counterexample-first sample proposes 6000 congruence-respecting
alphabets, with 435 SC synchronizing exact inputs accepted and 53
retained records including controls. This is sampling, not an exhaustive
automaton cover. The controls include reduced Cerny automata with macro
thresholds 4,9,16,25, and the sharp cutoff family through n=65.

The independent checker uses a polynomial exact rational MATRIX basis,
rather than the generator's first-return tuple-orbit BFS. It checks the
equality of the short-return matrix spans, synchronization of the basis
alphabet, reverse-subset Bellman distances, all literal lifted words,
8832 full-image vertices, 3999 minimum-n inequalities, four exceptional
profiles, and rejection of three deliberately corrupted certificates.
The all-n theorems rest on the proofs, not on those finite counts.

The full-orbit stationary criterion is the known mechanism of
[Berlinkov--Szykula, Criterion 1 and Theorem 2](https://arxiv.org/pdf/1412.8363).
Their general low-rank construction appends a fixed rank-h word to
every macro letter. The present return reduction uses a class preserved
by actual return words and charges the quotient transport once.
Frankl's set-sequence bound is also established theory. The quotient
context is [Rodaro--Venturi, Propositions 3.1--3.2](https://arxiv.org/pdf/2509.17992).
Their paper leaves the general hereditary square problem open. Priority
of this precise short-return reduction and h<=5 consequence remains
OPEN after the current comparison; absence in a search is not evidence
of novelty.

The largest unresolved issue remains a target-sensitive compatible
compression/extension mechanism for simple automata, or for arbitrary
reachable images whose trajectories split at a proposed return set.
This proof cannot silently replace a class by such an image: the
restricted products would then describe partially gated maps instead
of actual word actions. No universal image-extension theorem follows.
