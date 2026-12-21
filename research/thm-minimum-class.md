---
id: T-MINIMUM-CLASS
status: proved
statement: "For a compressible minimum class C of size h≥2 in a congruence with m≥2 classes and strongly connected quotient of in-radius ρ to C, c(C)≤n−m(h−1)+ρ≤n−m(h−2)−1, sharp for every h."
requires: [D-ACTIONS]
---

# Sharp profile-sensitive compression of a minimum congruence class

[Route](main-quotients.md) · Uses [D-ACTIONS](def-actions.md)

<a id="direct-attack-profile-class-compression"></a>
<a id="direct-attack-profile-class-compression--sharp-profile-sensitive-compression-of-a-minimum-congruence-class"></a>

**Status update (2026-10-01).** The unrestricted linear actual-image
extension target is now **REFUTED** by
[Every universal linear actual-image extension bound fails](fail-linear-extension.md#direct-attack-quadratic-image-extension-obstruction).
Earlier universal-linear OPEN labels below are historical and superseded;
this document's stated subclass results retain their original scope.

Continuation notice: [Terminal kernels refine Frankl compression at every rank](lem-terminal-wedge.md#direct-attack-terminal-kernel-frankl) strengthens the tail
bound at every rank, repairs the four nonuniform n22 gaps, and routes
a uniform quotient reset to a singular class. Thus all congruences
are excluded from a state-minimal counterexample at n<=22, and a
uniform profile must have h>=6m. The older bounds and arithmetic
gaps below document the original checkpoint, not the current boundary.

Date: 2026-09-30. **PROVED on paper**, for arbitrary finite alphabets and
all state sizes under the hypotheses below. Publication priority is
**OPEN**. No Lean or ** FORMALLY VERIFIED** claim. The finite sample and
independent exact certificate checks are **COMPUTATIONALLY VERIFIED**
only in their stated scope.

This continues [Short first returns, compression of a block, and a stronger quotient lift](thm-short-class-returns.md#direct-attack-short-return-quotient-lift). It strengthens first
compression of a minimum class, rather than claiming a smaller cutoff
for a synchronizing first-return alphabet.

<a id="direct-attack-profile-class-compression--theorem"></a>
## Theorem

Let A be an n-state DFA with a congruence theta having m>=2 classes.
Assume its QUOTIENT is strongly connected. Let C be a smallest class,
of size h>=2, and assume C is compressible in A. The base DFA need not
be strongly connected or synchronizing. Define

    rho = max_D dist_(A/theta)(D,C),
    N = sum_D (|D|-h+1) = n-m(h-1).

Then

    c(C) <= N+rho <= n-m(h-2)-1.                         (1)

Both are bounds on literal original-letter word length. There is also
a singular word returning C into C of length at most N+2rho. At least
one singular FIRST-return word has length at most N+2rho, by factoring
this return at consecutive returns to C. This last statement supplies
one nonpermutation macro; it does not assert that the entire alphabet
below that smaller cutoff synchronizes.

If C is not a minimum class, a shortest quotient path to any smaller
class already gives c(C)<=m-1. Thus the difficult whole-class case is
precisely the minimum-class case of (1).

<a id="direct-attack-profile-class-compression--proof"></a>
### Proof

Set g=[C]/h, the uniform stochastic row on C. For each class D, choose
a shortest quotient-state word r_D sending D into C; r_C is empty.
All these words have length at most rho. Put T=N+rho. Since every
class has at least h states, N>=m.

Suppose no word of length at most T compresses C. For each D, a
quotient-state path from C to D has length at most m-1. Concatenate
it with r_D. Its length is at most m-1+rho<T. The resulting h-set
must still have h states and lie in C, so it is all of C. In particular
the restriction of r_D to D surjects onto C.

Write C={c_1,...,c_h}. On rows x in R^n define h-1 forms supported
in D, one for each j<h:

    F_(D,j)(x) = sum_(p in D, p r_D=c_j) x_p
                 - (1/h) sum_(p in D) x_p.

Surjectivity of D r_D onto C makes these h-1 forms independent.
Different D have disjoint supports, so all m(h-1) forms together are
independent. Their common kernel K therefore has dimension N.

For ANY word w of length at most N, Cw lies in one congruence class D.
The word w r_D has length at most N+rho=T, so by the supposition it
maps C bijectively onto C. Consequently (g M_w) M_(r_D)=g.
Every form supported in D vanishes on g M_w; the forms supported in
other classes vanish because g M_w has no coordinates there. Therefore

    V_N = span{g M_w : |w|<=N} subset K.

Let V_i be these ascending orbit spans. Starting from dim(V_0)=1,
N strict increases would give dim(V_N)>=N+1, which is impossible.
Thus V_i=V_(i+1) at some i<N. Such an equality makes V_i invariant
under every letter matrix. Its span then contains every later orbit
row, all of which must lie in K.

Now use the assumption that C IS compressible: let z compress it,
with Cz contained in D. Appending r_D still leaves fewer than h
states, all in C. But its row g M_(z r_D) belongs to K and is
supported in C. The h-1 equations for C, together with total mass
one, require this row to be g, whose support is all h states. This
contradiction proves (1).

Appending the appropriate r_D to a compressing word from (1) proves
the N+2rho return claim. If every first-return factor were a permutation
of C, their composition would be a permutation of C, contradicting
its smaller rank. This proves the singular first-return corollary.

The proof uses a standard ascending-chain span argument, but includes
one independent family of h-1 balance equations for EVERY quotient
class. Its dimension budget is N, rather than the n-h outside-state
budget in the short-return theorem. It concerns the full initial class.

<a id="direct-attack-profile-class-compression--sharp-infinite-family-at-every-class-size-h2"></a>
## Sharp infinite family, at every class size h>=2

Fix h>=2 and t=jh+1 with any integer j>=1. Let

    C={0,...,h-1}, O={h,...,h+t-1}, n=h+t,
    a(q)=h+q                     for q in C,
    a(h+k)=h+(k+1 mod t)         for 0<=k<t,
    b(q)=q                       for q in C,
    b(h+k)=k mod h               for 0<=k<t.

The partition C|O is a congruence, with h as its minimum size and
rho=1. The DFA is strongly connected: a cycles O, b reaches every
member of C, and a exits C into O.

Every first return is b or a^k b, k>=1. For k<=t-h+1 the h outside
trajectories are a contiguous nonwrapping window and b maps them
bijectively onto C. At k=t-h+2 the window wraps for the first time.
The induced colors are 2,3,...,h-1,0,0 (for h=2 they are 0,0), so
that return loses one state. Before it, every returning factor is a
permutation and a acts injectively on the outside trajectories. Hence

    c(C)=t-h+3=n-2h+3=N+rho.                           (2)

The DFA is synchronizing, not merely compressible. The short return
a^2 b is an h-cycle on C. Compose the first singular return a^(t-h+2)b
with (a^2 b)^(h-2) to obtain the map fixing 0,...,h-2 and sending h-1
to h-2. This adjacent collapse and the h-cycle are a conjugate of the
Cerny alphabet, hence reset C. Prepending b sends the whole Q into C.
For h=2 the h-2 exponent is zero and the singular return is constant.

Thus (1) is SHARP at infinitely many n, for every fixed h>=2,
already for binary SC synchronizing DFAs with two classes. The h=2
case includes the earlier n-h+1 sharp cutoff family. These examples
still have e(C)=1, since Qb=C; they do not refute a linear extension
bound.

<a id="direct-attack-profile-class-compression--counterexample-first-computation-and-verification-boundary"></a>
## Counterexample-first computation and verification boundary

class_compression_pressure.py proposes 20000 deterministic adaptive
alphabets with injective class maps where sizes permit, over fourteen
fixed profiles. It retains 18 improving SC synchronizing inputs and
35 sharp-family controls (h=2..8, j=1..5). Of the proposals, 3588 are
SC synchronizing. This is a sample, not an exhaustive automaton cover.

check_class_compression_pressure.py uses a separate reverse-subset
distance computation and a separate forward quotient-distance BFS.
It verifies all 53 retained certificates, 30727 subset vertices,
literal compression/reset/routing words, all 35 equality cases, and
rejection of four deliberately corrupted fields. The generator and
checker are distinct implementations; neither replaces the proof.
The weaker theorem hypotheses (quotient SC and class compressibility)
are justified by the proof, not by claiming that the SC synchronizing
sample exhausts them.

Reproduce with:

    python -m direct_attack.class_compression_pressure --trials 20000 --seed 20261014 --out scripts/direct_attack/data/class_compression_pressure.json
    python -m direct_attack.check_class_compression_pressure

## Verification sources

- [class_compression_pressure.py](../scripts/direct_attack/class_compression_pressure.py)
- [check_class_compression_pressure.py](../scripts/direct_attack/check_class_compression_pressure.py)
