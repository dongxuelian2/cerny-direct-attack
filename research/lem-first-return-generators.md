---
id: L-FIRST-RETURN-GENERATORS
status: proved
statement: "Under strongly connected bijective transport, the generators p_D a r_{Da} and nonempty p_D r_D using shortest outbound and return routes are genuine first returns of length ≤2m−1."
requires: [T-RETURN-MONOID]
---

# Independent return-monoid audit and local-rank continuation

[Route](main-quotients.md) · Uses [T-RETURN-MONOID](thm-return-monoid.md)

<a id="direct-attack-return-monoid-independent-audit"></a>
<a id="direct-attack-return-monoid-independent-audit--independent-return-monoid-audit-and-local-rank-continuation"></a>

**Status update (2026-10-01).** The unrestricted linear actual-image
extension target is now **REFUTED** by
[Every universal linear actual-image extension bound fails](fail-linear-extension.md#direct-attack-quadratic-image-extension-obstruction).
Earlier universal-linear OPEN labels below are historical and superseded;
this document's stated subclass results retain their original scope.

Date: 2026-10-01. Audited the paper statements and their two implementations
at the supplied checkpoint `c05a8c49b286bb5cc8c6a5ff468a9636052c89fa`.
No audited claim below was refuted. This report, its separate checker, and
its separate JSON are the only files added by this audit. Existing ledgers,
reproduction lists, historical captures, and the frozen baseline were not
edited by this agent. No Git commit was made.

**PROVED (paper)** below means a complete mathematical argument is supplied.
**COMPUTATIONALLY VERIFIED** means only the exact bounded scopes in section 7.
No **FORMALLY VERIFIED** claim is made. Publication priority is ** OPEN**.
The unrestricted Cerny conjecture, general quotient hereditariness, and
universal linear image-extension bounds remain **OPEN**.

<a id="direct-attack-return-monoid-independent-audit--1-adversarial-audit-of-the-existing-return-statements"></a>
## 1. Adversarial audit of the existing return statements

<a id="direct-attack-return-monoid-independent-audit--actual-first-returns-and-the-full-monoid"></a>
### Actual first returns and the full monoid

For an equal-size congruence and strongly connected bijective-edge graph J,
choose shortest J-paths p_D:C->D and r_D:D->C, with empty paths at C.
A shortest p_D has no internal visit to C, and a shortest r_D has no
internal visit to C. Thus every `p_D a r_(Da)` is a genuine first return:
if Da=C, the a-step is the final return; otherwise the suffix first enters
C at its end. This also covers D=C and an immediate return letter. Every
nonempty `p_D r_D` is likewise a genuine first return. All lengths are
at most 2m-1; the latter loops have length at most 2m-2.

Composition must be read in the repository's right-action convention.
Let `f_(D,a)=p_D a p_(Da)^(-1)` as an abstract coordinate transformation.
The actual generator is `g_(D,a)=f_(D,a) ell_(Da)`, where
`ell_E=p_E r_E` is an actual permutation return. Its inverse is in the
generated finite transformation monoid: if its order is t, its inverse
is its `(t-1)`st power. Therefore every f_(D,a) belongs to that monoid.
The f's telescope along any quotient path beginning and ending at C.
Conversely, every generator is an actual C-return. This proves the claimed
monoid equality, including the identity, without synchronization or base
strong connectivity assumptions.

The inverse argument is exclusively a membership argument. It cannot be
used to shorten original words. An explicit obstruction is the unary
automaton on two h-fibers in which a maps the first fiber identically to
the second and maps the second back with the h-cycle. Then J is strongly
connected, `ell=a^2` has order h, and its inverse has shortest original
return length exactly `2(h-1)`. This can exceed 2m-1 arbitrarily far.
Section 7 independently checks h=3,...,12. The unary example need not
synchronize, because the membership theorem makes no such assumption.

The statement that the generated alphabet synchronizes iff C is resettable
in A also holds: a word resetting C to a singleton in a different class
can be followed by a J-path back to C. That routing is used only for the
equivalence, not supplied as a free word in any length bound.

<a id="direct-attack-return-monoid-independent-audit--sharpness-and-the-equal-two-class-boundary"></a>
### Sharpness and the equal-two-class boundary

In the R,L,c sharp family, any singular C_0-return must first reach class
m-1, use R there, and then reach class zero again. The necessary lengths
are m-1, one, and m-1, even if identity loops are inserted. The first
singular return is consequently at length 2m-1. At that cutoff, the only
nontrivial short return actions are the cycle c and the unit collapse
`(h-1)->0`. Their macro reset threshold is the usual `(h-1)^2`; this is
a macro statement, and the original costs are unequal. The explicit
full-Q word displayed in the existing paper indeed resets. No exact
original threshold is implied.

For the nonbijective two-class family, put h=2t+1 and B={0,t}. The two
points of B+s have different x-colors for 0<=s<=2t-1: in the first half
their colors are 0,t, and in the second half they are t,0. At s=2t the
points are 2t,t-1, both with color zero. First returns through length h
are identity or x followed by those first h-1 shifts. Their rank-two
images remain in the same pair family after any further short return.
Therefore no product synchronizes. At length h+1 the exceptional pair
appears and ab merges it. The full-Q reset `b a^h b a` is valid.
The failure concerns the return cutoff, rather than the original reset
threshold or Cerny. It shows that removing bijective connectivity cannot
leave a cutoff depending only on m.

<a id="direct-attack-return-monoid-independent-audit--general-short-returns-and-the-quotient-lift"></a>
### General short returns and the quotient lift

For a congruence class C and d outside states, the row exit-span chain
stabilizes by outside depth d-1. Restrictions to the outside kill a
trajectory after a return. The congruence condition ensures every
surviving product is an actual first return, because an entire class
returns together. Hence all first-return outputs of each row lie in the
span of the outputs of actual returns of length at most d+1.

Applying this fact to each row of the short-return orbit span establishes
invariance under every return. Base strong connectivity and synchronization
then supply all reset singletons in C. The stationary-span argument is
sound: stationarity with positive letter weights makes the support of a
stationary row invariant under every letter; full orbit span forces full
support. Uniform averaging of words of lengths 0 through h-1 then supplies
strict inverse expansion for every proper subset. Strictly increasing
stationary mass on a finite set of subsets must terminate at C.

The matrix-basis algorithm truncates exit products at original exit length
d. It does not assume the h-by-d matrix space stabilizes after d-1 rounds.
The code's `range(1,len(O)+1)` and its depth guard implement that truncation.
Choosing an actual matrix basis preserves orbit spans, not transition
monoids. The stated h^2 basis bound is safe; the elementary row-sum
constraints would also give the optional sharper bound h^2-h+1.

The nonsplitting-set interpretation and its canonical membership
congruence are valid. An arbitrary reachable image cannot be substituted
for a class. The C_3 example gives the advertised failure even for
all-length first returns.

Both quotient lifts correctly pay the quotient reset and class routing
once. A macro square requires a square bound for the smaller h-state
return automaton; quotient square alone is insufficient for arbitrary h.
State minimality supplies the smaller-state hypotheses in the
minimal-counterexample deductions, with no circular n-state assumption.

<a id="direct-attack-return-monoid-independent-audit--permutation-transitivity"></a>
### Permutation transitivity

Every permutation letter's inverse is a positive power of that same
letter, so it also preserves the congruence. Hence a permutation sends
an entire class bijectively onto an entire class, not merely into it.
Class transitivity forces equal sizes and strong connectivity of J.
State transitivity implies class transitivity for every congruence.
Thus the stated exclusion and the conclusion that a state-minimal
counterexample with a state-transitive permutation subgroup is simple
are valid. Group primitivity does not follow: a block system of the
permutation subgroup need not be preserved by other letters.
