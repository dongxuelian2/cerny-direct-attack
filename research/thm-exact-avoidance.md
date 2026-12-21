---
id: T-EXACT-AVOIDANCE
status: proved
statement: "In the core rotation model with a(r)=0, a(0)=a(L)=r fixing all remaining states, M≥3, synchronization is equivalent to M/gcd(M,L)≥3. Then the shortest avoidance of r and the least maximum cost of a full row-stationary mixture charging a positively are both n+2."
requires: [D-ACTIONS]
---

# A moving-root square from a paid avoidance and a truncated return chain

[Route](main-roots.md) · Uses [D-ACTIONS](def-actions.md)

<a id="direct-attack-moving-root-paid-compensation"></a>
<a id="direct-attack-moving-root-paid-compensation--a-moving-root-square-from-a-paid-avoidance-and-a-truncated-return-chain"></a>

Update2026-10-02 after commit eaadaa7: [A paid two-point return removes the moving-root coprimality restriction](thm-two-point-return.md#direct-attack-moving-root-amortized-return)
now proves the square at ALL synchronizing parameters of this family.
The noncoprime OPEN labels below describe the preceding proof boundary.
The exact avoidance/support-cost statements and coprime proof remain
unchanged; no general Cerny or formal-family proof is claimed.

Date: 2026-10-02. **PROVED (paper)** at all parameters stated below.
General Černý remains **OPEN**. No novelty or ** FORMALLY VERIFIED** claim.
Words act on the right; every occurrence of a macro costs its original
letter length. This continues after the exact binary one-step obstruction.

Let M>=3, n=M+1, Q={r} union Z_M, with r=M. Choose 1<=d<M and
L=M-d. The ORIGINAL binary letters are

    b(r)=r, b(x)=x+1 mod M;
    a(r)=0, a(0)=r, a(L)=r, a(x)=x otherwise.

Thus a has rank n-1, omitted output L, doubled output r, a two-cycle
r/0 and fixed points elsewhere. b has TWO cycles. In particular there
is no original one-cluster letter and a does not fix its doubled root.
These inputs are outside the earlier fixed-root square hypotheses.

The following are separate assertions:

* The input is SC. It is SYNC iff t=M/gcd(d,M)>=3. At t=2 it has a
  nontrivial permutation quotient and is NOT a Černý counterexample.
* At EVERY t>=3, the shortest word avoiding r has length n+2.
* At EVERY t>=3, the minimum maximum word cost of a full-Q row-stationary
  nonnegative mixture giving POSITIVE weight to the ORIGINAL a is n+2.
  Equivalently the positive-leading-a suffix-balancing cap is exactly n+1.
* If gcd(d,M)=1, ONE compatible original reset has length <=M^2=(n-1)^2.
  The noncoprime t>=3 square for this family remains **OPEN here**.

<a id="direct-attack-moving-root-paid-compensation--synchronization-without-conflating-strong-connectivity-and-a-reset"></a>
## Synchronization, without conflating strong connectivity and a reset

The b-cycle reaches every core state. a moves r into that cycle and
moves its state0 back to r, so the original state graph is SC.

Reuse the proved SC corank-one stable-quotient theorem in
[Stable kernels and the canonical group quotient](thm-stability-quotient.md#direct-attack-corank-one-stability-quotient): all minimum-rank kernels coincide in a
stable congruence, with permutation induced letters. It contains the
letter kernel {0,L}. Closure under b therefore identifies every core
coset modulo g=gcd(d,M). If t>=3, the coset containing0,L has another
point x. It satisfies a(x)=x, while a(0)=a(L)=r. Congruence closure puts
r in that coset. Since b fixes r and rotates the core cosets transitively,
every core point joins r. The minimum rank isONE, proving SYNC.

If t=2, take the g two-point core cosets and the singleton {r} as blocks.
b cycles the core blocks and fixes {r}; a exchanges the block {0,L}
with {r}, and fixes all other blocks. This is a nontrivial permutation
quotient, so there is no reset. It also proves r cannot be avoided: the
quotient of EVERY full-Q word still visits the singleton block {r}.
This reuses the earlier qualitative stability theorem, not a new bound
on the cost of a minimum-rank word.

<a id="direct-attack-moving-root-paid-compensation--an-all-word-avoidance-lower-bound-not-a-bounded-negative-search"></a>
## An all-word avoidance lower bound, not a bounded negative search

Before the FIRST avoidance of r, let H=Q\Qw be the holes. Then H is a
subset of Z_M. Under b all holes rotate one position. Under a, unless
both0 and L are holes (which is precisely the avoiding step), the new
core holes are

    {L} union (H\{0,L}).

Thus each hole is inserted at L by an a, rotates under b, and may be
erased by a. Just before the first avoiding a there are holes at0 and L.
Trace the hole at L back to its latest insertion. Its number of b steps
is a multiple of M. This number cannot beZERO: immediately after ANY
nonavoiding a there is no hole at0, and a suffix of a's cannot create one.
It is therefore at least M. Producing two distinct holes requires at
leastTWO insertion a's; the first avoiding a is a third. Any avoiding
word has length >=M+3=n+2. Leading permutations, redundant a's, and
arbitrary intervening letters are included in this argument.

At t>=3, 2d is nonzero modulo M. The literal word

    v = a b^L a b^d a

has M+3 letters. Its successive pre-final hole sets are {L}, {2L},
{2L,L}, {L,0}; the final a avoids r. In fact its full-Q image is
Z_M\{L}, and its row defect is

    D(v) = -e_r-e_L+e_0+e_d.

This formula is for weighted full-Q columns, while the hole calculation
is for reachable SETS. Both are checked independently on literal rows.
The distinction matters because v has TWO doubled columns.

<a id="direct-attack-moving-root-paid-compensation--exact-positive-original-support-cost-with-a-weaker-mixture-distinguished"></a>
## Exact positive-original support cost, with a weaker mixture distinguished

Put D(w)=[Q]P_w-[Q]. We have D(a)=e_r-e_L. Every word of cost <=n+1
still visits r, hence D(w)(r)>=0. A nonnegative stationary mixture that
gives positive weight to ORIGINAL a would have strictly positive total
defect at r, a contradiction. The lower bound n+2 concerns a specified
positive term; it is stronger than merely requiring some singular support.

For the matching upper bound let j_i=i d mod M, 1<=i<=t-1, and

    h_i = a^2 b^(j_i),
    D(h_i)=e_(j_i)-e_(j_i-d).

Use coefficientONE on a and v; use coefficientONE on h_1 and TWO on
h_i, 2<=i<=t-1. The two paths0->d->...->L and d->...->L telescope:

    sum_i beta_i D(h_i)=2e_L-e_0-e_d.
    D(a)+D(v)+sum_i beta_i D(h_i)=0.

Normalize their total mass to obtain an exact rational stationary
mixture. All h_i cost at most M+1=n; v costs n+2, so the maximum is
exactly n+2. All words start with a, so deleting that first ORIGINAL
letter proves suffix cap n+1 is sharp. A positive weight on b can also
be added without changing the row identity, because D(b)=0. The resulting
support contains original a,b and is SC/SYNC at t>=3.

There IS a cheaper weak stationary mixture: average a^2 b^(j_i) over
ALL j_i in the subgroup <d>, including j0=0. Its defects sum toZERO
and its maximum cost is at most n. But every one of these words fixes r
and never sends a core point to r. Even adding b leaves that support
nonsynchronizing. No sharpness assertion is made for this weaker cost.
Consequently the new obstruction does NOT contradict the earlier weaker
stationary-support metric or pretend they are the same problem.

<a id="direct-attack-moving-root-paid-compensation--pay-a2-as-two-stop-one-state-early-and-use-the-original-final-a"></a>
## Pay a^2 as TWO, stop one state early, and use the original final a

Assume gcd(d,M)=1. On the core, c=a^2 is the UNIT map L->0, fixing
all other points; it also fixes r. For every proper nonempty core U,
some j in{0,...,M-1} satisfies j in U and j+L not in U. Otherwise the
d-shift would preserve its Boolean pattern, and coprimality would make
that pattern constant. The ACTUAL factor

    a^2 b^j

therefore increases the preimage of U by exactlyONE, at cost j+2<=M+1.
Its preimage stays in the core. This is the same cyclic sign mechanism
as the attributed unit/cycle extension proof, with the return paid as TWO.

Use the ORIGINAL final a: {r}a^-1={0,L}, at costONE. Prepend the above
factors only until the preimage is a core set S of size M-1. This needs
M-3 factors and costs at most

    |s| <=1+(M-3)(M+1),    S={r}s^-1=Z_M\{p}.

Choose k=p-L mod M, 0<=k<=M-1. Since Qv=Z_M\{L}, we have
(Qv)b^k=S. The SINGLE chronological word

    v b^k s

resets all of Q to r. Its paid original cost is at most

    (M+3)+(M-1)+1+(M-3)(M+1)=M^2.

There is no whole-core reset charge, free rotation, replacement of a^2
by an original letter, or independent final-pair optimum. Truncating at
M-1 and retaining original a at the very end supply exactly the needed
savings. The preparation itself is longer than n, so this is a concrete
compatible compensation proof rather than universal n-extensibility.

The unit/cycle extension mechanism is attributed in
[A positive averaging polynomial proves the square for one permutation plus units](thm-positive-polynomial.md#direct-attack-single-permutation-unit-square) and [Coprime root displacement, and a necessary amortized boundary](thm-coprime-root.md#direct-attack-coprime-fixed-root-refinement);
the general orbit/averaging framework is
[Steinberg2010](https://arxiv.org/pdf/0910.0410). The literature search did
not establish priority of this exact family/cost combination. General
Černý remains OPEN, and the noncoprime core Boolean patterns are an
explicit obstruction to reusing the coprime step without further work.

<a id="direct-attack-moving-root-paid-compensation--verification-scope"></a>
## Verification scope

moving_root_paid_compensation.py records every d at M3..20 and selected
larger M31,63,127,256. check_moving_root_paid_compensation.py imports NO
generator or graph solver. It checks literal transition rows, weighted
composition, exact positive support, complete pair Bellman certificates,
order-two permutation quotients, every proper core subset at M<=10 and
64 retained subsets for larger coprime parameters, one compatible original
word, and complete small-state avoidance Bellman equations. All-n claims
are paper proofs; finite controls are COMPUTATIONALLY VERIFIED. The earlier
Lean Kari sources remain unchanged; this new family is not formally proved.

Completed finite scope:213 inputs,203SYNC/10 nontrivial permutation
quotients,146 coprime compatible square words,16628 proper-core witnesses,
1132632 pair Bellman edges,14336 complete small avoidance Bellman edges,
84795818 literal particle/letter controls and12 rejected corruptions.
 Deterministic generation is replayed byte-for-byte.

## Positive original-letter support

<a id="direct-attack-failed-conjectures--positive-original-singular-support-does-not-fit-cost-n-even-at-corankone"></a>
## Positive-original singular support does not fit cost n even at corankONE

[A moving-root square from a paid avoidance and a truncated return chain](#direct-attack-moving-root-paid-compensation) proves on paper at EVERY synchronizing
parameter of its original binary rank(n-1)/permutation family that a
full-Q stationary mixture with POSITIVE weight on the ORIGINAL singular
a requires maximum total word cost n+2. Equivalently positive-leading-a
suffix balancing requires cap n+1, not n-1. This restricted stronger
cost-n bridge is REFUTED by an all-word avoidance lower bound and exact
integer attainment. A weaker stationary singular mixture of cost<=n
does exist, but its support fixes r and does not synchronize. The new
claim does not replace or conflate the earlier weaker support metrics.
At coprime parameters a paid compatible square is nonetheless PROVED.
No Cerny counterexample, unrestricted reset lower bound, or growing
linear-coefficient obstruction is asserted. General Cerny remains OPEN.

## Compensation

<a id="direct-attack-literature-and-bottlenecks--further-moving-root-cost-boundary-and-compatible-compensation"></a>
## Further moving-root cost boundary and compatible compensation

[A moving-root square from a paid avoidance and a truncated return chain](#direct-attack-moving-root-paid-compensation) reuses the qualitative almost-group
stable-quotient result already attributed in [Stable kernels and the canonical group quotient](thm-stability-quotient.md#direct-attack-corank-one-stability-quotient),
and the cyclic unit extension mechanism attributed in
[A positive averaging polynomial proves the square for one permutation plus units](thm-positive-polynomial.md#direct-attack-single-permutation-unit-square). Its positive-original-a stationary
support cost is distinct from merely assigning positive singular mass:
the latter permits a cheaper support fixing r. At coprime parameters,
truncating the actual costTWO return chain and using original final a
pays the longer preparation and gives ONE square word. A primary-source
literature query on near-circular/almost-group and avoiding-word topics
did not establish priority of this exact construction/cost combination;
no novelty claim is made. General Cerny and a compatible extension of
this particular proof to noncoprime parameters remain OPEN here.

## Avoidance budget

<a id="direct-attack-research-continuation-139"></a>
<a id="direct-attack-research-continuation-139--moving-root-positive-original-support-and-paid-square-compensation"></a>
## Moving-root positive-original support and paid square compensation

Date: 2026-10-02. Start HEAD7527bc6; general Cerny OPEN, goal unfinished.
Work continued after the exact binary one-step boundary was committed.
The already-refuted shortest inverse greedy/phase-independent routes were
read and deliberately not rerun. A new parameterized moving-root family
was attacked through short row cones; the initial n5/d2 probe was correctly
detected as nonsynchronizing, preventing a false synchronizing extrapolation.

The retained paper proof now treats EVERY M>=3/1<=d<M. Stable corank-one
closure gives SYNC iff M/gcd(d,M)>=3. A literal hole-age argument covers
ALL word lengths and proves avoid-r minimum M+3=n+2. An exact integer
telescoping mixture attains the same maximum support cost with positive
ORIGINAL singular a, hence exact correcting suffix cap n+1. Cheap weak
singular stationarity still exists but fixes r and does not synchronize.
This stronger cost metric is kept separate from previous weak stationarity.

For coprime parameters a^2 is an actual costTWO unit on the core. The
original final a seeds {0,L} at costONE; stop the inverse chain at M-1,
align the preparation image with one paid rotation, and form the literal
chronological word v b^k s. Total M+3+(M-1)+1+(M-3)(M+1)=M^2.
This is PROVED paper at EVERY coprime parameter, beyond the earlier
fixed-root assumptions. It is not universal n-extensibility or a general
proof. Noncoprime core-coset patterns defeat this specific growth step.

Independent213 parameter inputs:ALL d at M3..20 and selected31/63/127/256;
203SYNC/10 order-two permutation quotients/146 coprime square words,
16628 proper-core extensions,1132632 pair/14336 avoidance Bellman edges,
84795818 original particle controls and12 rejected corruptions.
All new controls passed, deterministic generation replays exactly.
 Frozen168ffff unchanged, all changes direct_attack/.

The numeric-discovery source/raw records are archived with explicit
EXPLORATORY labels. The retained final theorem checker needs standard
library only and imports no generator or graph solver. The literature
query established no priority; no novelty or formal-family claim.
Research continues after committing this checkpoint; no complete proof
or new unrestricted n-only reset upper bound has been obtained.

## Verification sources

- [moving_root_paid_compensation.py](../scripts/direct_attack/moving_root_paid_compensation.py)
- [check_moving_root_paid_compensation.py](../scripts/direct_attack/check_moving_root_paid_compensation.py)
