---
id: L-BOUNDED-FIBER-LIFT
status: proved
statement: "For a synchronizing DFA with congruence class sizes s_i and a quotient reset of length B, rt≤B+Σ_i(2^{s_i}−s_i−1)."
requires: [D-ACTIONS]
---

# A bounded-fiber quotient lift

[Route](main-quotients.md) · Uses [D-ACTIONS](def-actions.md)

<a id="direct-attack-quotient-fiber-lift"></a>
<a id="direct-attack-quotient-fiber-lift--a-bounded-fiber-quotient-lift"></a>

**PROVED (elementary conditional bound); priority OPEN.** This is a
necessary-condition result for a state-minimal counterexample, not an
unrestricted proof of the Cerny conjecture. Words act on the right.

Let A be a synchronizing n-state DFA and let theta be a congruence with
classes C_1,...,C_m, where 1<m<n. Assume its quotient admits a reset word
of length at most B. Set

    M(theta) = sum_i (2^|C_i| - |C_i| - 1).

Then

    rt(A) <= B + M(theta).                                      (1)

Indeed, a quotient reset word u puts Qu inside one theta-class. Every
subsequent image of Qu remains inside one theta-class: this is precisely
congruence compatibility. The directed subset graph on the non-singleton
subsets contained in individual classes has M(theta) vertices. Since A is
synchronizing, Qu has a path to a singleton. A shortest such path repeats
no non-singleton subset and hence uses at most M(theta) letters. This
proves (1). It does not assume that Qu equals its containing class, that
individual classes are invariant, or that A is strongly connected.

For a state-minimal hypothetical counterexample, the smaller synchronizing
quotient obeys the square, so B=(m-1)^2 is available. Thus every nontrivial
congruence of such a counterexample must satisfy

    M(theta) > (n-1)^2 - (m-1)^2
             = (n-m)(n+m-2).                                   (2)

## Congruence literature

<a id="direct-attack-literature-and-bottlenecks--congruence-lifting-and-the-simple-automaton-bottleneck"></a>
## Congruence lifting and the simple-automaton bottleneck

[Rodaro--Venturi (2026), Proposition 3.1](https://arxiv.org/pdf/2509.17992)
proves the square lifts from a quotient of a strongly connected automaton
whenever that congruence has a class of size one or two. Their general
hereditariness problem remains open. Their 7/48 cubic coefficient is
conditional on a quotient already satisfying the square, not an improved
general cubic bound. [A bounded-fiber quotient lift](#direct-attack-quotient-fiber-lift) adds an elementary conditional
count of all non-singleton subsets inside congruence classes. It excludes
profiles with every class size 3..6. A rank-truncated variant independently
reconstructs the published 1/2-class qualitative lift. Together these say
that a hypothetical state-minimal counterexample may have a nontrivial
congruence only if one class has size at least seven. Simple automata have
no such congruence, so this does not resolve the hard general case. The
precise counting lemma's publication priority has not been established.
For at least three quotient states, the same count raises that necessary
class size to eight.
The truncated bound additionally handles the two-class (3,7) profile,
which the full-subset count alone leaves open. The pair-truncated variant
also handles (4,7) and shows that any hypothetical minimal-counterexample
congruence has EVERY class of size at least four. No conclusion about all
seven-state-class profiles follows. Priority of these precise bounds is
unsettled; they are not an unrestricted synchronization bound.
