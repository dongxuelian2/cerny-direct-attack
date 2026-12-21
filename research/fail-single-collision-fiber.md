---
id: F-SINGLE-COLLISION-FIBER
status: proved
statement: "For each odd n≥5 some strongly connected binary DFA has a letter whose only nonsingleton fibre is a triple containing an unstable pair. Minimum-rank words can have different kernels. Five states are minimal under strong connectivity."
requires: [T-STABILITY-QUOTIENT]
---

# A single collision fiber does not make the entire kernel stable

[Route](main-quotients.md) · Uses [T-STABILITY-QUOTIENT](thm-stability-quotient.md)

<a id="direct-attack-single-fiber-stability-boundary"></a>
<a id="direct-attack-single-fiber-stability-boundary--a-single-collision-fiber-does-not-make-the-entire-kernel-stable"></a>

Date: 2026-10-02. **REFUTED, PROVED (paper)**, every odd n>=5.
The five-state boundary is state-minimal under strong connectivity,
over ANY finite alphabet. Exact minimum-rank-word length is **PROVED**
for the displayed infinite family. Publication priority **OPEN**;
general Cerny **OPEN**, and no new ** FORMALLY VERIFIED** claim.

The corank-one theorem in [Stable kernels and the canonical group quotient](thm-stability-quotient.md#direct-attack-corank-one-stability-quotient) cannot be
extended by requiring only ONE nontrivial letter-kernel block. A letter
of kernel type (3,1,...) is unimodal and ensures SOME nontrivial stable
pair in an SC automaton, as in [Volkov2023, Lemmas2/8](https://arxiv.org/pdf/2306.13317).
That known existence statement does not make EVERY pair in that block
stable. The original corank-one theorem remains valid.

<a id="direct-attack-single-fiber-stability-boundary--binary-original-rows-every-m2"></a>
## Binary original rows, every m>=2

Put N=2m, n=N+1, and Q={0,...,N}; the extra state is z=N.
Let g cycle the original base states 0,...,N-1, and send z to m+1.
Let f fix every state except

    f(0)=m, f(1)=f(m)=f(z)=0, f(m+1)=z.                 (1)

Thus f has rank n-2 with its ONLY nontrivial fiber {1,m,z}; g has
rank n-1 with its ONLY nontrivial fiber {m,z}. The original graph is
SC: g traverses all base states, f takes m+1 to z, and g returns z
to the base cycle. No virtual completion or extra letter is used.

Let pi(q)=q for q<N, pi(z)=m. The classes of pi form a congruence,
with just one two-state class {m,z}. The quotient rows on Z/NZ are

    G(i)=i+1 mod N,
    F(0)=m, F(m)=F(1)=0, F(m+1)=m, F(i)=i otherwise.     (2)

Both commute with the fixed-point-free involution tau(i)=i+m mod N.
Consequently any quotient antipodal pair stays antipodal under EVERY
word. Its original lifts can NEVER merge. In particular minimum rank
is at least2, so these are nonsynchronizing automata, not counterexamples
to the reset-length conjecture.

For m=2 the original rows are

    f=(2,0,0,4,0), g=(1,2,3,0,3).                       (3)

The f-kernel pair {m,1} is unstable. At m=2 the prefix gf takes it
to {0,z}; at EVERY m>=3 the literal prefix

    v=g^(m-1) f g^(m+1) f                             (4)

takes it to the same {0,z}. Its quotient is {0,m}, an antipodal
deadlock. All exponents and original-letter costs in (4) are paid.
The pair {m,z} IS stable: under any word it stays inside one pi-class;
if that class is the double class, appending g merges it, and the
other classes are singletons.

## SK2 and AM1

**SK2 — REFUTED, PROVED paper EVERY odd n>=5; state-minimal n5.**
Having just ONE nontrivial letter-kernel block does not make ALL its
pairs stable in an SC DFA. [A single collision fiber does not make the entire kernel stable](#direct-attack-single-fiber-stability-boundary) gives a
binary ranks n-2/n-1 family with one triple fiber, but only the other
letter's double fiber is stable. Minimum rank is2, with exact minimum-
rank-word length n-3 and different minimum-rank kernels. The least
permutation quotient is universal despite nonsynchronization. Thus the
corank-one canonical quotient test cannot be extended unchanged.
ANY-alphabet state-minimality follows from nontrivial unimodal stability
and the <=3-state stable quotient. The known SOME-stable-pair assertion
is unaffected. General Cerny and priority OPEN; no reset counterexample.

## Kernel literature

[A single collision fiber does not make the entire kernel stable](#direct-attack-single-fiber-stability-boundary) reconstructs the general identity
between stability and the INTERSECTION of all minimum-rank kernels.
The nontrivial-stability assertion for a unimodal letter, and the fact
that a unique collision fiber is unimodal, are known from
[Volkov2023, Lemmas2/8](https://arxiv.org/pdf/2306.13317), following the
road-coloring stability argument. No novelty is asserted for them.
They do not assert stability of the ENTIRE collision fiber. The new
binary corank2/corank1 infinite family refutes that stronger extension,
with exact minimum-rank-word cost n-3 and an ANY-alphabet n5 boundary.
Its universal group quotient gives a false synchronization test outside
the all-corank<=1 class. Construction priority remains OPEN. Neither
this structural boundary nor the general kernel-intersection identity
supplies the missing quadratic ORIGINAL-word cost theorem.

## Cost after the single-fiber test

<a id="direct-attack-research-continuation-119"></a>
<a id="direct-attack-research-continuation-119--general-cost-continuation-after-the-single-fiber-boundary"></a>
## General-cost continuation after the single-fiber boundary

Date: 2026-10-02. Goal remains ACTIVE; general Cerny **OPEN**.
 Checkpoint119/202 preserves118
verbatim and appends only the new independent continuation.

The strongest current exact specified-state theorem remains mu0=4p,
EVERY p>=3 in the completed n3p Figure3 family. Its proved reset upper
is3p^2+4p-1. Exact all-p ordinary equality is CONJECTURED; registered
independent equality covers onlyp3..7. Lean4.19.0 formally verifies
the abstract layered-pair certificate, not its concrete all-p conditions
or a general Cerny proof. All earlier distinctions are retained.

The latest general mathematical identity is

    stability = intersection of ALL minimum-rank word kernels.

It holds for ANY finite DFA. Every fixed minimum-rank suffix merges
every stable pair after every prefix, but existence gives no short-word
bound. This is a structural reconstruction, with no novelty assertion.
Replacing the intersection by any single kernel is invalid in general.

The new infinite binary SC family has ranks n-2/n-1 and just one triple
collision fiber in the first letter. Only one double class is stable;
its other kernel pairs are unstable. It has minimum rank2 and exact
minimum-rank-word length n-3. Its least group quotient is universal
despite nonsynchronization. The whole-single-fiber generalization of
the corank-one theorem is REFUTED, state-minimally atn5 over ANY alphabet.
The corank-one theorem and known SOME unimodal stable-pair existence
remain valid. These are nonsynchronizing inputs, not Cerny counterexamples.

The new independent checker uses all original minimum-rank transformations,
not a selected word. Its general n2/3 scopes also compare the kernel
intersection with the actual ALL-prefix/ALL-suffix pair definition.
Large-family controls independently reconstruct the lift, charged two-
root word, literal instability prefix and quotient distance steps.
No all-m or ANY-alphabet theorem is labeled computational or formal.

The recent spectral review of Zhu2607.19675 found no evident failure
in the displayed simple-eigenline deletion and nilpotent charge steps.
It is incomplete and supplies NO independently verified one-cluster
theorem. The saved multicluster annular counter remains valid: extra
cycle-mass components survive at order1 even with equal periods.

The real unresolved step is quantitative compatibility: arrange all
necessary stable or unstable kernel operations inside ONE ACTUAL word
with a quadratic total cost. Neither a minimum-rank kernel, its
intersection, a universal least group quotient, nor a forest of virtual
or forward kernel edges pays that word. The full-history inequality
|w|<=(n-1)(d-1), for ALL shortest literal histories, remains OPEN;
the existential variant and earlier dimension refutations are distinct.

Do not repeat the unmodified multicluster formula or the whole single-
fiber stability conjecture. A better general route must keep track of
unstable kernel pieces and their costs rather than assume their joins
are stable. The next audit should target an explicit common-word budget,
with an adversarial original-letter checker before any general claim.
